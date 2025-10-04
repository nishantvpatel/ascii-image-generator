# ASCII Image Generator

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Convert images into ASCII art with high-quality output in multiple formats (text, HTML, PNG). Features a modern web interface and powerful command-line tools.

> **⚠️ AI-Generated Code Disclaimer**  
> This codebase has been generated with assistance from AI tools. While functional and tested, please review the code carefully before using in production environments. Use at your own discretion.

## 🚀 Features

- **Multiple Output Formats**: Text, HTML (styled), and PNG images
- **Smart Aspect Ratio**: Maintains original image proportions using font metrics
- **Customizable Character Sets**: Preset options (standard, dense, blocks, minimal) or custom
- **Advanced Styling**: Font selection, color customization, transparency support
- **Two Interfaces**: Modern web GUI and powerful CLI
- **Theme Support**: Light/dark mode with automatic contrast adjustment
- **Real-time Preview**: Zoom, fullscreen, and download capabilities

## 📋 Prerequisites

- Python 3.8+
- Virtual environment (recommended)

## ⚡ Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/nishantvpatel/ascii-image-generator.git
cd ascii-image-generator

# Create and activate virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # macOS/Linux

# Install dependencies
pip install -r dev-requirements.txt
```

## 🖥️ Usage

### Method 1: Web Interface (GUI)

Start the web server:

```bash
uvicorn src.api.create_app:app --reload
```

Open your browser to `http://localhost:8000` to access the web interface.

#### Web Interface Guide

**Source Panel (Left)**
- **Image Upload**: Drag & drop or browse to select an image
- **Original Preview**: Scaled preview of your source image

**Controls Panel (Left)**
- **Output Format**: 
  - `PNG`: High-quality image output with optional transparency
  - `HTML`: Styled web format with customizable fonts and colors
  - `Text`: Plain text ASCII for terminals and text editors

- **Font Options**:
  - `Font Name`: Choose from monospace fonts (Consolas, Courier New, etc.) or auto-detect
  - `Font Size`: 6-72px for PNG/HTML output
  - `Font Color`: Hex color (e.g., FF8800) - auto-adjusts for theme if left blank

- **Dimensions**:
  - `Width/Height`: Specify exact ASCII grid dimensions or leave blank for auto-scaling
  - Auto-scaling maintains aspect ratio using font metrics

- **Character Set**:
  - `Preset`: Pre-defined character ramps optimized for different styles
    - `standard`: `@%#*+=-:. ` (balanced, good for most images)
    - `dense`: `$@B%8&WM#*oahkbdpqwmZ...` (detailed, fine gradients)
    - `blocks`: `█▓▒░ ` (clean, modern look)
    - `minimal`: `#:. ` (simple, high contrast)
  - `Custom`: Define your own character sequence (dark to light order)

- **Image Processing**:
  - `Contrast`: Enhances detail level (low/medium/high)
  - `Light Scheme`: Inverts for light backgrounds (dark/medium/light)

**Output Panel (Right)**
- **Preview**: Real-time result with zoom controls
- **Actions**: Download, copy to clipboard, fullscreen view
- **Theme Toggle**: Switch between light/dark interface themes

### Method 2: Command Line Interface (CLI)

Basic usage:
```bash
python -m src.cli.main input.jpg --output result.txt
```

#### CLI Options

```bash
# Text output with custom dimensions
python -m src.cli.main image.jpg -o output.txt --format text --width 120 --height 40

# HTML output with custom styling
python -m src.cli.main image.jpg -o output.html --format html --font-size 12 --glyph-color "FF6600"

# PNG output with transparency
python -m src.cli.main image.jpg -o output.png --format png --transparent --charset-preset dense

# Custom character set
python -m src.cli.main image.jpg -o output.txt --charset "█▓▒░ "

# Processing options
python -m src.cli.main image.jpg -o output.txt --contrast high --light-scheme light
```

#### CLI Parameters

- `--format`: Output format (`text`, `html`, `png`)
- `--width/--height`: ASCII grid dimensions (auto if omitted)
- `--charset-preset`: Predefined character sets (`standard`, `dense`, `blocks`, `minimal`)
- `--charset`: Custom character string (overrides preset)
- `--contrast`: Detail enhancement (`low`, `medium`, `high`)
- `--light-scheme`: Background adaptation (`dark`, `medium`, `light`)
- `--font-name`: Font family for PNG/HTML output
- `--font-size`: Font size in pixels
- `--glyph-color`: Text color in hex format
- `--transparent`: Enable transparency for PNG output

## 📁 Project Structure

```
src/
├── api/           # FastAPI web server
├── cli/           # Command-line interface
├── config/        # Configuration management
├── io/            # Image loading and saving
├── model/         # Core ASCII conversion logic
├── pipeline/      # Output rendering (text, HTML, PNG)
├── sizing/        # Dimension calculation
├── util/          # Utilities (logging, aspect ratio)
└── web/           # Web interface files
```

## 🛠️ Development

### Testing
```bash
# Run tests
pytest tests/

# Run with coverage
pytest --cov=src tests/
```

### Code Quality
This project follows PEP 8 style guidelines. The codebase includes:
- Type hints for better code clarity
- Comprehensive docstrings
- Modular architecture for easy extension
- Error handling and input validation

## 📖 Examples

### CLI Examples

**Basic text conversion:**
```bash
python -m src.cli.main photo.jpg -o ascii_art.txt
```

**High-detail HTML with custom styling:**
```bash
python -m src.cli.main landscape.png -o web_art.html --format html \
  --charset-preset dense --contrast high --font-size 10 --glyph-color "2E8B57"
```

**Transparent PNG for overlays:**
```bash
python -m src.cli.main logo.png -o ascii_logo.png --format png \
  --transparent --width 80 --charset-preset blocks
```

**Custom character set:**
```bash
python -m src.cli.main portrait.jpg -o custom.txt --charset "●◐○ "
```

### Expected Output Formats

- **Text**: Plain ASCII suitable for terminals, emails, code comments
- **HTML**: Styled output with customizable fonts, colors, and responsive design
- **PNG**: High-quality images with anti-aliasing and transparency support

## 🔧 Configuration

The application uses a hierarchical configuration system:
1. Default values in `src/config/defaults.py`
2. Command-line arguments override defaults
3. Web interface options persist in browser localStorage

Key configuration areas:
- **Font metrics**: Automatic detection for accurate aspect ratios
- **Character sets**: Easily extensible via `src/model/ascii_charset.py`
- **Output rendering**: Modular pipeline in `src/pipeline/`

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

Please ensure your code follows PEP 8 guidelines and includes appropriate tests.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **AI Assistance**: This codebase was developed with AI assistance
- **Pillow Library**: For robust image processing capabilities
- **FastAPI**: For the modern, fast web API framework
- **Community**: Thanks to all contributors and users

## 📞 Support

- **Issues**: Report bugs or request features via [GitHub Issues](https://github.com/yourusername/ascii-image-generator/issues)
- **Documentation**: Check `docs/` folder for detailed technical documentation
- **Examples**: See `Inputs/` folder for sample images and outputs

---

**Remember**: This is AI-generated code. While tested and functional, please review and validate before production use.


