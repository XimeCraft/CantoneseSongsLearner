"""Run the Jyutping Whisper model (whisperjp) from its ONNX export, without torch or transformers.

Public API:
    load(model_dir) -> LoadedOnnxWhisper
    transcribe(w, audio, sample_rate) -> str

Files in model_dir, written by WhisperPOC experiments/exp08_1_onnx_export.py and tools/shorten_whisper.py:
    whisperjp_encoder.onnx  mel (1, 80, 2 * frames) -> cross_k, cross_v (layers, 1, frames, width)
    whisperjp_decoder.onnx  one token and the caches -> logits (1, vocab) and the longer self-attention caches
    whisperjp.json          prompt ids, suppressed ids, end id, length limit, token bytes
    whisperjp_mel.npy       mel filter bank (201, 80), the one the model was trained with

The encoder runs once per recording and also projects its output into every
decoder layer's cross-attention keys and values. The decoder then takes one
token per call and returns the self-attention keys and values with that token
appended, so no step repeats earlier work.
"""

import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import onnxruntime as ort

from speech.common import SAMPLE_RATE, check_audio, shrink_after_run

# The model can fall into a loop on noise and write the same token until max_length, which takes
# over 10 s. Speech gives at most about 9 tokens a second, so more than this is never speech.
TOKENS_PER_SECOND = 15
EXTRA_TOKENS = 10

N_FFT = 400
HOP = 160
N_SAMPLES = 30 * SAMPLE_RATE  # the longest audio the model takes

# Whisper was trained on 30 s at a time, shorter audio padded with silence. Hearing all of that
# takes three times as long as hearing the audio and some silence after it. With this much silence
# 150 wrong characters are found as often as with 30 s (143), and 50 instead of 46 of 3207 right
# ones are marked (macOS voice); with less silence it is a few more.
SILENCE_AFTER = 7  # seconds


@dataclass
class LoadedOnnxWhisper:
    encoder: ort.InferenceSession
    decoder: ort.InferenceSession
    any_length: bool  # False: files that only take 30 s, see tools/shorten_whisper.py
    mel_filters: np.ndarray  # (201, 80)
    prompt: list[int]  # start, language, task, no-timestamps
    suppress: np.ndarray  # ids never allowed
    begin_suppress: np.ndarray  # ids not allowed as the first text token
    eos: int
    max_length: int  # prompt included
    token_bytes: list[bytes]  # index is the token id; special tokens are b""


def load(model_dir: Path, threads: int = 0) -> LoadedOnnxWhisper:
    """Open the model in `model_dir`. `threads` 0 lets onnxruntime pick."""
    model_dir = Path(model_dir)
    options = ort.SessionOptions()
    options.intra_op_num_threads = threads
    providers = ["CPUExecutionProvider"]
    meta = json.loads((model_dir / "whisperjp.json").read_text(encoding="utf-8"))
    encoder = ort.InferenceSession(str(model_dir / "whisperjp_encoder.onnx"), options, providers=providers)
    decoder = ort.InferenceSession(str(model_dir / "whisperjp_decoder.onnx"), options, providers=providers)
    cross_k = next(i for i in decoder.get_inputs() if i.name == "cross_k")
    return LoadedOnnxWhisper(
        encoder=encoder,
        decoder=decoder,
        # a length that is not fixed has a name instead of a number
        any_length=isinstance(encoder.get_inputs()[0].shape[2], str) and isinstance(cross_k.shape[2], str),
        mel_filters=np.load(model_dir / "whisperjp_mel.npy"),
        prompt=meta["prompt"],
        suppress=np.array(meta["suppress"], dtype=np.int64),
        begin_suppress=np.array(meta["begin_suppress"], dtype=np.int64),
        eos=meta["eos"],
        max_length=meta["max_length"],
        # JSON cannot hold bytes, so each token is stored as a latin-1 string
        token_bytes=[t.encode("latin-1") for t in meta["token_bytes"]],
    )


def transcribe(w: LoadedOnnxWhisper, audio: np.ndarray, sample_rate: int) -> str:
    """Greedy decoding with the same suppressed tokens as transformers' generate()."""
    check_audio(audio, sample_rate)
    mel = log_mel(audio, w.mel_filters)
    if w.any_length:
        seconds = len(audio) / SAMPLE_RATE + SILENCE_AFTER
        mel = mel[:, :2 * int(np.ceil(seconds * SAMPLE_RATE / HOP / 2))]  # the encoder halves the number of frames
    cross_k, cross_v = w.encoder.run(None, {"mel": mel[None]}, shrink_after_run())

    layers, _, _, width = cross_k.shape
    self_k = np.zeros((layers, 1, 0, width), dtype=np.float32)
    self_v = np.zeros((layers, 1, 0, width), dtype=np.float32)

    def step(token: int, position: int) -> np.ndarray:
        nonlocal self_k, self_v
        logits, self_k, self_v = w.decoder.run(None, {
            "token": np.array([[token]], dtype=np.int64),
            "position": np.array([position], dtype=np.int64),
            "self_k": self_k, "self_v": self_v,
            "cross_k": cross_k, "cross_v": cross_v,
        })
        return logits[0]

    ids = list(w.prompt)
    speech_limit = len(ids) + EXTRA_TOKENS + int(TOKENS_PER_SECOND * len(audio) / SAMPLE_RATE)
    for position, token in enumerate(ids):
        logits = step(token, position)
    while len(ids) < min(w.max_length, speech_limit):
        logits[w.suppress] = -np.inf
        if len(ids) == len(w.prompt):
            logits[w.begin_suppress] = -np.inf
        token = int(logits.argmax())
        if token == w.eos:
            break
        ids.append(token)
        logits = step(token, len(ids) - 1)

    text = b"".join(w.token_bytes[i] for i in ids[len(w.prompt):])
    return text.decode("utf-8", errors="replace")


def log_mel(audio: np.ndarray, mel_filters: np.ndarray) -> np.ndarray:
    """Whisper's input features, shape (80, 3000); matches WhisperFeatureExtractor."""
    x = np.zeros(N_SAMPLES, dtype=np.float64)
    n = min(len(audio), N_SAMPLES)
    x[:n] = audio[:n]

    x = np.pad(x, N_FFT // 2, mode="reflect")
    window = np.hanning(N_FFT + 1)[:-1]  # periodic Hann
    frames = np.lib.stride_tricks.sliding_window_view(x, N_FFT)[::HOP]
    power = np.abs(np.fft.rfft(frames * window, axis=-1)) ** 2  # (3001, 201)

    mel = np.maximum(power @ mel_filters, 1e-10)
    log_spec = np.log10(mel)[:-1].T  # drop the last frame -> (80, 3000)
    log_spec = np.maximum(log_spec, log_spec.max() - 8.0)
    return ((log_spec + 4.0) / 4.0).astype(np.float32)
