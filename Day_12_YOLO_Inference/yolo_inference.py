
from ultralytics import YOLO
from pathlib import Path

# Define project paths
BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "sample_images"
OUTPUT_DIR = BASE_DIR / "outputs"

# Load pretrained YOLO model
model = YOLO("yolov8n.pt")

# Set confidence threshold
CONFIDENCE_THRESHOLD = 0.25

# Run batch inference on sample images
results = model.predict(
    source=str(INPUT_DIR),
    conf=CONFIDENCE_THRESHOLD,
    save=True,
    project=str(BASE_DIR),
    name="outputs",
    exist_ok=True,
    device="cpu"
)

# Display detection details
for image_result in results:
    image_name = Path(image_result.path).name

    print(f"\nImage: {image_name}")

    if image_result.boxes is not None:
        for box in image_result.boxes:
            class_id = int(box.cls[0])
            confidence = float(box.conf[0])
            class_name = model.names[class_id]

            print(
                f"Object: {class_name}, "
                f"Class ID: {class_id}, "
                f"Confidence: {confidence:.2f}"
            )

    print("Detection review completed.")

print("\nBatch inference completed successfully!")
print(f"Annotated images saved in: {OUTPUT_DIR}")

