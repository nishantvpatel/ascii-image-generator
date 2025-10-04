from __future__ import annotations
from PIL import Image

def quick_image_to_ascii(image_path: str, width: int = 100, charset: str = "@%#*+=-:. "):
    img = Image.open(image_path)
    if img.mode != "RGB":
        img = img.convert("RGB")
    # Compute target height preserving aspect (account for char aspect ~2:1 height:width)
    w_orig, h_orig = img.size
    aspect = h_orig / w_orig
    target_height = max(1, int(aspect * width * 0.5))
    img = img.resize((width, target_height))
    # Convert to luminance
    pixels = img.convert("L").load()
    ramp = charset
    last = len(ramp) - 1
    lines = []
    for y in range(img.height):
        row_chars = []
        for x in range(img.width):
            lum = pixels[x, y] / 255.0
            idx = int(lum * last + 0.5)
            row_chars.append(ramp[idx])
        lines.append("".join(row_chars))
    return "\n".join(lines)