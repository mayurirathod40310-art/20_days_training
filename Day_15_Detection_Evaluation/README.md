# Day 15: Detection Evaluation and Thresholding

## Overview

This task evaluates the fine-tuned YOLOv8n model from Day 14 using the COCO8 validation dataset.

The work includes:
- Overall detection performance evaluation.
- Class-wise precision, recall, and mAP analysis.
- Confidence-threshold comparison.
- Prediction visualization.
- Ground-truth and prediction comparison using IoU.
- False-positive, false-negative, and class-mismatch analysis.

## Project Structure

```text
Day_15_Detection_Evaluation/
│
├── evaluate.py
├── threshold_analysis.py
├── error_analysis.py
├── compare_annotations.py
├── evaluation_report.md
├── README.md
│
├── runs/
│   ├── validation/
│   └── thresholds/
│
└── error_analysis/
    ├── detection_observations.csv
    ├── error_report.csv
    └── predictions/
        ├── labels/
        └── prediction images
```

## Model and Dataset

- Model: Fine-tuned YOLOv8n
- Model weights: Day 14 `best.pt`
- Dataset: COCO8
- Validation images: 4
- Ground-truth objects: 17
- Image size: 320

## Evaluation Results

| Metric | Value |
|---|---:|
| Precision | 0.6007 |
| Recall | 0.6333 |
| mAP@50 | 0.6268 |
| mAP@50–95 | 0.4482 |

## Confidence Threshold Results

| Threshold | Precision | Recall | mAP@50 | mAP@50–95 |
|---:|---:|---:|---:|---:|
| 0.001 | 0.6007 | 0.6333 | 0.6268 | 0.4482 |
| 0.25 | 0.3810 | 0.3667 | 0.3779 | 0.3262 |
| 0.50 | 0.3333 | 0.1833 | 0.2575 | 0.2483 |

## Error Analysis Summary

The custom IoU-based comparison identified:

- 4 correctly matched detections.
- 4 unmatched predictions.
- 11 unmatched ground-truth objects.
- 2 wrong-class matches.

The detailed examples are available in `error_analysis/error_report.csv`.

## How to Run

Run the following commands from this folder:

```bash
python evaluate.py
python threshold_analysis.py
python error_analysis.py
python compare_annotations.py
```

## Important Observations

- Person detection showed weak performance in this validation run.
- The model confused a dog with a cat in one image.
- Some objects were missed completely.
- A few predicted bounding boxes had insufficient IoU overlap.
- Increasing the confidence threshold reduced recall in this experiment.

## Limitations

The evaluation uses only four validation images and 17 annotated objects. The results are therefore illustrative and should not be treated as representative production performance.

## Conclusion

Day 15 demonstrates how detection metrics, confidence thresholds, prediction visualizations, and IoU-based comparisons can be used to evaluate an object detection model and identify its weaknesses.

**Status: Completed**

