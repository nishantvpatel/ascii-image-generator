"""Apply contrast adjustments to a luminance value (0..1)."""
from __future__ import annotations

def adjust_contrast(value: float, level: str) -> float:
    if value < 0:
        value = 0.0
    elif value > 1:
        value = 1.0
    if level == "low":
        gamma = 1.0
    elif level == "medium":
        gamma = 0.85
    elif level == "high":
        gamma = 0.65
    else:
        raise ValueError("Invalid contrast level")
    return pow(value, gamma)
