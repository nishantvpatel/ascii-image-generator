"""Default configuration values for ASCII Image Generator."""

DEFAULT_CONFIG = {
    "output_format": "text",  # text | html | png
    "charset_preset": "standard",
    "resolution_mode": "auto",  # auto | fit-width | fit-height | exact
    "contrast": "medium",  # low | medium | high
    "light_scheme": "dark",  # dark | medium | light
    "scale": 1.0,
    "transparent": False,
    "pad": 0,
    "line_height": 1.0,
    "aspect_ratio_mode": "auto",  # auto | preserve | custom
    "invert": False,
    "maintain_aspect": True,
    # Sizing specifics (optional)
    "char_width_px": None,
    "char_height_px": None,
    "output_pixel_width": None,
    "output_pixel_height": None,
    "bg_alpha": 255,
}
