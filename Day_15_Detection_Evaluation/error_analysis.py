
from pathlib import Path
from ultralytics import YOLO
import csv

def main():

    ROOT = Path(__file__).resolve().parent.parent

    MODEL_PATH = (
        ROOT
        / "Day_14_YOLO_Fine_Tuning"
        / "runs"
        / "detect"
        / "runs"
        / "day14"
        / "yolo_finetuning"
        / "weights"
        / "best.pt"
    )

    OUTPUT_DIR = Path(__file__).parent / "error_analysis"
    OUTPUT_DIR.mkdir(exist_ok=True)

    model = YOLO(str(MODEL_PATH))

    print("Running predictions on COCO8 validation images...")

    results = model.predict(
        source=str(ROOT / "datasets" / "coco8" / "images" / "val"),
        imgsz=320,
        conf=0.25,
        iou=0.7,
        save=True,
        save_txt=True,
        save_conf=True,
        project=str(OUTPUT_DIR),
        name="predictions",
        exist_ok=True
    )

    report_path = OUTPUT_DIR / "detection_observations.csv"

    rows = []

    for result in results:

        image_name = Path(result.path).name

        if result.boxes is None or len(result.boxes) == 0:
            rows.append({
                "image": image_name,
                "class": "No detection",
                "confidence": "",
                "observation": "Model produced no detections"
            })
            continue

        for box in result.boxes:

            class_id = int(box.cls[0])
            class_name = model.names[class_id]
            confidence = float(box.conf[0])

            rows.append({
                "image": image_name,
                "class": class_name,
                "confidence": round(confidence, 4),
                "observation": "Predicted detection; compare with ground truth to verify"
            })

    with open(report_path, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "image",
                "class",
                "confidence",
                "observation"
            ]
        )

        writer.writeheader()
        writer.writerows(rows)

    print("\nPrediction analysis completed.")
    print(f"Prediction images and labels: {OUTPUT_DIR}")
    print(f"Detection observations CSV: {report_path}")
    print(f"Total predicted detections: {len(rows)}")

if __name__ == "__main__":
    main()

