"""Conversion endpoint implementation (simplified)."""
from __future__ import annotations
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from fastapi.responses import JSONResponse, Response
from PIL import Image
import io, json
from src.config.load_config import load_config
from src.config.validation import validate_config
from src.model.ascii_charset import resolve_charset
from src.model.scaler import compute_target_size
from src.pipeline.generate_matrix import image_to_matrix
from src.pipeline.render_text import render_text
from src.pipeline.render_html import render_html
from src.pipeline.render_png import render_png

router = APIRouter()

@router.post("/convert")
async def convert_image(file: UploadFile = File(...), options: str = Form("{}")):
    try:
        opt = json.loads(options)
    except json.JSONDecodeError as e:
        raise HTTPException(status_code=400, detail=f"Invalid options JSON: {e}")
    raw_bytes = await file.read()
    try:
        img = Image.open(io.BytesIO(raw_bytes))
        if img.mode != "RGB":
            img = img.convert("RGB")
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Invalid image: {e}")

    cfg = load_config(opt)
    # Supply minimal charset fallback if user omitted
    if not (cfg.get("charset_preset") or cfg.get("charset_custom")):
        cfg["charset_preset"] = "standard"
    cfg = validate_config(cfg)

    cols, rows = compute_target_size(img.width, img.height, cfg)
    cfg["target_cols"], cfg["target_rows"] = cols, rows
    charset = resolve_charset(cfg.get("charset_preset"), cfg.get("charset_custom"))
    matrix = image_to_matrix(img, cfg, charset)
    fmt = cfg.get("output_format")
    if fmt == "text":
        text = render_text(matrix, cfg)
        return JSONResponse({"format": "text", "data": text})
    elif fmt == "html":
        html = render_html(matrix, cfg)
        return JSONResponse({"format": "html", "data": html})
    elif fmt == "png":
        png_img = render_png(matrix, cfg)
        buf = io.BytesIO()
        png_img.save(buf, format="PNG")
        return Response(content=buf.getvalue(), media_type="image/png")
    else:
        raise HTTPException(status_code=400, detail="Unsupported output_format")
