"""Save output based on format."""
from __future__ import annotations
from pathlib import Path


def save_output(data, cfg):
    out_path = cfg.get("output_path")
    fmt = cfg.get("output_format")
    if not out_path:
        if fmt == "text":
            print(data)
            return
        else:
            raise ValueError("Output path required for non-text formats")
    p = Path(out_path)
    if fmt == "text":
        p.write_text(data, encoding="utf-8")
    elif fmt == "html":
        p.write_text(data, encoding="utf-8")
    elif fmt == "png":
        data.save(str(p))
    else:
        raise ValueError("Unknown output format")
