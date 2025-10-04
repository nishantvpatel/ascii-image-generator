"""Determine if mapping should be inverted based on light scheme and explicit flag."""
from __future__ import annotations

def is_inverted(light_scheme: str, invert_flag: bool) -> bool:
    if invert_flag:
        return True
    if light_scheme == "light":
        return True
    return False
