"""Map luminance values to glyphs."""
from __future__ import annotations
from typing import Sequence


def map_luminance_to_char(lum: float, charset: Sequence[str], inverted: bool = False) -> str:
    if lum < 0:  # clamp
        lum = 0.0
    elif lum > 1:
        lum = 1.0
    if inverted:
        lum = 1.0 - lum
    idx = int(round(lum * (len(charset) - 1)))
    return charset[idx]
