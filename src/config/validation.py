"""Configuration validation and normalization."""
from __future__ import annotations
from typing import Dict, Any
import re

VALID_CONTRAST = {"low", "medium", "high"}
VALID_LIGHT = {"dark", "medium", "light"}
VALID_FORMATS = {"text", "html", "png"}
VALID_RESOLUTION = {"auto", "fit-width", "fit-height", "exact"}
VALID_ASPECT = {"auto", "preserve", "custom"}
HEX6_RE = re.compile(r"^[0-9a-fA-F]{6}$")


def validate_config(cfg: Dict[str, Any]) -> Dict[str, Any]:
    errors = []
    if cfg.get("output_format") not in VALID_FORMATS:
        errors.append("output_format invalid")
    if cfg.get("contrast") not in VALID_CONTRAST:
        errors.append("contrast invalid")
    if cfg.get("light_scheme") not in VALID_LIGHT:
        errors.append("light_scheme invalid")
    if cfg.get("resolution_mode") not in VALID_RESOLUTION:
        errors.append("resolution_mode invalid")
    if cfg.get("aspect_ratio_mode") not in VALID_ASPECT:
        errors.append("aspect_ratio_mode invalid")

    charset_preset = cfg.get("charset_preset")
    charset_custom = cfg.get("charset_custom")
    if charset_preset and charset_custom:
        errors.append("Provide either charset_preset or charset_custom, not both")
    if not (charset_preset or charset_custom):
        errors.append("Must provide a charset_preset or charset_custom")

    if cfg.get("resolution_mode") == "exact":
        if not (cfg.get("width") and cfg.get("height")):
            errors.append("exact resolution_mode requires width and height")

    glyph_color = cfg.get("glyph_color")
    if glyph_color:
        if not isinstance(glyph_color, str):
            errors.append("glyph_color must be a hex string")
        else:
            trimmed = glyph_color.strip().lstrip('#')
            if HEX6_RE.fullmatch(trimmed):
                cfg["glyph_color"] = f"#{trimmed.upper()}"
            else:
                errors.append("glyph_color must be 6-digit hexadecimal (e.g. FF6600)")

    if errors:
        raise ValueError(
            "Config validation failed: " + "; ".join(errors)
        )
    if not cfg.get("glyph_color"):
        scheme = cfg.get("light_scheme", "dark")
        if scheme == "light":
            cfg["glyph_color"] = "#222222"
        elif scheme == "medium":
            cfg["glyph_color"] = "#E0E0E0"
        else:
            cfg["glyph_color"] = "#D8D8D8"
    return cfg
