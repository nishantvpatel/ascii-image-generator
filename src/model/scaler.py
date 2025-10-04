"""Compute target grid size given config and image dimensions."""
from __future__ import annotations
from typing import Tuple

DEFAULT_MAX_DIM = 120
DEFAULT_CHAR_ASPECT = 2.0  # char height ~= 2 * width


def compute_target_size(img_w: int, img_h: int, cfg) -> Tuple[int, int]:
    mode = cfg.get("resolution_mode")
    width = cfg.get("width")
    height = cfg.get("height")
    aspect_ratio = img_h / img_w if img_w else 1.0
    char_aspect = 1 / DEFAULT_CHAR_ASPECT  # width/height ratio

    # Explicit mode handling first
    if mode == "exact" and width and height:
        cols, rows = width, height
    elif mode == "fit-width" and width:
        cols = width
        rows = int(round(aspect_ratio * cols * char_aspect))
    elif mode == "fit-height" and height:
        rows = height
        cols = int(round(rows / (aspect_ratio * char_aspect)))
    else:
        # Inference: if user provided dimensions but left mode 'auto'
        if width and height:
            cols, rows = width, height  # treat as exact
        elif width:
            cols = width
            rows = int(round(aspect_ratio * cols * char_aspect))
        elif height:
            rows = height
            cols = int(round(rows / (aspect_ratio * char_aspect)))
        else:
            # Pure auto fallback (original behavior)
            cols = int(round(DEFAULT_MAX_DIM / max(aspect_ratio * char_aspect, 1)))
            rows = int(round(aspect_ratio * cols * char_aspect))

    scale = cfg.get("scale", 1.0) or 1.0
    cols = max(1, int(round(cols * scale)))
    rows = max(1, int(round(rows * scale)))
    return cols, rows
