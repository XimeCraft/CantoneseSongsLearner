"""Convert Chinese text written by a model to per-character readings.

The reference readings come from the lyrics files; only text produced by a model needs
converting. Each CJK character maps to one (initial, final) pair, or None when the
library has no reading for it. Other characters are dropped, so the result lines up
with lyrics.CJK.findall(text).

ToJyutping reads Traditional Chinese best, so convert first with to_traditional().
"""

import opencc
import ToJyutping

from jyutping import split
from speech.lyrics import CJK, Reading

_S2HK = opencc.OpenCC("s2hk")  # Simplified -> Hong Kong Traditional


def to_traditional(text: str) -> str:
    """Convert Simplified to Hong Kong Traditional; Traditional text is unchanged."""
    return _S2HK.convert(text)


def _reading(token: str | None) -> Reading | None:
    """'gok3' -> ('g', 'ok'); None stays None."""
    return split(token.rstrip("0123456789")) if token else None


def to_readings(text: str) -> list[Reading | None]:
    traditional = to_traditional(text)
    return [_reading(j) for char, j in ToJyutping.get_jyutping_list(traditional) if CJK.fullmatch(char)]
