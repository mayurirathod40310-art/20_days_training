
import io
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Annotated

from fastapi import FastAPI, File, HTTPException, UploadFile
from pydantic import BaseModel
from PIL import Image, UnidentifiedImageError

from config.settings import MAX_FILE_SIZE, ALLOWED_FORMATS
from src.inference import load_model, run_inference
from src.logger import logger


model = None


class Detection(BaseModel):
    class_name: str
    confidence: float
    bbox: list[float]


class DetectionResponse(BaseModel):
    filename: str
    total_detections: int
    detections: list[Detection]
    annotated_image: str
    result_json: str


@asynccontextmanager
async def lifespan(app: FastAPI):
    global model

    logger.info("Starting Day 18 Capstone API")

    model = load_model()

    yield

    model = None
    logger.info("Capstone API shutting down")


app = FastAPI(
    title="Day 18 - YOLO Capstone API",
    description="Integrated image detection and result-saving workflow",
    version="2.0.0",
    lifespan=lifespan
)


@app.get("/")
async def home():
    return {
        "message": "Day 18 Capstone API is running",
        "docs": "/docs"
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "model_loaded": model is not None
    }


@app.post("/predict", response_model=DetectionResponse)
async def predict(
    file: Annotated[
        UploadFile,
        File(description="Upload a JPEG, PNG or WEBP image")
    ]
):
    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model is not available"
        )

    if file.content_type not in {
        "image/jpeg", "image/png", "image/webp"
    }:
        raise HTTPException(
            status_code=415,
            detail="Only JPEG, PNG and WEBP images are supported"
        )

    try:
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

        image = Image.open(io.BytesIO(contents))
        image.load()

        if image.format not in ALLOWED_FORMATS:
            raise HTTPException(
                status_code=415,
                detail="Unsupported image format"
            )

        image = image.convert("RGB")

        filename = Path(file.filename or "uploaded_image").name

        logger.info("API received image: %s", filename)

        result = run_inference(model, image, filename)

        return DetectionResponse(**result)

    except HTTPException:
        raise

    except (UnidentifiedImageError, OSError):
        logger.exception("Invalid or unreadable image")
        raise HTTPException(
            status_code=400,
            detail="Invalid image file"
        )

    except Exception:
        logger.exception("API prediction failed")
        raise HTTPException(
            status_code=500,
            detail="Object detection failed"
        )

    finally:
        await file.close()

