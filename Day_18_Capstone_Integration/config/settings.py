
import os
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Model configuration
MODEL_PATH = BASE_DIR / "models" / "yolo11n.pt"

# Input directory
SAMPLE_IMAGE_DIR = BASE_DIR / "sample_images"

# Results directory
if os.getenv("VERCEL"):
    RESULTS_DIR = Path("/tmp/day18-results")
else:
    RESULTS_DIR = BASE_DIR / "results"

# API configuration
MAX_FILE_SIZE = 4 * 1024 * 1024  # 4 MB
ALLOWED_FORMATS = {"JPEG", "PNG", "WEBP"}

# Create results directory
RESULTS_DIR.mkdir(parents=True, exist_ok=True)




