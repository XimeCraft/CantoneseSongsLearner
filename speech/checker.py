"""Check one recorded lyric line: which characters may be mispronounced.

Two models listen to the recording. One writes Chinese characters, the other writes
Jyutping. A character is flagged only when both judge it wrong, which keeps false alarms
low. The kind of error (initial or final) comes from the Jyutping model, because it hears
the sounds directly. Tones are not judged.

The character model is about three times as fast, so it listens first. What it judges right
can't be flagged any more, and when that settles the answer the Jyutping model is not run.
"""

from dataclasses import dataclass

import numpy as np

from jyutping import FINALS
from speech import onnx_ctc, onnx_whisper
from speech.common import SAMPLE_RATE
from speech.lyrics import Reading, Syllable
from speech.scoring import Heard, Verdict, heard_from_jyutping, heard_from_text, score

# Lazy sounds: pronunciations many native speakers use in casual speech.
# reference initial -> what is said instead
LAZY_INITIALS = {'n': 'l', 'l': 'n', 'ng': '', '': 'ng', 'gw': 'g', 'kw': 'k'}


@dataclass(frozen=True)
class CharCheck:
    reference: Syllable
    flagged: bool = False
    # only when flagged:
    verdict: Verdict = Verdict.OK  # the Jyutping model's verdict: the kind of error
    heard: str = ''  # Jyutping the model heard for this character, '' when nothing
    lazy: bool = False  # the difference is a common lazy sound


class Checker:

    def __init__(self, model_dir):
        self.ctc = onnx_ctc.load(model_dir)
        self.whisper = onnx_whisper.load(model_dir)

    def check(self, syllables: tuple[Syllable, ...], audio: np.ndarray, on_first=None) -> list[CharCheck]:
        """One CharCheck per syllable. `audio` is 16 kHz mono float32.

        on_first gets what is certain after the first model, in less than half the time: a CharCheck
        for each character that is right, None for the others.
        """
        characters = self.hear_characters(audio)
        first = [CharCheck(s) if verdict == Verdict.OK else None
                 for s, verdict in zip(syllables, verdicts(syllables, characters))]
        if None not in first:
            return first
        if on_first is not None:
            on_first(first)
        return compare(syllables, characters, self.hear_jyutping(audio))

    def check_one(self, syllables: tuple[Syllable, ...], index: int, audio: np.ndarray) -> CharCheck:
        """Judge only the character at `index` of a phrase.

        The recording may hold the whole phrase or that character alone. The models are much
        surer about a character inside its phrase: read alone, about 8% of correctly read
        characters are flagged, in a phrase about 2% (macOS voice, 100 characters).
        """
        alone = syllables[index:index + 1]
        characters = self.hear_characters(audio)
        heard = verdicts(alone, characters)[0] if len(characters) <= 1 else verdicts(syllables, characters)[index]
        if heard == Verdict.OK:
            return CharCheck(syllables[index])
        jyutping = self.hear_jyutping(audio)
        if min(len(characters), len(jyutping)) <= 1:
            return compare(alone, characters, jyutping)[0]
        return compare(syllables, characters, jyutping)[index]

    def hear_characters(self, audio: np.ndarray) -> list[Heard]:
        return heard_from_text(onnx_ctc.transcribe(self.ctc, audio, SAMPLE_RATE))

    def hear_jyutping(self, audio: np.ndarray) -> list[Heard]:
        return heard_from_jyutping(onnx_whisper.transcribe(self.whisper, audio, SAMPLE_RATE))


def verdicts(syllables: tuple[Syllable, ...], heard: list[Heard]) -> list[Verdict]:
    return [c.verdict for c in score(syllables, heard).chars]


def compare(syllables: tuple[Syllable, ...], characters: list[Heard], jyutping: list[Heard]) -> list[CharCheck]:
    """One CharCheck per syllable from what the two models heard."""
    checks = []
    for a, b in zip(score(syllables, characters).chars, score(syllables, jyutping).chars):
        if a.verdict == Verdict.OK or b.verdict == Verdict.OK:
            checks.append(CharCheck(b.reference))
            continue
        reading = b.heard.reading if b.heard else None
        checks.append(CharCheck(
            reference=b.reference,
            flagged=True,
            verdict=b.verdict,
            heard=b.heard.char if b.heard else '',
            lazy=reading is not None and is_lazy(b.reference, reading),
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
