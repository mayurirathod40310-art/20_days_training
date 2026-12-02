
from pathlib import Path
from ultralytics import YOLO


def main():

    # Project paths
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

    # Check model file
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

    # Load fine-tuned model
    print("Loading fine-tuned YOLO model...")
    model = YOLO(str(MODEL_PATH))

    # Run validation
    print("\nRunning validation...")

    metrics = model.val(
        data=DATASET,
        split="val",
        imgsz=320,
        batch=2,
        workers=0,
        conf=0.001,
        plots=True,
        project=str(Path(__file__).parent / "runs"),
        name="validation",
        exist_ok=True
    )

    # Overall evaluation results
    print("\n========== DAY 15 EVALUATION ==========")

    print(f"Precision:  {metrics.box.mp:.4f}")
    print(f"Recall:     {metrics.box.mr:.4f}")
    print(f"mAP50:      {metrics.box.map50:.4f}")
    print(f"mAP50-95:   {metrics.box.map:.4f}")

    # Per-class evaluation
    print("\n========== PER-CLASS RESULTS ==========")

    for i, class_id in enumerate(metrics.box.ap_class_index):

        class_name = model.names[int(class_id)]

        precision = metrics.box.p[i]
        recall = metrics.box.r[i]
        map50 = metrics.box.ap50[i]
        map5095 = metrics.box.ap[i]

        print(
            f"{class_name:15} "
            f"Precision={precision:.3f} "
            f"Recall={recall:.3f} "
            f"mAP50={map50:.3f} "
            f"mAP50-95={map5095:.3f}"
        )

    # Output location
    output_dir = Path(__file__).parent / "runs" / "validation"

    print("\n========== SAVED OUTPUTS ==========")
    print(f"Evaluation plots and results: {output_dir}")

    print("\nDay 15 evaluation completed successfully.")


if __name__ == "__main__":
    main()




