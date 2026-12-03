"""Reference Jyutping of a lyric line.

A song file holds pairs of lines: Chinese text, then space-separated Jyutping with one
token per character. Tones are dropped: each character keeps only its (initial, final)
candidates, because the models do not judge tones.
"""

import re
from dataclasses import dataclass

from jyutping import split

CJK = re.compile(r"[一-鿿]")
_SYLLABLE = re.compile(r"([a-z]+)(\d*)")

Reading = tuple[str, str]  # (initial, final); initial is "" for a zero initial


class LyricsFormatError(ValueError):
    pass


@dataclass(frozen=True)
class Syllable:
    char: str
    raw: str  # token as written in the file, e.g. "gok3/gaau3"
    readings: frozenset[Reading]


def parse_reading(token: str) -> frozenset[Reading]:
    """Parse one Jyutping token into its (initial, final) candidates.

    Handles alternatives ("gok3/gaau3"), an empty alternative ("zoek6/"),
    missing or multi-digit tones ("wui", "cung45") and parentheses.
    Raises LyricsFormatError instead of returning nothing.
    """
    readings = set()
    for alt in token.strip("()~").split("/"):
        if not alt:
            continue
        match = _SYLLABLE.fullmatch(alt.lower())
        if match is None:
            raise LyricsFormatError(f"not a Jyutping syllable: {alt!r} in {token!r}")
        parts = split(match.group(1))
        if parts is None:
            raise LyricsFormatError(f"unknown initial/final: {alt!r} in {token!r}")
        readings.add(parts)
    if not readings:
        raise LyricsFormatError(f"no reading in {token!r}")
    return frozenset(readings)


def parse_line(text: str, jyutping: str) -> tuple[Syllable, ...]:
    """The characters of a lyric line with their readings.

    Raises LyricsFormatError when characters and Jyutping tokens do not pair up
    one to one, as in lines with English words.
    """
    chars = CJK.findall(text)
    tokens = jyutping.split()
    if len(chars) != len(tokens):
        raise LyricsFormatError(f"{len(chars)} characters but {len(tokens)} Jyutping tokens")
    return tuple(Syllable(char=c, raw=t, readings=parse_reading(t)) for c, t in zip(chars, tokens))
