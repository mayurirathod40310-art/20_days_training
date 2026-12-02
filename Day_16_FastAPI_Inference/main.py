
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Annotated

from fastapi import FastAPI, File, HTTPException, UploadFile
from pydantic import BaseModel
from PIL import Image, UnidentifiedImageError
from ultralytics import YOLO
import io


# Model location
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = (
    BASE_DIR.parent
    / "Day_14_YOLO_Fine_Tuning"
    / "yolo11n.pt"
)

# Maximum upload size: 10 MB
MAX_FILE_SIZE = 10 * 1024 * 1024

# Allowed image formats
ALLOWED_FORMATS = {"JPEG", "PNG", "WEBP"}

# Model instance
model = None


# Response schemas
class Detection(BaseModel):
    class_name: str
    confidence: float
    bbox: list[float]


class DetectionResponse(BaseModel):
    filename: str
    total_detections: int
    detections: list[Detection]


# Load model during application startup
@asynccontextmanager
async def lifespan(app: FastAPI):
    global model

    if not MODEL_PATH.exists():
        raise RuntimeError(f"Model not found: {MODEL_PATH}")

    model = YOLO(str(MODEL_PATH))
    yield
    model = None


# Create FastAPI application
app = FastAPI(
    title="YOLO Object Detection API",
    description="Upload an image and receive object detections in JSON.",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
async def home():
    return {
        "message": "YOLO Object Detection API is running",
        "docs": "/docs"
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "model_loaded": model is not None
    }


@app.post(
    "/predict",
    response_model=DetectionResponse
)
async def predict(
    file: Annotated[UploadFile, File(description="Upload a JPEG, PNG or WEBP image")]
):
    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model is not available"
        )

    if file.content_type not in {
        "image/jpeg",
        "image/png",
        "image/webp"
    }:
        raise HTTPException(
            status_code=415,
            detail="Only JPEG, PNG and WEBP images are supported"
        )

    contents = await file.read()

    if not contents:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty"
        )

    if len(contents) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="Image size must not exceed 10 MB"
        )

    try:
        image = Image.open(io.BytesIO(contents))
        image.load()

        if image.format not in ALLOWED_FORMATS:
            raise HTTPException(
                status_code=415,
                detail="Unsupported image format"
            )

        image = image.convert("RGB")

    except UnidentifiedImageError:
        raise HTTPException(
            status_code=400,
            detail="Invalid image file"
        )

    except OSError:
        raise HTTPException(
            status_code=400,
            detail="Unable to read image"
        )

    try:
        results = model.predict(image, verbose=False)
        detections = []

        for result in results:
            for box in result.boxes:
                class_id = int(box.cls[0].item())

                detections.append(
                    Detection(
                        class_name=result.names[class_id],
                        confidence=round(float(box.conf[0].item()), 4),
                        bbox=[
                            round(float(value), 2)
                            for value in box.xyxy[0].tolist()
                        ]
                    )
                )

        return DetectionResponse(
            filename=file.filename or "uploaded_image",
            total_detections=len(detections),
            detections=detections
        )

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail="Object detection failed"
        ) from exc

    finally:
        await file.close()
