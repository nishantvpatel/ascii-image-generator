# ASCII Image Generator - Design

## Architecture Overview
A modular, pipeline-based architecture. Each discrete responsibility is isolated in a single file for clarity and testability.

Flow:
1. Load image -> PIL Image (RGB)
2. Convert to luminance matrix
3. Apply contrast curve
4. Resize to target character grid (respect aspect ratio)
5. (Optional) Dither luminance (future)
6. Map luminance values to glyphs using ordered charset
7. Build glyph matrix
8. Render via selected renderer (text/html/png)
9. Save or emit output

## Module Structure (`src/`)
```
config/
  defaults.py          # DEFAULT_CONFIG dict
  load_config.py       # merge: defaults + CLI args + env + explicit
  validation.py        # validate & normalize config
cli/
  parse_args.py        # argparse only
  main.py              # entrypoint wiring pipeline
io/
  image_loader.py      # open path / URL -> PIL Image
  image_saver.py       # write text/html/png dispatch
model/
  ascii_charset.py     # resolve preset/custom ordered charset
  brightness_map.py    # map luminance -> glyph using charset
  contrast_adjust.py   # gamma / sigmoid adjustments
  luminance.py         # compute perceived luminance (Y)
  scaler.py            # compute target (cols, rows)
  inversion.py         # polarity adjustments (light scheme / invert)
sizing/
  aspect_ratio_mode.py # determine char aspect ratio
  char_cell_dimensions.py # resolve char cell pixel size
  final_surface_size.py   # compute final output pixel dimensions
pipeline/
  generate_matrix.py   # orchestrate mapping to 2D glyph array
  render_text.py       # matrix -> string
  render_html.py       # matrix -> HTML string
  render_png.py        # matrix -> RGBA PIL Image
util/
  aspect_ratio.py      # constants for default monospace aspect
  logger.py            # configured logger factory
web/
  index.html           # single page UI
  style.css            # basic styling
  app.js               # event handling & preview
  api_client.js        # fetch wrapper
api/
  create_app.py        # build FastAPI/Flask app
  routes_convert.py    # /api/convert route
  response_builders.py # helpers for responses
```

## Key Data Structures
- Config (dict) normalized keys.
- Glyph matrix: list[list[str]] (rows x cols)
- Luminance matrix: list[list[float]] values 0..1

## Important Algorithms
### Luminance
Use ITU-R BT.709: Y = 0.2126 R + 0.7152 G + 0.0722 B; divide by 255.

### Contrast
Gamma curve: y = pow(x, gamma). For high: apply percentile clip (2.5% low/high) then re-normalize.

### Scaling
Given desired columns (width) and image aspect (w/h): rows = round(h / w * cols * char_aspect_ratio).
Auto mode: choose cols so that max(cols, rows) ≈ 120 while preserving aspect.

### Charset Mapping
Index = int(lum * (len(charset)-1) + 0.5) after adjustments (or reversed if inverted).

### PNG Rendering
- Determine cell size (cell_w, cell_h)
- Create transparent RGBA canvas (if transparent)
- Draw each glyph via ImageDraw.text at (col*cell_w, row*cell_h)
- Optional: treat space (or last char) as transparent pixel region

## Aspect Ratio Handling
- auto: default char aspect constant (e.g., 0.5 width/height ratio)
- preserve: maintain original image pixel aspect
- custom: user supplies char_width_px & char_height_px to derive ratio

## Configuration Validation Highlights
- Exactly one of charset_preset or charset_custom (unless custom absent).
- If resolution_mode == exact must supply width and height.
- If output_format == png and output_pixel_width provided without height -> compute from aspect if maintain_aspect true else error.

## Web UI Interaction
- POST /api/convert with image + JSON options
- For text/html returns JSON: {format: 'text'|'html', data: '...'}
- For png returns raw image bytes; client converts to object URL

## Logging
- INFO: high-level steps
- DEBUG: dimensions, timing per stage (future optional timing module)

## Extensibility
Add color: introduce color quantization and ANSI renderer module.
Add streaming: yield lines progressively from pipeline.

## Sequence (Pseudocode)
```
img = load_image(cfg.input_path)
lum = to_luminance(img)
lum2 = adjust_contrast(lum, cfg.contrast)
cols, rows = compute_target_size(img.size, cfg)
lum_resized = resize_matrix(lum2, cols, rows)
charset = resolve_charset(cfg)
lum_final = maybe_invert(lum_resized, cfg)
matrix = map_luminance_to_glyphs(lum_final, charset)
if cfg.output_format == 'text': out = render_text(matrix, cfg)
elif cfg.output_format == 'html': out = render_html(matrix, cfg)
else: out = render_png(matrix, cfg)
save_output(out, cfg)
```

## Testing Strategy
Unit tests per file to validate pure functions. Renderer tests assert structure or PNG size / transparency presence. Config tests ensure invalid combos raise.

## Performance Considerations
- Perform scaling before mapping to reduce work.
- Avoid converting to numpy initially; plain Python + Pillow should suffice for moderate sizes.
- Potential optimization path: optional numpy dependency gated by availability.

## Security
- Limit maximum pixels (e.g., > 20 MP reject) to avoid memory issues via validation.

## Future Ideas
- Drag & drop multiple images batch convert in web UI.
- Worker thread pool for parallel conversions.
- Save/load user preset configurations.
