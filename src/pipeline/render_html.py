"""Render glyph matrix to HTML <pre> block with styling."""
from __future__ import annotations
from typing import List, Dict
import html

SCHEME_STYLES: Dict[str, Dict[str, str]] = {
    "dark": {"bg": "#0f1116"},
    "medium": {"bg": "#252831"},
    "light": {"bg": "#f7f9fb"},
}

FONT_STACKS: Dict[str, str] = {
    "consolas": '"Consolas","Courier New",monospace',
    "courier": '"Courier New","Courier",monospace',
    "lucida": '"Lucida Console","Lucida Sans Typewriter","Courier New",monospace',
    "dejavu": '"DejaVu Sans Mono","Consolas","Courier New",monospace',
    "inconsolata": '"Inconsolata","Consolas","Courier New",monospace',
    "sourcecode": '"Source Code Pro","Consolas","Courier New",monospace',
}


def _font_stack(raw: str | None) -> str:
    if not raw:
        return 'monospace'
    lowered = raw.lower()
    if lowered in FONT_STACKS:
        return FONT_STACKS[lowered]
    safe = ''.join(ch for ch in raw if ch.isalnum() or ch in {' ', '-', '_', ','})
    return safe or 'monospace'


def render_html(matrix: List[List[str]], cfg) -> str:
    scheme = cfg.get("light_scheme", "dark")
    colors = SCHEME_STYLES.get(scheme, SCHEME_STYLES["dark"])
    bg = colors["bg"]
    text_color = cfg.get("glyph_color", "#D8D8D8")
    font_size = int(cfg.get("font_size") or 14)
    line_height = cfg.get("line_height") or 1.0
    padding = int((cfg.get("pad") or 0) * (font_size / 1.6))
    font_stack = _font_stack(cfg.get("font_name"))

    ascii_text = "\n".join("".join(row) for row in matrix)
    escaped = html.escape(ascii_text)
    style = (
        f"body{{margin:0;background:{bg};}}"
        f"pre{{margin:0;padding:{padding}px;color:{text_color};"
        f"font-family:{font_stack};font-size:{font_size}px;line-height:{line_height};white-space:pre;}}"
    )
    return (
        "<html><head><meta charset='utf-8'>"
        f"<style>{style}</style></head>"
        f"<body><pre>{escaped}</pre></body></html>"
    )
