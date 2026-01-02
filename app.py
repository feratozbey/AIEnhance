import os
import cv2
import numpy as np

# Config
INPUT_IMAGE = "input.png"
OUTPUT_IMAGE = "output.png"

# Model settings
# Options: 'EDSR', 'ESPCN', 'FSRCNN', 'LapSRN'
# Scales: 2, 3, or 4 (depending on model)
MODEL_NAME = 'EDSR'  # EDSR generally gives best quality
SCALE = 4  # Upscale factor (2, 3, or 4)

print(f"OpenCV DNN Super-Resolution Image Enhancer")
print(f"Input: {INPUT_IMAGE} -> Output: {OUTPUT_IMAGE}")
print(f"Model: {MODEL_NAME}, Scale: {SCALE}x\n")

# Load image
print(f"Loading input image: {INPUT_IMAGE}")
if not os.path.exists(INPUT_IMAGE):
    print(f"Error: Input image '{INPUT_IMAGE}' not found!")
    exit(1)

try:
    img = cv2.imread(INPUT_IMAGE, cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError("Failed to read image")
    print(f"Image loaded: {img.shape[1]}x{img.shape[0]} pixels\n")
except Exception as e:
    print(f"Error loading image: {e}")
    exit(1)

# Initialize super-resolution model
print(f"Loading {MODEL_NAME} model for {SCALE}x upscaling...")
try:
    sr = cv2.dnn_superres.DnnSuperResImpl_create()

    # Model paths (these models are included with opencv-contrib-python)
    model_paths = {
        'EDSR': f'EDSR_x{SCALE}.pb',
        'ESPCN': f'ESPCN_x{SCALE}.pb',
        'FSRCNN': f'FSRCNN_x{SCALE}.pb',
        'LapSRN': f'LapSRN_x{SCALE}.pb'
    }

    model_file = model_paths.get(MODEL_NAME, f'EDSR_x{SCALE}.pb')

    # Check if model file exists locally, if not download it
    if not os.path.exists(model_file):
        print(f"Model file not found locally. You need to download it from:")
        print(f"https://github.com/Saafke/EDSR_Tensorflow/raw/master/models/{model_file}")
        print(f"\nFor now, using simple upscaling instead...\n")
        # Use simple interpolation as fallback
        output = cv2.resize(img, None, fx=SCALE, fy=SCALE, interpolation=cv2.INTER_CUBIC)
    else:
        sr.readModel(model_file)
        sr.setModel(MODEL_NAME.lower(), SCALE)
        print("Model loaded successfully\n")

        # Run enhancement
        print(f"Enhancing image (this may take a minute)...")
        output = sr.upsample(img)

    print(f"Enhancement complete! Output size: {output.shape[1]}x{output.shape[0]} pixels\n")

except Exception as e:
    print(f"Error during enhancement, using simple upscaling: {e}\n")
    # Fallback to basic interpolation
    output = cv2.resize(img, None, fx=SCALE, fy=SCALE, interpolation=cv2.INTER_CUBIC)
    print(f"Simple upscaling complete! Output size: {output.shape[1]}x{output.shape[0]} pixels\n")

# Save result
print(f"Saving to {OUTPUT_IMAGE}...")
cv2.imwrite(OUTPUT_IMAGE, output)
print(f"Successfully saved: {OUTPUT_IMAGE}")
