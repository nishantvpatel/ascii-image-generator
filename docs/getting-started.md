# Getting Started - ASCII Image Generator

## 1. Environment Setup
Create and activate a virtual environment, then install dependencies.
```
python -m venv .venv
.venv\Scripts\activate
pip install pillow fastapi uvicorn pytest
```
(If you choose Flask instead of FastAPI: `pip install flask`)

## 2. Project Layout
See `design.md` for full module list. Each file implements a single function/feature.

## 3. Basic CLI Usage (planned)
```
python -m src.cli.main input.jpg --output out.txt --format text --width 100
python -m src.cli.main input.jpg -o out.html -f html --contrast high --light-scheme light
python -m src.cli.main input.jpg -o out.png -f png --charset-preset dense --width 160 --transparent --aspect-ratio-mode auto
```

## 4. Web API (planned)
Run development server (FastAPI example):
```
uvicorn src.api.create_app:app --reload
```
Open browser to `http://localhost:8000` and load `src/web/index.html` (or serve statically).

POST `/api/convert` with multipart form-data:
- file: image file
- options: JSON string of config

## 5. Add a New Charset Preset
Edit `src/model/ascii_charset.py` to include a new preset name and character ramp (dark→light order).

## 6. Running Tests
```
pytest -q
```

## 7. Development Tips
- Keep each module focused; avoid circular imports.
- Add docstrings for each public function.
- Use `validation.py` to centralize config rules.
- Start with core text rendering before implementing PNG & HTML.

## 8. Roadmap (initial milestones)
1. Core luminance + charset mapping + text renderer
2. Scaling & aspect ratio handling
3. HTML renderer
4. PNG renderer (transparent support)
5. CLI integration
6. Config validation
7. Web API + frontend page
8. Tests & optimization

## 9. Troubleshooting
- If output looks vertically squashed: adjust `char_height_px` or aspect ratio mode.
- If PNG is blank: confirm contrast not clipping to extremes.
- If custom charset reversed: use `--invert` or switch light scheme.

## 10. License
Choose a license (e.g., MIT) and add `LICENSE` file.
