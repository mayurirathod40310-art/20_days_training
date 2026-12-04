
import io
import sys
from pathlib import Path

from fastapi.testclient import TestClient
from PIL import Image

# Add Day 18 project directory to Python path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DAY18_PATH = PROJECT_ROOT / "Day_18_Capstone_Integration"

sys.path.insert(0, str(DAY18_PATH))

# Ensure the correct Day 18 main module is imported
sys.modules.pop("main", None)

import main


def create_test_image():
    """Create a small valid JPEG image for testing."""
    image = Image.new("RGB", (100, 100), color="white")
    image_bytes = io.BytesIO()
    image.save(image_bytes, format="JPEG")
    image_bytes.seek(0)
    return image_bytes


def mock_inference(model, image, filename):
    """Return a sample inference response."""
    return {
        "filename": filename,
        "total_detections": 1,
        "detections": [
            {
                "class_name": "car",
                "confidence": 0.95,
                "bbox": [10.0, 20.0, 80.0, 90.0]
            }
        ],
        "annotated_image": "results/test_annotated.jpg",
        "result_json": "results/test.json"
    }


def test_health_endpoint(monkeypatch):
    """Test the health endpoint."""
    monkeypatch.setattr(main, "model", object())

    client = TestClient(main.app)
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    assert response.json()["model_loaded"] is True


def test_valid_image(monkeypatch):
    """Test prediction with a valid image."""
    monkeypatch.setattr(main, "model", object())
    monkeypatch.setattr(main, "run_inference", mock_inference)

    client = TestClient(main.app)

    response = client.post(
        "/predict",
        files={
            "file": (
                "car.jpg",
                create_test_image(),
                "image/jpeg"
            )
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["filename"] == "car.jpg"
    assert data["total_detections"] == 1
    assert data["detections"][0]["class_name"] == "car"
    assert data["detections"][0]["confidence"] == 0.95
    assert len(data["detections"][0]["bbox"]) == 4


def test_invalid_file(monkeypatch):
    """Test rejection of unsupported file types."""
    monkeypatch.setattr(main, "model", object())

    client = TestClient(main.app)

    response = client.post(
        "/predict",
        files={
            "file": (
                "document.txt",
                b"This is not an image",
                "text/plain"
            )
        }
    )

    assert response.status_code == 415


def test_invalid_image_content(monkeypatch):
    """Test rejection of corrupted image content."""
    monkeypatch.setattr(main, "model", object())

    client = TestClient(main.app)

    response = client.post(
        "/predict",
        files={
            "file": (
                "broken.jpg",
                b"invalid image content",
                "image/jpeg"
            )
        }
    )

    assert response.status_code == 400


def test_model_unavailable():
    """Test response when the model is unavailable."""
    client = TestClient(main.app)

    response = client.post(
        "/predict",
        files={
            "file": (
                "car.jpg",
                create_test_image(),
                "image/jpeg"
            )
        }
    )

    assert response.status_code == 503
