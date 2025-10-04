"""Resolve ASCII charset from preset or custom string."""
from __future__ import annotations
from typing import List

PRESETS = {
    "standard": "@%#*+=-:. ",
    "dense": "$@B%8&WM#*oahkbdpqwmZ0QLCJUYXzcvunxrjt/|()1{}[]?-_+~<>i!lI;:,\"^`'. ",
    "blocks": "█▓▒░ ",
    "minimal": "#:. ",
}


def resolve_charset(preset: str | None, custom: str | None) -> List[str]:
    if preset and custom:
        raise ValueError("Cannot specify both preset and custom charset")
    if not (preset or custom):
        raise ValueError("Must supply a preset or custom charset")
    chars = list(custom) if custom else list(PRESETS[preset])
    if len(chars) < 2:
        raise ValueError("Charset must have at least 2 characters")
    return chars
