"""Create FastAPI app with static asset mounting and root index route."""
from __future__ import annotations
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from starlette.staticfiles import StaticFiles
from pathlib import Path
from src.api.routes_convert import router as convert_router

app = FastAPI(title="ASCII Image Generator API")
app.include_router(convert_router, prefix="/api")

# Determine web directory (where index.html, style.css, app.js live)
_web_dir = Path(__file__).resolve().parent.parent / "web"
_index_file = _web_dir / "index.html"

# Mount static files (CSS/JS) under /static
app.mount("/static", StaticFiles(directory=str(_web_dir)), name="static")


@app.get("/")
async def root():
    if not _index_file.exists():
        return HTMLResponse("<h1>index.html not found</h1>", status_code=500)
    html = _index_file.read_text(encoding="utf-8")
    return HTMLResponse(html)
