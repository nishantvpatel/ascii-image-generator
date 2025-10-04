# ASCII Image Generator - Requirements

## Functional Requirements
1. Convert an input raster image (JPEG, PNG, GIF static frame, BMP, WEBP) to ASCII art.
2. Support three output formats:
   - Plain text (.txt)
   - HTML single page (.html)
   - PNG image with optional transparent background (.png)
3. Allow user to configure:
   - Character set: preset ramps or custom string
   - Resolution / size: width, height, auto, fit strategies
   - Aspect ratio handling: auto, preserve, custom
   - Contrast level: low, medium, high
   - Light scheme / polarity: dark, medium, light (affects inversion/background)
   - Output format selection
   - PNG/HTML sizing: char cell dimensions, or target pixel width/height
   - Transparency & background color (PNG)
   - Inversion toggle
   - Padding (characters) around art (text/html) or pixel padding (png)
4. Provide CLI interface.
5. Provide simple web UI (single-page) with drag & drop or file picker.
6. Support custom output path (defaults: stdout for text, derived filename otherwise).
7. Validate configuration and produce helpful error messages.
8. Efficient processing for typical images up to 4000px longest side under 2s on modern CPU.
9. Deterministic output (no randomness unless dithering added; dithering off by default).
10. Optional dithering modes (placeholder for future, may stub initially).

## Non-Functional Requirements
- Code organization: one primary function/feature per file under `src`.
- Test coverage: core mapping, scaling, contrast, renderers, config validation.
- Readability & PEP8 compliance.
- Minimal external deps: Pillow required, FastAPI (or Flask) optional for web API.
- Extensibility: easy to add color/ANSI or new renderers later.
- Accessibility: Web UI keyboard navigable, alt text for image preview.

## Preset Character Ramps (dark → light)
- standard: `@%#*+=-:. `
- dense: `$@B%8&WM#*oahkbdpqwmZ0QLCJUYXzcvunxrjt/|()1{}[]?-_+~<>i!lI;:,\"^`'. `
- blocks: `█▓▒░ `
- minimal: `#:. `

## Contrast Levels
- low: gamma 1.0
- medium: gamma ~0.85
- high: gamma ~0.65 + clip 5% tails or sigmoid curve

## Light Schemes
- dark: black / near-black background, normal ramp
- medium: dim background (#2e2e2e) adjust mid-tones
- light: light background (white) invert mapping if not explicitly inverted

## CLI Examples
```
python -m src.cli.main image.jpg --output out.txt --format text --width 120
python -m src.cli.main image.jpg -o out.html -f html --contrast high --light-scheme light
python -m src.cli.main image.jpg -o out.png -f png --charset-preset dense --width 160 --transparent
```

## Web API
- Endpoint: POST /api/convert (multipart form-data)
- Fields: file, options (JSON)
- Returns: JSON (text/html) or PNG binary

## Constraints & Assumptions
- Animated GIF: only first frame processed (future: multi-frame).
- Color output not in initial scope.
- No external network fetch unless input path is URL (optional feature gated).

## Risks
- Performance degradation with very large images (mitigate via scaling first).
- Font metrics variance causing aspect distortion (allow custom cell size overrides).

## Out of Scope (Initial Version)
- ANSI color, SVG output, streaming conversion, batch folder processing.
