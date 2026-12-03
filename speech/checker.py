"""Check one recorded lyric line: which characters may be mispronounced.

Two models listen to the recording. One writes Chinese characters, the other writes
Jyutping. A character is flagged only when both judge it wrong, which keeps false alarms
low. The kind of error (initial or final) comes from the Jyutping model, because it hears
the sounds directly. Tones are not judged.
"""

from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from jyutping import FINALS
from speech import onnx_ctc, onnx_whisper
from speech.common import SAMPLE_RATE
from speech.lyrics import Reading, Syllable
from speech.scoring import Verdict, heard_from_jyutping, heard_from_text, score

MODEL_FILES = (
    'ctcchar.onnx', 'ctcchar.json',
    'whisperjp_encoder.onnx', 'whisperjp_decoder.onnx', 'whisperjp.json', 'whisperjp_mel.npy',
)

# Lazy sounds: pronunciations many native speakers use in casual speech.
# reference initial -> what is said instead
LAZY_INITIALS = {'n': 'l', 'l': 'n', 'ng': '', '': 'ng', 'gw': 'g', 'kw': 'k'}


@dataclass(frozen=True)
class CharCheck:
    reference: Syllable
    flagged: bool
    verdict: Verdict  # the Jyutping model's verdict; the kind of error when flagged
    heard: str  # Jyutping the model heard for this character, '' when nothing
    lazy: bool  # flagged, but the difference is a common lazy sound


def missing_files(model_dir) -> list[str]:
    return [name for name in MODEL_FILES if not (Path(model_dir) / name).exists()]


class Checker:

    def __init__(self, model_dir):
        self.ctc = onnx_ctc.load(model_dir)
        self.whisper = onnx_whisper.load(model_dir)
        self.pool = ThreadPoolExecutor(max_workers=2)

    def check(self, syllables: tuple[Syllable, ...], audio: np.ndarray) -> list[CharCheck]:
        """One CharCheck per syllable. `audio` is 16 kHz mono float32."""
        # onnxruntime releases the GIL while it runs, so the two models overlap
        characters = self.pool.submit(onnx_ctc.transcribe, self.ctc, audio, SAMPLE_RATE)
        jyutping = self.pool.submit(onnx_whisper.transcribe, self.whisper, audio, SAMPLE_RATE)
        by_characters = score(syllables, heard_from_text(characters.result())).chars
        by_jyutping = score(syllables, heard_from_jyutping(jyutping.result())).chars

        checks = []
        for a, b in zip(by_characters, by_jyutping):
            flagged = a.verdict != Verdict.OK and b.verdict != Verdict.OK
            reading = b.heard.reading if b.heard else None
            checks.append(CharCheck(
                reference=b.reference,
                flagged=flagged,
                verdict=b.verdict,
                heard=b.heard.char if b.heard else '',
                lazy=flagged and reading is not None and is_lazy(b.reference, reading),
            ))
        return checks


def lazy_finals(final: str) -> set[str]:
    """Finals a lazy pronunciation turns `final` into: -ng to -n, -k to -t, syllabic ng to m."""
    if final == 'ng':
        return {'m'}
    variants = set()
    if final.endswith('ng'):
        variants.add(final[:-2] + 'n')
    if final.endswith('k'):
        variants.add(final[:-1] + 't')
    return variants & set(FINALS)


def is_lazy(reference: Syllable, heard: Reading) -> bool:
    """True when `heard` differs from a reference reading only by lazy sounds."""
    initial, final = heard
    for ref_initial, ref_final in reference.readings:
        initial_ok = initial == ref_initial or LAZY_INITIALS.get(ref_initial) == initial
        final_ok = final == ref_final or final in lazy_finals(ref_final)
        if initial_ok and final_ok:
            return True
    return False
