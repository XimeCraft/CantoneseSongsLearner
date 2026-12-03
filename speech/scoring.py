"""Align what a model heard to the reference syllables and judge each one.

Pipeline for one lyric line:
    heard = heard_from_text(transcript)      # model wrote characters -> readings
    heard = heard_from_jyutping(transcript)  # or: model wrote Jyutping directly
    result = score(syllables, heard)         # align, then judge per character

Rules:
- A heard character equal to the reference character (after converting both
  to Traditional) is correct without looking at readings. This avoids false
  positives from the character-to-Jyutping conversion.
- Otherwise its single reading is compared with every reference candidate
  ("gok3/gaau3" accepts either). The closest candidate decides the verdict.
- Alignment is a weighted edit distance, so an inserted or dropped character
  does not shift every later comparison.
"""

import re
from collections.abc import Sequence
from dataclasses import dataclass
from enum import Enum

from jyutping import split
from speech.lyrics import CJK, Reading, Syllable
from speech.to_jyutping import to_readings, to_traditional


class Verdict(str, Enum):
    OK = "ok"
    INITIAL = "initial"  # only the initial is wrong
    FINAL = "final"  # only the final is wrong
    BOTH = "both"
    MISSING = "missing"  # the model wrote nothing for this character
    UNKNOWN = "unknown"  # the model wrote a character with no known reading


@dataclass(frozen=True)
class Heard:
    char: str  # the character the model wrote, or the Jyutping syllable for a Jyutping model
    reading: Reading | None


@dataclass(frozen=True)
class CharResult:
    reference: Syllable
    heard: Heard | None  # None when MISSING
    verdict: Verdict


@dataclass(frozen=True)
class LineResult:
    chars: tuple[CharResult, ...]  # one per reference syllable, in order
    extra: tuple[Heard, ...]  # heard characters aligned to no reference syllable


INSERT_COST = 1.0
DELETE_COST = 1.0

_JYUTPING_TOKEN = re.compile(r"[a-z]+")  # letters of one syllable; tone digits and punctuation separate tokens


def heard_from_text(text: str) -> list[Heard]:
    """Heard syllables from a model that writes Chinese characters."""
    chars = CJK.findall(text)
    readings = to_readings(text)
    if len(chars) != len(readings):
        raise ValueError(f"{len(chars)} characters but {len(readings)} readings in {text!r}")
    return [Heard(c, r) for c, r in zip(chars, readings)]


def heard_from_jyutping(text: str) -> list[Heard]:
    """Heard syllables from a model that writes Jyutping, e.g. "hung can piu" or "hung4 can4".

    Tone digits are dropped. `char` holds the syllable as written, since there is
    no character. A token that is not a valid syllable gets reading None and is
    judged "unknown" rather than being dropped.
    """
    return [Heard(token, split(token)) for token in _JYUTPING_TOKEN.findall(text.lower())]


def judge(reference: Syllable, heard: Heard) -> Verdict:
    if to_traditional(heard.char) == to_traditional(reference.char):
        return Verdict.OK
    if heard.reading is None:
        return Verdict.UNKNOWN
    initial, final = heard.reading
    # The best candidate is the one with the most matching parts.
    initial_ok, final_ok = max(
        ((initial == ref_i, final == ref_f) for ref_i, ref_f in sorted(reference.readings)),
        key=sum,
    )
    if initial_ok and final_ok:
        return Verdict.OK
    if final_ok:
        return Verdict.INITIAL
    if initial_ok:
        return Verdict.FINAL
    return Verdict.BOTH


def substitution_cost(reference: Syllable, heard: Heard) -> float:
    """0 for a match, 0.5 when the initial or the final matches, 1 otherwise."""
    return {
        Verdict.OK: 0.0,
        Verdict.INITIAL: 0.5,
        Verdict.FINAL: 0.5,
        Verdict.BOTH: 1.0,
        Verdict.UNKNOWN: 1.0,
    }[judge(reference, heard)]


def score(reference: Sequence[Syllable], heard: Sequence[Heard]) -> LineResult:
    n, m = len(reference), len(heard)
    # cost[i][j]: cheapest alignment of reference[:i] with heard[:j]
    cost = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        cost[i][0] = i * DELETE_COST
    for j in range(1, m + 1):
        cost[0][j] = j * INSERT_COST
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            cost[i][j] = min(
                cost[i - 1][j - 1] + substitution_cost(reference[i - 1], heard[j - 1]),
                cost[i - 1][j] + DELETE_COST,
                cost[i][j - 1] + INSERT_COST,
            )

    # Walk back from the end. On ties prefer pairing, then a missing character.
    chars: list[CharResult] = []
    extra: list[Heard] = []
    i, j = n, m
    while i > 0 or j > 0:
        if i > 0 and j > 0:
            ref, h = reference[i - 1], heard[j - 1]
            if cost[i][j] == cost[i - 1][j - 1] + substitution_cost(ref, h):
                chars.append(CharResult(ref, h, judge(ref, h)))
                i, j = i - 1, j - 1
                continue
        if i > 0 and cost[i][j] == cost[i - 1][j] + DELETE_COST:
            chars.append(CharResult(reference[i - 1], None, Verdict.MISSING))
            i -= 1
        else:
            extra.append(heard[j - 1])
            j -= 1
    return LineResult(chars=tuple(reversed(chars)), extra=tuple(reversed(extra)))
