
import json
from datetime import datetime
from pathlib import Path

from PIL import Image
from ultralytics import YOLO

from config.settings import MODEL_PATH, RESULTS_DIR
from src.logger import logger


def load_model():
    """Load the trained YOLO model."""

    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

    logger.info("Loading YOLO model")

    model = YOLO(str(MODEL_PATH))



import json
from datetime import datetime
from pathlib import Path

from ultralytics import YOLO

from config.settings import MODEL_PATH, RESULTS_DIR
from src.logger import logger


def load_model():
    """Load the YOLO model."""

    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

    logger.info("Loading YOLO model...")
    model = YOLO(str(MODEL_PATH))
    logger.info("YOLO model loaded successfully")

    return model


def run_inference(model, image, filename="sample.jpg"):
    """Run object detection and save annotated image and JSON results."""

    logger.info("Starting inference for %s", filename)

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    # Keep Ultralytics output in a writable directory (important for Vercel).
    predictions = model.predict(
        source=image,
        verbose=False,
        project=str(RESULTS_DIR / "yolo_runs"),
        name="predict",
        exist_ok=True
    )

    detections = []

    for result in predictions:
        for box in result.boxes:
            class_id = int(box.cls[0].item())

            detections.append({
                "class_name": result.names[class_id],
                "confidence": round(float(box.conf[0].item()), 4),
                "bbox": [
                    round(float(value), 2)
                    for value in box.xyxy[0].tolist()
                ]
            })

    # Generate unique filenames.
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    output_name = f"{Path(filename).stem}_{timestamp}"

    annotated_path = RESULTS_DIR / f"{output_name}_annotated.jpg"
    json_path = RESULTS_DIR / f"{output_name}.json"

    # Save the annotated image.
    if predictions:
        predictions[0].save(filename=str(annotated_path))

    # Prepare the API response.
    response = {
        "filename": filename,
        "total_detections": len(detections),
        "detections": detections,
        "annotated_image": str(annotated_path),
        "result_json": str(json_path)
    }

    # Save detection results as JSON.
    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(response, file, indent=4)

    logger.info("Inference completed: %d detections", len(detections))
    logger.info("Annotated image saved: %s", annotated_path)
    logger.info("JSON result saved: %s", json_path)

    return response

