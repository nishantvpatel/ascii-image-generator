"""Load an image from file path (future: add URL support)."""
from __future__ import annotations
from PIL import Image

def load_image(path: str) -> Image.Image:
    img = Image.open(path)
    if img.mode != "RGB":
        img = img.convert("RGB")
    return img
