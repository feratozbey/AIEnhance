# AI Image Enhancement

A Python application for AI-powered image upscaling using OpenCV's DNN Super-Resolution models.

## Features

- AI-powered image super-resolution
- Multiple models: EDSR, ESPCN, FSRCNN, LapSRN
- Support for 2x, 3x, and 4x upscaling
- Fallback to high-quality cubic interpolation if models aren't available

## Installation

1. Create and activate virtual environment (if not already done):
```bash
python -m venv .venv
.venv\Scripts\activate  # On Windows
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Download AI models:
```bash
python download_models.py
```

## Usage

1. Place your input image as `input.png` in the project directory

2. Configure settings in `app.py`:
   - `MODEL_NAME`: Choose from 'EDSR', 'ESPCN', 'FSRCNN', 'LapSRN'
   - `SCALE`: Choose 2, 3, or 4 (depending on model)
   - `INPUT_IMAGE`: Input file path
   - `OUTPUT_IMAGE`: Output file path

3. Run the enhancement:
```bash
python app.py
```

4. Find your enhanced image as `output.png`

## Available Models

- **EDSR** (Enhanced Deep Super-Resolution): Best quality, slower
- **ESPCN** (Efficient Sub-Pixel CNN): Fast, good quality
- **FSRCNN** (Fast Super-Resolution CNN): Very fast, decent quality
- **LapSRN** (Laplacian Pyramid SR Network): Good for high upscaling factors

## Model Comparison

| Model | Quality | Speed | Scales Available |
|-------|---------|-------|------------------|
| EDSR  | Best    | Slow  | 2x, 3x, 4x       |
| LapSRN| Good    | Medium| 2x, 4x, 8x       |
| FSRCNN| Decent  | Fast  | 2x, 3x, 4x       |
| ESPCN | Good    | Fast  | 2x, 3x, 4x       |

## Requirements

- Python 3.7+
- opencv-contrib-python
- numpy

## Notes

- If models aren't downloaded, the app will automatically use cubic interpolation
- First run with a model may be slow as it initializes
- Larger images will take longer to process
- For best results, use EDSR model with clean input images
