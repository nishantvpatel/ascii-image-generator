"""Render glyph matrix to a PNG (RGBA) image with optional transparency."""
from __future__ import annotations
from typing import List, Tuple
from PIL import Image, ImageDraw, ImageFont

DEFAULT_FONT = ImageFont.load_default()

BACKGROUND_MAP = {
    "dark": (16, 18, 22),
    "medium": (40, 42, 50),
    "light": (247, 249, 251),
}


def _hex_to_rgb(color: str) -> Tuple[int, int, int]:
    stripped = color.lstrip('#')
    return tuple(int(stripped[i:i + 2], 16) for i in (0, 2, 4))


def render_png(matrix: List[List[str]], cfg) -> Image.Image:
    cols = len(matrix[0]) if matrix else 0
    rows = len(matrix)
    cw = cfg.get("char_width_px") or 8
    ch = cfg.get("char_height_px") or 16
    pad = cfg.get("pad", 0) or 0
    transparent = cfg.get("transparent")
    bg_alpha = cfg.get("bg_alpha", 255)
    scheme = cfg.get("light_scheme", "dark")
    bg_rgb = BACKGROUND_MAP.get(scheme, BACKGROUND_MAP["dark"])
    bg_color = (*bg_rgb, 0 if transparent else int(bg_alpha))

    glyph_color = cfg.get("glyph_color", "#D8D8D8")
    glyph_rgb = _hex_to_rgb(glyph_color)
    glyph_fill = (*glyph_rgb, 255)

    width = (cols + pad * 2) * cw
    height = (rows + pad * 2) * ch
    img = Image.new("RGBA", (width, height), bg_color)
    draw = ImageDraw.Draw(img)

    y_offset = pad * ch
    for row_idx, row in enumerate(matrix):
        x_offset = pad * cw
        for ch_idx, glyph in enumerate(row):
            if transparent and glyph == " ":
                pass
            else:
                draw.text((x_offset, y_offset), glyph, font=DEFAULT_FONT, fill=glyph_fill)
            x_offset += cw
        y_offset += ch
    return img
