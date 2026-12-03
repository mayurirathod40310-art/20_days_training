
import io
import sys
from pathlib import Path

from fastapi.testclient import TestClient
from PIL import Image

from unittest.mock import MagicMock

# Import the Day 16 FastAPI application
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DAY16_PATH = PROJECT_ROOT / "Day_16_FastAPI_Inference"

sys.path.insert(0, str(DAY16_PATH))

import main


def create_test_image():
    """Create a small valid JPEG image for testing."""
    image = Image.new("RGB", (100, 100), color="white")
    image_bytes = io.BytesIO()
    image.save(image_bytes, format="JPEG")
    image_bytes.seek(0)
    return image_bytes


def create_mock_result():
    """Create a simulated YOLO detection result."""
    result = MagicMock()
    result.names = {0: "person"}

    box = MagicMock()
    box.cls = [MagicMock()]
    box.cls[0].item.return_value = 0

    box.conf = [MagicMock()]
    box.conf[0].item.return_value = 0.95

    box.xyxy = [MagicMock()]
    box.xyxy[0].tolist.return_value = [
        10.0, 20.0, 80.0, 90.0
    ]

    result.boxes = [box]
    return result


def get_test_client(mock_results):
    """Create an API test client with a mocked YOLO model."""
    main.model = MagicMock()
    main.model.predict.return_value = mock_results

    return TestClient(main.app)


def test_valid_image():
    """Test that a valid image receives a successful response."""
    client = get_test_client([create_mock_result()])

    response = client.post(
        "/predict",
        files={
            "file": (
                "test.jpg",
                create_test_image(),
                "image/jpeg"
            )
        }
    )

    assert response.status_code == 200

    data = response.json()
    assert data["filename"] == "test.jpg"
    assert data["total_detections"] == 1


def test_invalid_file():
    """Test that a non-image file is rejected."""
    client = get_test_client([])

    response = client.post(
        "/predict",
        files={
            "file": (
                "test.txt",
                b"This is not an image",
                "text/plain"
            )
        }
    )

    assert response.status_code == 415


def test_model_response_shape():
    """Test the structure of the model response."""
    client = get_test_client([create_mock_result()])

    response = client.post(
        "/predict",
        files={
            "file": (
                "sample.jpg",
                create_test_image(),
                "image/jpeg"
            )
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "filename" in data
    assert "total_detections" in data
    assert "detections" in data

    detection = data["detections"][0]

    assert "class_name" in detection
    assert "confidence" in detection
    assert "bbox" in detection

    assert detection["class_name"] == "person"
    assert detection["confidence"] == 0.95
    assert len(detection["bbox"]) == 4


def test_empty_detection_results():
    """Test that an image with no detections returns an empty list."""
    client = get_test_client([])

    response = client.post(
        "/predict",
        files={
            "file": (
                "empty.jpg",
                create_test_image(),
                "image/jpeg"
            )
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_detections"] == 0
    assert data["detections"] == []

