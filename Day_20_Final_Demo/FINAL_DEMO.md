

\# Day 20 – Final Demo and Technical Review



\## 1. Project Overview



\*\*Project:\*\* YOLO Object Detection API

\*\*Training:\*\* PugArch – 20 Days ML Training

\*\*Capstone:\*\* Day 18 – Capstone Integration



This project integrates an object detection model with a FastAPI application. It accepts image uploads, detects objects using YOLO11n and returns structured detection results along with annotated images and JSON output.



\## 2. Technology Stack



\- Python

\- YOLO11n

\- Ultralytics

\- PyTorch

\- FastAPI

\- Pillow

\- OpenCV Headless

\- Uvicorn

\- Pytest

\- Vercel



\## 3. System Workflow



1\. User uploads an image through the API.

2\. The API validates the image format and file size.

3\. The YOLO11n model processes the image.

4\. Detected objects are identified with confidence scores and bounding boxes.

5\. The application generates an annotated image.

6\. Detection details are saved in JSON format.

7\. The API returns the structured response.



\## 4. API Endpoints



| Method | Endpoint | Purpose |

|---|---|---|

| GET | `/` | Application information |

| GET | `/health` | Health status |

| POST | `/predict` | Object detection |

| GET | `/docs` | Interactive API documentation |



\## 5. Demonstration Results



A real inference test was performed using `sample\_images/car.jpg`.



| Metric | Result |

|---|---|

| Model | YOLO11n |

| Input image | car.jpg |

| Objects detected | 1 |

| Predicted class | car |

| Confidence score | 0.9087 |

| Inference time | Approximately 7.84 seconds |

| Annotated image | Generated successfully |

| JSON output | Generated successfully |



\*\*Important:\*\* The confidence score is for this individual prediction. It is not an overall model accuracy measurement.



\## 6. API Testing Results



The Day 18 API test suite was executed using Pytest.



| Test case | Result |

|---|---|

| Health endpoint | PASSED |

| Valid image prediction | PASSED |

| Unsupported file rejection | PASSED |

| Invalid image content | PASSED |

| Model unavailable handling | PASSED |



\*\*Total: 5 passed, 0 failed.\*\*



\## 7. Error Handling



The application handles several error scenarios:



\- Unsupported image formats are rejected with HTTP 415.

\- Invalid or corrupted image content is rejected with HTTP 400.

\- Requests made when the model is unavailable receive HTTP 503.

\- Oversized uploads are rejected with HTTP 413.



These checks help prevent invalid requests from being processed as normal predictions.



\## 8. One Failure and Its Resolution



\*\*Issue:\*\* During automated API testing, the tests initially imported the root-level `main.py` instead of the Day 18 FastAPI application.



\*\*Cause:\*\* Both locations contained a module named `main.py`, creating a Python import conflict.



\*\*Resolution:\*\* The Day 18 project directory was explicitly added to the Python import path, and the previously imported `main` module was cleared before importing the correct application.



\*\*Outcome:\*\* All five API tests passed.



\## 9. Technical Trade-off



The project uses YOLO11n, a lightweight model variant, with CPU-based inference.



\*\*Advantage:\*\*

\- Lower computational requirements compared with larger model variants.

\- Suitable for educational demonstrations and lightweight experiments.



\*\*Trade-off:\*\*

\- CPU inference can take longer.

\- A lightweight model may not provide the same detection performance as larger models in every situation.



The project prioritizes a practical, lightweight demonstration rather than claiming production-level performance.



\## 10. Limitations



\- Aggregate precision, recall and mAP metrics for the exact Day 18 weights have not been independently established.

\- Predictions may vary with image quality, lighting and object visibility.

\- False positives and missed detections are possible.

\- CPU inference may be relatively slow.

\- Vercel temporary storage is not persistent.



\## 11. Next Experiment



Evaluate the model using a larger and more diverse labeled image dataset.



The next experiment will focus on:



1\. Collecting representative test images.

2\. Comparing predictions against ground-truth annotations.

3\. Measuring precision, recall, mAP50 and mAP50-95.

4\. Recording inference latency across multiple images.

5\. Studying false positives and missed detections.



This will provide stronger evidence about model performance.



\## 12. Future Improvements



\- Add a larger collection of test images.

\- Improve inference performance.

\- Add more comprehensive API tests.

\- Introduce persistent storage for generated outputs.

\- Expand model evaluation and error analysis.

\- Improve deployment monitoring.



\## 13. Conclusion



The 20 Days ML Training project helped integrate machine learning concepts into a working computer vision application.



The final capstone combines YOLO11n object detection, FastAPI integration, input validation, automated testing, logging, structured JSON responses and deployment.



The final verification confirmed successful model loading, real object detection, annotated image generation and five passing API tests.



\---



\*\*Training:\*\* PugArch – 20 Days ML Training

\*\*Day:\*\* 20 – Final Demo and Technical Review

\*\*Status:\*\* Final review documentation
