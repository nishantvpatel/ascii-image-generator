"""Argument parsing only."""
from __future__ import annotations
import argparse


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="ascii-gen", description="Image to ASCII converter (minimal).")
    # Positional (optional) image path
    p.add_argument("input_path", nargs="?", help="Input image file path")
    # Optional explicit flag
    p.add_argument("--input", help="Input image file path (overrides positional)")
    p.add_argument("--output", "-o", help="Output file path")
    # Updated: store directly in 'output_format'
    p.add_argument("--format", "-f", "--output-format", dest="output_format", choices=["text","html","png"], help="Output format")
    p.add_argument("--width", type=int, help="Target character width")
    p.add_argument("--height", type=int, help="Target character height (optional)")
    p.add_argument("--charset-preset", dest="charset_preset", help="Named charset preset")
    p.add_argument("--charset-custom", dest="charset_custom", help="Custom characters dark->light")
    p.add_argument("--contrast", choices=["low","medium","high"], help="Contrast level")
    p.add_argument("--light-scheme", choices=["dark","medium","light"], dest="light_scheme", help="Background/light scheme")
    p.add_argument("--transparent", action="store_true", help="Transparent background (PNG)")
    p.add_argument("--aspect-ratio-mode", dest="aspect_ratio_mode", choices=["auto","preserve","custom"], help="Aspect ratio handling")
    return p


def parse_args(argv=None):
    args = build_parser().parse_args(argv)
    d = vars(args)
    # Normalize to 'input'
    d["input"] = d.get("input") or d.get("input_path")
    return d
