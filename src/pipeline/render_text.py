"""Render glyph matrix to a multi-line string."""
from __future__ import annotations
from typing import List


def render_text(matrix: List[List[str]], cfg) -> str:
    pad = cfg.get("pad", 0) or 0
    lines = ["".join(row) for row in matrix]
    if pad > 0:
        horizontal = " " * pad
        lines = [horizontal + line + horizontal for line in lines]
        empty = "".join([" "] * (len(lines[0])))
        for _ in range(pad):
            lines.insert(0, empty)
            lines.append(empty)
    return "\n".join(lines)
