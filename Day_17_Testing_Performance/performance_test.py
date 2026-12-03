
import io
import sys
import time
import statistics
from pathlib import Path
from unittest.mock import MagicMock

from fastapi.testclient import TestClient
from PIL import Image


# Locate Day 16 FastAPI application
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DAY16_PATH = PROJECT_ROOT / "Day_16_FastAPI_Inference"

sys.path.insert(0, str(DAY16_PATH))

import main


# Create a sample JPEG image
image = Image.new("RGB", (640, 480), color="white")

image_bytes = io.BytesIO()
image.save(image_bytes, format="JPEG")
image_data = image_bytes.getvalue()


# Mock YOLO model
main.model = MagicMock()
main.model.predict.return_value = []


# Create test client WITHOUT starting model-loading lifespan
client = TestClient(main.app)


# Measure API latency
latencies = []
total_requests = 10

try:
    for i in range(total_requests):

        start = time.perf_counter()

        response = client.post(
            "/predict",
            files={
                "file": (
                    "performance.jpg",
                    image_data,
                    "image/jpeg"
                )
            }
        )

        end = time.perf_counter()

        if response.status_code != 200:
            raise RuntimeError(
                f"Request failed: {response.status_code}"
            )

        latencies.append((end - start) * 1000)

finally:
    client.close()


# Display performance report
print("\nPerformance Report")
print("-------------------------")
print("Total Requests:", total_requests)

print("Average Latency: {:.2f} ms".format(
    statistics.mean(latencies)
))

print("Minimum Latency: {:.2f} ms".format(
    min(latencies)
))

print("Maximum Latency: {:.2f} ms".format(
    max(latencies)
))

