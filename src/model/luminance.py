"""Compute perceived luminance of an RGB tuple."""
from __future__ import annotations

def rgb_to_luminance(r: int, g: int, b: int) -> float:
    return (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255.0
