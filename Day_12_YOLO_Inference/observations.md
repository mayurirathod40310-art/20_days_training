
# Day 12 – YOLO Inference Observations

## 1. Objective
To perform object detection using a pretrained YOLOv8 Nano model and analyze the prediction results.

## 2. Model Details
- Model: YOLOv8 Nano
- Weights: yolov8n.pt
- Framework: Ultralytics
- Device: CPU
- Confidence Threshold: 0.25

## 3. Detection Results

| Image | Detected Objects | Highest Confidence |
|---|---|---|
| car.jpg | 1 car | 0.91 |
| chair.jpg | 3 chairs, 1 potted plant, 1 vase | 0.94 |
| people.jpg | 14 persons | 0.86 |

## 4. Key Observations

1. The pretrained YOLO model successfully processed all three sample images.
2. The model detected different object categories in a single image.
3. Each detection contains a class ID and confidence score.
4. The car was detected with a confidence score of 0.91.
5. The chair image contained multiple detected object categories.
6. The people image produced 14 person detections.
7. Bounding boxes and labels were saved in annotated output images.
8. Batch inference helped process multiple images in one execution.

## 5. Conclusion

YOLOv8 Nano successfully performed batch object detection on three sample images using CPU. This practical helped understand pretrained model weights, confidence thresholds, bounding boxes, class IDs, and prediction outputs.

