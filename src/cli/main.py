"""CLI entrypoint wiring configuration + pipeline."""
from __future__ import annotations
import sys
from pathlib import Path
from src.cli.parse_args import parse_args
from src.config.load_config import load_config
from src.config.validation import validate_config
# Added imports for full pipeline rendering
from src.io.image_loader import load_image
from src.model.ascii_charset import resolve_charset
from src.model.scaler import compute_target_size
from src.pipeline.generate_matrix import image_to_matrix
from src.pipeline.render_text import render_text
from src.pipeline.render_html import render_html
from src.pipeline.render_png import render_png
from src.io.image_saver import save_output


def run(cfg):
    # Validate input presence
    input_path = cfg.get("input")
    if not input_path:
        print("Error: no input image path provided", file=sys.stderr)
        return 1
    if not Path(input_path).is_file():
        print(f"Error: input file not found: {input_path}", file=sys.stderr)
        return 1

    try:
        img = load_image(input_path)
        # Determine target cols/rows
        cols, rows = compute_target_size(img.width, img.height, cfg)
        cfg["target_cols"], cfg["target_rows"] = cols, rows
        # Charset
        charset = resolve_charset(cfg.get("charset_preset"), cfg.get("charset_custom"))
        # Matrix
        matrix = image_to_matrix(img, cfg, charset)
        fmt = cfg.get("output_format")
        if fmt == "text":
            output = render_text(matrix, cfg)
        elif fmt == "html":
            output = render_html(matrix, cfg)
        elif fmt == "png":
            output = render_png(matrix, cfg)
        else:
            print(f"Error: unsupported output_format '{fmt}'", file=sys.stderr)
            return 1
        save_output(output, cfg)
        if not cfg.get("output_path") and fmt != "text":
            print("Warning: non-text format usually requires --output path.", file=sys.stderr)
        return 0
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


def main(argv=None):
    raw = parse_args(argv)
    cfg = load_config(raw)
    # Map CLI '--output' to generic output_path used by saver
    if cfg.get("output"):
        cfg["output_path"] = cfg.get("output")
    # If legacy 'format' was ever present (defensive), sync to output_format
    if "format" in cfg and cfg.get("format") and not cfg.get("output_format"):
        cfg["output_format"] = cfg["format"]
    cfg = validate_config(cfg)
    return run(cfg)


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
