import urllib.request
import os

# Model download URLs
MODELS = {
    'EDSR_x2.pb': 'https://github.com/Saafke/EDSR_Tensorflow/raw/master/models/EDSR_x2.pb',
    'EDSR_x3.pb': 'https://github.com/Saafke/EDSR_Tensorflow/raw/master/models/EDSR_x3.pb',
    'EDSR_x4.pb': 'https://github.com/Saafke/EDSR_Tensorflow/raw/master/models/EDSR_x4.pb',
    'ESPCN_x2.pb': 'https://github.com/fannymonori/TF-ESPCN/raw/master/export/ESPCN_x2.pb',
    'ESPCN_x3.pb': 'https://github.com/fannymonori/TF-ESPCN/raw/master/export/ESPCN_x3.pb',
    'ESPCN_x4.pb': 'https://github.com/fannymonori/TF-ESPCN/raw/master/export/ESPCN_x4.pb',
    'FSRCNN_x2.pb': 'https://github.com/Saafke/FSRCNN_Tensorflow/raw/master/models/FSRCNN_x2.pb',
    'FSRCNN_x3.pb': 'https://github.com/Saafke/FSRCNN_Tensorflow/raw/master/models/FSRCNN_x3.pb',
    'FSRCNN_x4.pb': 'https://github.com/Saafke/FSRCNN_Tensorflow/raw/master/models/FSRCNN_x4.pb',
    'LapSRN_x2.pb': 'https://github.com/fannymonori/TF-LapSRN/raw/master/export/LapSRN_x2.pb',
    'LapSRN_x4.pb': 'https://github.com/fannymonori/TF-LapSRN/raw/master/export/LapSRN_x4.pb',
    'LapSRN_x8.pb': 'https://github.com/fannymonori/TF-LapSRN/raw/master/export/LapSRN_x8.pb',
}

def download_model(model_name, url):
    if os.path.exists(model_name):
        print(f"✓ {model_name} already exists")
        return True

    try:
        print(f"Downloading {model_name}...")
        urllib.request.urlretrieve(url, model_name)
        print(f"✓ Downloaded {model_name}")
        return True
    except Exception as e:
        print(f"✗ Failed to download {model_name}: {e}")
        return False

if __name__ == "__main__":
    print("AI Image Enhancement Model Downloader\n")
    print("This will download super-resolution models for OpenCV.\n")

    # Download commonly used models
    essential_models = ['EDSR_x2.pb', 'EDSR_x3.pb', 'EDSR_x4.pb']

    print("Downloading essential EDSR models (best quality)...")
    for model in essential_models:
        download_model(model, MODELS[model])

    print("\nDo you want to download additional models? (y/n): ", end="")
    choice = input().lower()

    if choice == 'y':
        print("\nDownloading all available models...")
        for model_name, url in MODELS.items():
            if model_name not in essential_models:
                download_model(model_name, url)

    print("\nDownload complete!")
