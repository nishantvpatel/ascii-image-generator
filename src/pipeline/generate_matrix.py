"""Generate 2D glyph matrix from an image (placeholder uses Pillow naive loops)."""
from __future__ import annotations
from typing import List
from PIL import Image
from src.model.luminance import rgb_to_luminance
from src.model.contrast_adjust import adjust_contrast
from src.model.brightness_map import map_luminance_to_char
from src.model.inversion import is_inverted


def image_to_matrix(img: Image.Image, cfg, charset) -> List[List[str]]:
    # Resize first
    cols, rows = cfg["target_cols"], cfg["target_rows"]
    resized = img.resize((cols, rows))
    inverted = is_inverted(cfg.get("light_scheme"), cfg.get("invert"))
    matrix: List[List[str]] = []
    pixels = resized.load()
    for y in range(rows):
        row = []
        for x in range(cols):
            r, g, b = pixels[x, y][:3]
            lum = rgb_to_luminance(r, g, b)
            lum = adjust_contrast(lum, cfg.get("contrast"))
            ch = map_luminance_to_char(lum, charset, inverted=inverted)
            row.append(ch)
        matrix.append(row)
    return matrix
