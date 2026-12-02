
from pathlib import Path
from ultralytics import YOLO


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

    DATASET = "coco8.yaml"

    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

    model = YOLO(str(MODEL_PATH))

    thresholds = [0.001, 0.25, 0.50]
    results = []

    print("\n========== CONFIDENCE THRESHOLD ANALYSIS ==========")

    for threshold in thresholds:

        print(f"\nEvaluating confidence threshold: {threshold}")

        metrics = model.val(
            data=DATASET,
            split="val",
            imgsz=320,
            batch=2,
            workers=0,
            conf=threshold,
            plots=False,
            project=str(Path(__file__).parent / "runs" / "thresholds"),
            name=f"conf_{threshold}",
            exist_ok=True
        )

        precision = metrics.box.mp
        recall = metrics.box.mr
        map50 = metrics.box.map50
        map5095 = metrics.box.map

        results.append({
            "threshold": threshold,
            "precision": precision,
            "recall": recall,
            "mAP50": map50,
            "mAP50_95": map5095
        })

    print("\n========== COMPARISON TABLE ==========")

    print(
        f"{'Threshold':<12}"
        f"{'Precision':<12}"
        f"{'Recall':<12}"
        f"{'mAP50':<12}"
        f"{'mAP50-95':<12}"
    )

    for result in results:
        print(
            f"{result['threshold']:<12.3f}"
            f"{result['precision']:<12.4f}"
            f"{result['recall']:<12.4f}"
            f"{result['mAP50']:<12.4f}"
            f"{result['mAP50_95']:<12.4f}"
        )

    print("\nThreshold analysis completed successfully.")


if __name__ == "__main__":
    main()

