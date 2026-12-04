"""Run the character CTC model (ctcchar) from its ONNX export, without torch or transformers.

Public API:
    load(model_dir) -> LoadedOnnxCTC
    transcribe(w, audio, sample_rate) -> str

Files in model_dir, written by WhisperPOC experiments/exp08_1_onnx_export.py:
    ctcchar.onnx   input_values (1, samples) float32 -> logits (1, frames, vocab)
    ctcchar.json   tokens by id, the blank id, ids to drop and the word delimiter
"""

import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import onnxruntime as ort

from speech.common import check_audio, shrink_after_run


@dataclass
class LoadedOnnxCTC:
    session: ort.InferenceSession
    tokens: list[str]  # index is the token id
    blank: int
    skip: frozenset[int]  # special tokens that are never text
    delimiter: str  # token that stands for a space between words


def load(model_dir: Path, threads: int = 0) -> LoadedOnnxCTC:
    """Open the model in `model_dir`. `threads` 0 lets onnxruntime pick."""
    model_dir = Path(model_dir)
    options = ort.SessionOptions()
    options.intra_op_num_threads = threads
    session = ort.InferenceSession(
        str(model_dir / "ctcchar.onnx"), options, providers=["CPUExecutionProvider"]
    )
    meta = json.loads((model_dir / "ctcchar.json").read_text(encoding="utf-8"))
    return LoadedOnnxCTC(
        session=session,
        tokens=meta["tokens"],
        blank=meta["blank"],
        skip=frozenset(meta["skip"]),
        delimiter=meta["delimiter"],
    )


def transcribe(w: LoadedOnnxCTC, audio: np.ndarray, sample_rate: int) -> str:
    """Greedy CTC decoding: best token per frame, merge repeats, drop blanks."""
    check_audio(audio, sample_rate)
    # Same as Wav2Vec2FeatureExtractor with do_normalize: zero mean, unit variance.
    x = audio.astype(np.float32)
    x = (x - x.mean()) / np.sqrt(x.var() + 1e-7)
    logits = w.session.run(["logits"], {"input_values": x[None, :]}, shrink_after_run())[0][0]
    return _collapse(logits.argmax(axis=-1).tolist(), w)


def _collapse(ids: list[int], w: LoadedOnnxCTC) -> str:
    out: list[str] = []
    prev = None
    for i in ids:
        if i == prev:
            continue
        prev = i
        if i == w.blank or i in w.skip:
            continue
        token = w.tokens[i]
        out.append(" " if token == w.delimiter else token)
    return "".join(out).strip()
