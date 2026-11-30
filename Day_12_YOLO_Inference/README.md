
# Day 12 – YOLO Inference and Outputs

## Overview
This project demonstrates object detection using a pretrained YOLOv8 Nano model through the Ultralytics framework.

The model performs batch inference on sample images and generates annotated outputs containing bounding boxes, object labels, and confidence scores.

## Learning Objectives
- Understand pretrained model weights.
- Perform object detection using YOLO.
- Interpret confidence scores and class IDs.
- Understand bounding boxes.
- Apply confidence thresholds.
- Perform batch inference.
- Save and review annotated images.

## Technologies Used
- Python 3.13
- Ultralytics YOLO 8.3.251
- PyTorch 2.9.1
- OpenCV (used internally by Ultralytics)
- Pretrained YOLOv8 Nano model

## Project Structure

Day_12_YOLO_Inference/
- sample_images/
- outputs/
- yolo_inference.py
- observations.md
- README.md
- yolov8n.pt

## Model Information
- Model: YOLOv8 Nano
- Weights: yolov8n.pt
- Device: CPU
- Confidence threshold: 0.25

## How to Run

1. Install Ultralytics:

   pip install ultralytics

2. Navigate to the project folder.

3. Run the inference script:

   python yolo_inference.py

4. View the annotated images inside the outputs folder.

## Sample Results

| Input Image | Detection Results |
|---|---|
| car.jpg | 1 car |
| chair.jpg | 3 chairs, 1 potted plant, 1 vase |
| people.jpg | 14 persons |

## Output
The model generates annotated images with:
- Bounding boxes
- Object class labels
- Confidence scores

## Conclusion
The practical successfully demonstrates batch object detection using pretrained YOLOv8 weights. It provides hands-on experience with model inference, detection confidence, class IDs, and annotated prediction outputs.

