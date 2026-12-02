# Day 15: Detection Evaluation and Thresholding

## 1. Objective

Evaluate the fine-tuned YOLO object detection model using validation metrics, compare confidence thresholds, inspect class-wise performance, and identify real detection errors.

## 2. Experimental Setup

- Model: Fine-tuned YOLOv8n
- Weights: Day 14 `best.pt`
- Dataset: COCO8 validation split
- Validation images: 4
- Ground-truth objects: 17
- Image size: 320 × 320
- Validation confidence: 0.001
- Batch size: 2

## 3. Overall Evaluation Results

| Metric | Result |
|---|---:|
| Precision | 0.6007 |
| Recall | 0.6333 |
| mAP@50 | 0.6268 |
| mAP@50–95 | 0.4482 |

The model achieved an overall mAP@50 of 0.6268 and mAP@50–95 of 0.4482 on the selected validation subset.

## 4. Class-wise Performance

| Class | Precision | Recall | mAP@50 | mAP@50–95 |
|---|---:|---:|---:|---:|
| Person | 0.139 | 0.300 | 0.209 | 0.127 |
| Dog | 0.746 | 1.000 | 0.995 | 0.497 |
| Horse | 0.516 | 1.000 | 0.995 | 0.747 |
| Elephant | 0.673 | 0.500 | 0.566 | 0.322 |
| Umbrella | 0.529 | 1.000 | 0.995 | 0.995 |
| Potted plant | 1.000 | 0.000 | 0.000 | 0.000 |

Person detection and potted plant detection were the weakest areas in this evaluation. The model detected the dog, horse, and umbrella examples more successfully, although the sample size is very small.

## 5. Confidence Threshold Analysis

| Confidence threshold | Precision | Recall | mAP@50 | mAP@50–95 |
|---:|---:|---:|---:|---:|
| 0.001 | 0.6007 | 0.6333 | 0.6268 | 0.4482 |
| 0.25 | 0.3810 | 0.3667 | 0.3779 | 0.3262 |
| 0.50 | 0.3333 | 0.1833 | 0.2575 | 0.2483 |

Increasing the confidence threshold reduced recall in this experiment. At 0.50, many objects were no longer detected. The 0.001 threshold produced the highest measured recall and mAP in this comparison.

These results are specific to this validation subset and configuration.

## 6. Detection Error Analysis

Ground-truth annotations were compared with predictions using an IoU matching threshold of 0.50.

### Error summary

| Category | Count |
|---|---:|
| Correctly matched detections | 4 |
| Unmatched predictions (false positives) | 4 |
| Unmatched ground-truth objects (false negatives) | 11 |
| Wrong-class matches | 2 |

Wrong-class matches are reported separately by the custom comparison script. Under conventional class-aware detection evaluation, each wrong-class match can contribute to both a false positive and a false negative.

### Documented error examples

| No. | Image | Ground truth | Prediction / observation | Error type |
|---:|---|---|---|---|
| 1 | 000000000036 | No handbag annotation | Handbag predicted, confidence 0.356 | False positive |
| 2 | 000000000042 | Dog | Cat predicted, IoU 0.7633 | Class mismatch |
| 3 | 000000000049 | Horse | Person predicted, IoU 0.5197 | Class mismatch |
| 4 | 000000000049 | Person | No qualifying match; best same-class IoU 0.3194 | Localization / missed match |
| 5 | 000000000049 | Person | No same-class overlapping prediction | False negative |
| 6 | 000000000049 | Potted plant | No detection | False negative |
| 7 | 000000000049 | Person | No qualifying match; best same-class IoU 0.4438 | Localization / missed match |
| 8 | 000000000049 | Person | No same-class overlapping prediction | False negative |
| 9 | 000000000049 | Person | No same-class overlapping prediction | False negative |
| 10 | 000000000061 | Person | No detection | False negative |
| 11 | 000000000061 | Person | No detection | False negative |
| 12 | 000000000061 | Elephant | No detection | False negative |
| 13 | 000000000061 | Elephant | No detection | False negative |
| 14 | 000000000061 | Person | No detection | False negative |
| 15 | 000000000049 | No matching annotation | Person predicted, confidence 0.309 | False positive |
| 16 | 000000000049 | No matching annotation | Horse predicted, confidence 0.297 | False positive |
| 17 | 000000000049 | No matching annotation | Person predicted, confidence 0.295 | False positive |

## 7. Key Observations

1. Person detection showed weak performance, with recall of 0.300 and mAP@50–95 of 0.127.
2. The model confused a dog with a cat in image `000000000042`.
3. A horse was incorrectly classified as a person in image `000000000049`.
4. The model failed to detect the potted plant in image `000000000049`.
5. Image `000000000061` had five annotated objects but no predictions at confidence 0.25.
6. Two person predictions had same-class IoU values below 0.50, indicating insufficient bounding-box overlap.
7. Extra handbag, person, and horse predictions were identified as false positives.
8. Raising the confidence threshold to 0.50 reduced recall to 0.1833.
9. Several objects were missed even though they were present in the ground-truth annotations.
10. The results indicate that additional representative training and validation data would be useful for further improvement.

## 8. Limitations

This evaluation used only four COCO8 validation images containing 17 annotated objects. Therefore, the metrics and error patterns are illustrative and may vary substantially on a larger dataset.

The custom error comparison uses IoU ≥ 0.50 for matching. Wrong-class matches are listed separately, and the error categories should not be interpreted as identical to the standard COCO evaluation accounting.

## 9. Conclusion

Day 15 successfully evaluated the fine-tuned YOLOv8n model using overall metrics, class-wise performance, confidence-threshold comparisons, and ground-truth-based error analysis.

The evaluation identified false positives, missed detections, class mismatches, and localization issues. The experiment demonstrates how precision, recall, mAP, confidence thresholds, and IoU can be used to understand object detection performance.

**Status:** Day 15 evaluation and error analysis completed.

