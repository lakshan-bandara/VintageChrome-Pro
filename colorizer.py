import os
import requests
import click
from pathlib import Path
from deoldify import device
from deoldify.device_id import DeviceId
from deoldify.visualize import *
import torch
import warnings

# Suppress warnings
warnings.filterwarnings("ignore", category=UserWarning, message=".*?Your .*? is not .*?")

# Setup device
device.set_device(DeviceId.GPU0 if torch.cuda.is_available() else DeviceId.CPU)

# Model constants
MODEL_URL = "https://data.deepai.org/deoldify/ColorizeArtistic_gen.pth"
MODEL_PATH = Path("models/ColorizeArtistic_gen.pth")

def download_model():
    """Download the model weights if they don't exist."""
    if not MODEL_PATH.exists():
        MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
        print(f"[*] Downloading model weights to {MODEL_PATH}...")
        response = requests.get(MODEL_URL, stream=True)
        total_size = int(response.headers.get('content-length', 0))
        
        with open(MODEL_PATH, 'wb') as f:
            if total_size == 0:
                f.write(response.content)
            else:
                downloaded = 0
                for data in response.iter_content(chunk_size=4096):
                    downloaded += len(data)
                    f.write(data)
                    done = int(50 * downloaded / total_size)
                    print(f"\r[{'=' * done}{' ' * (50-done)}] {100 * downloaded / total_size:.1f}%", end='')
        print("\n[+] Download complete.")

@click.command()
@click.argument('input_path', type=click.Path(exists=True))
@click.option('--output', '-o', default='output.png', help='Path to save colorized image.')
@click.option('--render_factor', '-r', default=35, type=int, help='Render factor (higher is usually better quality).')
def colorize(input_path, output, render_factor):
    """
    ChromaRestore AI - Colorize Black & White images using Deep Learning.
    """
    print("Welcome to ChromaRestore AI")
    print("-" * 30)
    
    # Ensure model exists
    download_model()
    
    # Load colorizer
    print("[*] Loading AI engine...")
    colorizer = get_image_colorizer(artistic=True)
    
    # Process image
    print(f"[*] Colorizing '{input_path}'...")
    try:
        colorized_img = colorizer.get_colorized_image(input_path, render_factor=render_factor)
        colorized_img.save(output)
        print(f"[+] Success! Colorized image saved to: {output}")
    except Exception as e:
        print(f"[!] Error: {str(e)}")

if __name__ == '__main__':
    colorize()
