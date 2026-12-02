
from pathlib import Path
import csv
from ultralytics import YOLO


def read_labels(file_path, is_prediction=False):
    objects = []

    if not file_path.exists():
        return objects

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            values = line.strip().split()

            if len(values) < 5:
                continue

            obj = {
                "class_id": int(values[0]),
                "x": float(values[1]),
                "y": float(values[2]),
                "w": float(values[3]),
                "h": float(values[4]),
                "confidence": (
                    float(values[5])
                    if is_prediction and len(values) > 5
                    else None
                )
            }

            objects.append(obj)

    return objects


def calculate_iou(box1, box2):

    def corners(box):
        x1 = box["x"] - box["w"] / 2
        y1 = box["y"] - box["h"] / 2
        x2 = box["x"] + box["w"] / 2
        y2 = box["y"] + box["h"] / 2
        return x1, y1, x2, y2

    a = corners(box1)
    b = corners(box2)

    inter_x1 = max(a[0], b[0])
    inter_y1 = max(a[1], b[1])
    inter_x2 = min(a[2], b[2])
    inter_y2 = min(a[3], b[3])

    inter_w = max(0, inter_x2 - inter_x1)
    inter_h = max(0, inter_y2 - inter_y1)

    intersection = inter_w * inter_h

    area_a = box1["w"] * box1["h"]
    area_b = box2["w"] * box2["h"]

    union = area_a + area_b - intersection

    if union <= 0:
        return 0.0

    return intersection / union


def main():

    ROOT = Path(__file__).resolve().parent.parent
    DAY15 = Path(__file__).parent

    GT_DIR = ROOT / "datasets" / "coco8" / "labels" / "val"
    PRED_DIR = (
        DAY15 / "error_analysis" / "predictions" / "labels"
    )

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

    model = YOLO(str(MODEL_PATH))
    class_names = model.names

    output_path = DAY15 / "error_analysis" / "error_report.csv"
    output_path.parent.mkdir(exist_ok=True)

    all_rows = []

    total_tp = 0
    total_fp = 0
    total_fn = 0
    total_class_errors = 0

    print("\n========== GROUND TRUTH COMPARISON ==========")

    for gt_file in sorted(GT_DIR.glob("*.txt")):

        image_name = gt_file.stem

        pred_file = PRED_DIR / gt_file.name

        ground_truth = read_labels(gt_file)
        predictions = read_labels(pred_file, is_prediction=True)

        # Generate all possible ground-truth/prediction matches
        candidates = []

        for gt_index, gt in enumerate(ground_truth):
            for pred_index, pred in enumerate(predictions):

                overlap = calculate_iou(gt, pred)

                if overlap >= 0.50:
                    candidates.append(
                        (overlap, gt_index, pred_index)
                    )

        # Match highest-IoU pairs first
        candidates.sort(reverse=True)

        matched_gt = set()
        matched_pred = set()

        for overlap, gt_index, pred_index in candidates:

            if gt_index in matched_gt or pred_index in matched_pred:
                continue

            gt = ground_truth[gt_index]
            pred = predictions[pred_index]

            matched_gt.add(gt_index)
            matched_pred.add(pred_index)

            gt_name = class_names[gt["class_id"]]
            pred_name = class_names[pred["class_id"]]

            if gt["class_id"] == pred["class_id"]:

                status = "TRUE_POSITIVE"
                total_tp += 1

            else:

                status = "CLASS_MISMATCH"
                total_class_errors += 1

            all_rows.append({
                "image": image_name,
                "ground_truth_class": gt_name,
                "predicted_class": pred_name,
                "confidence": pred["confidence"],
                "IoU": round(overlap, 4),
                "status": status
            })

        # Unmatched ground-truth objects
        for gt_index, gt in enumerate(ground_truth):

            if gt_index not in matched_gt:

                gt_name = class_names[gt["class_id"]]

                same_class_ious = [
                    calculate_iou(gt, pred)
                    for pred in predictions
                    if pred["class_id"] == gt["class_id"]
                ]

                best_iou = (
                    max(same_class_ious)
                    if same_class_ious
                    else 0.0
                )

                all_rows.append({
                    "image": image_name,
                    "ground_truth_class": gt_name,
                    "predicted_class": "",
                    "confidence": "",
                    "IoU": round(best_iou, 4),
                    "status": "FALSE_NEGATIVE"
                })

                total_fn += 1

        # Unmatched predictions
        for pred_index, pred in enumerate(predictions):

            if pred_index not in matched_pred:

                pred_name = class_names[pred["class_id"]]

                all_rows.append({
                    "image": image_name,
                    "ground_truth_class": "",
                    "predicted_class": pred_name,
                    "confidence": pred["confidence"],
                    "IoU": "",
                    "status": "FALSE_POSITIVE"
                })

                total_fp += 1

        print(
            f"{image_name}: "
            f"{len(ground_truth)} ground-truth objects, "
            f"{len(predictions)} predictions"
        )

    # Save detailed report
    fieldnames = [
        "image",
        "ground_truth_class",
        "predicted_class",
        "confidence",
        "IoU",
        "status"
    ]

    with open(output_path, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_rows)

    print("\n========== ERROR ANALYSIS SUMMARY ==========")
    print(f"True positives:    {total_tp}")
    print(f"False positives:   {total_fp}")
    print(f"False negatives:   {total_fn}")
    print(f"Class mismatches:  {total_class_errors}")

    print(f"\nDetailed report saved to:\n{output_path}")
    print("\nAnnotation comparison completed.")


if __name__ == "__main__":
    main()

