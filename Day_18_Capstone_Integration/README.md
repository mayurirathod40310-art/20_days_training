
# Day 18 – Capstone Integration: YOLO Object Detection API

## Project Overview

This project integrates the computer vision workflow developed during the 20 Days Training into a single object detection application.

It uses the YOLO11n model to detect objects in uploaded images and provides detection results through a FastAPI REST API. The application is deployed on Vercel.

## Features

- YOLO11n-based object detection
- Image upload through a REST API
- Detection class, confidence score, and bounding box coordinates
- Annotated image generation
- JSON result generation
- Application logging
- Image format and file-size validation
- Health-check endpoint
- Automated API testing
- Vercel deployment

## Tech Stack

- Python
- Ultralytics YOLO
- FastAPI
- PyTorch (CPU)
- OpenCV Headless
- Pillow
- Uvicorn
- Pytest
- Vercel

## Project Structure

```text
Day_18_Capstone_Integration/
│
├── config/
│   └── settings.py
│
├── models/
│   └── yolo11n.pt
│
├── src/
│   ├── inference.py
│   └── logger.py
│
├── sample_images/
│   └── car.jpg
│
├── results/
│
├── tests/
│   └── test_api.py
│
├── main.py
├── requirements.txt
├── vercel.json
└── README.md
```

## Installation and Local Setup

### 1. Clone the Repository

```bash
git clone https://github.com/mayurirathod40310-art/20_days_training.git
```

### 2. Navigate to the Project Directory

```bash
cd 20_days_training/CSV_Row_Counter/Day_18_Capstone_Integration
```

### 3. Create and Activate a Virtual Environment

```bash
python -m venv venv
```

Windows:

```cmd
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Start the API

```bash
uvicorn main:app --reload
```

The local API will be available at:

`http://127.0.0.1:8000`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application information |
| GET | `/health` | API and model health status |
| POST | `/predict` | Perform object detection |
| GET | `/docs` | Interactive API documentation |

## Supported Image Formats

- JPEG
- PNG
- WEBP

Maximum upload size: **4 MB**.

## Testing Object Detection

Submit an image using:

```bash
curl -X POST "http://127.0.0.1:8000/predict" -F "file=@sample_images/car.jpg"
```

### Example Detection Result

The following is an actual sample prediction from the project:

```json
{
  "filename": "car.jpg",
  "total_detections": 1,
  "detections": [
    {
      "class_name": "car",
      "confidence": 0.9087,
      "bbox": [172.32, 199.22, 600.09, 401.31]
    }
  ],
  "annotated_image": "results/car_annotated.jpg",
  "result_json": "results/car.json"
}
```

The API response includes:

- Uploaded filename
- Total number of detections
- Detected object classes
- Confidence scores
- Bounding box coordinates
- Annotated image path
- JSON result path

## Running API Tests

From the repository root, execute:

```bash
python -m pytest Day_18_Capstone_Integration/tests -v
```

The automated test suite covers:

1. Health endpoint
2. Valid image prediction
3. Unsupported file rejection
4. Invalid image content
5. Model unavailable handling

**Latest test result: 5 passed.**

## Deployment

The application is deployed using Vercel.

**Live Application:**

https://day-18-capstone-integration.vercel.app

**Health Check:**

https://day-18-capstone-integration.vercel.app/health

**Interactive API Documentation:**

https://day-18-capstone-integration.vercel.app/docs

## Deployment Considerations

- The application uses CPU-based inference.
- Vercel serverless functions have execution and resource limitations.
- Generated result files are stored temporarily under `/tmp` in the deployed environment.
- Temporary files are not persistent and may disappear when the serverless environment is recycled.
- Local execution stores results in the project's `results/` directory.

## Learning Outcomes

- Integrated computer vision inference with a REST API.
- Implemented image validation and structured JSON responses.
- Added application logging and result generation.
- Developed automated API tests.
- Verified real object detection using YOLO11n.
- Deployed a machine learning application using Vercel.

## Project Status

**Completed – Day 18 of the 20 Days Training**

The application successfully loaded the YOLO11n model and detected a car in the sample image with a confidence score of 0.9087. The annotated image and JSON output were generated successfully.

The automated API test suite passed all five tests.

---

**Project:** 20 Days PugArch ML Training
**Module:** Day 18 – Capstone Integration
