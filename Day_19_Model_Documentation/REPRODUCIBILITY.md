\# Reproducibility Guide – Day 18 Capstone API



\## 1. Project Overview



This project integrates a YOLO11n object detection model with a FastAPI application.



It accepts image uploads, performs object detection and generates structured JSON results and annotated images.



\## 2. Prerequisites



\- Python environment compatible with the pinned dependencies.

\- Git.

\- Internet connection for dependency installation.

\- Windows, Linux or another compatible operating system.



\## 3. Repository Setup



Clone the repository:



```bash

git clone https://github.com/mayurirathod40310-art/20\_days\_training.git

```



Navigate to the Day 18 project:



```bash

cd 20\_days\_training/CSV\_Row\_Counter/Day\_18\_Capstone\_Integration

```



\## 4. Create a Virtual Environment



```bash

python -m venv venv

```



Activate on Windows:



```cmd

venv\\Scripts\\activate

```



Activate on Linux/macOS:



```bash

source venv/bin/activate

```



\## 5. Install Dependencies



Install the pinned project dependencies:



```bash

pip install -r requirements.txt

```



The dependency versions include:



| Package | Version |

|---|---|

| FastAPI | 0.135.1 |

| Uvicorn | 0.41.0 |

| Ultralytics OpenCV Headless | 8.3.251 |

| PyTorch | 2.15.0+cpu |

| Torchvision | 0.29.2+cpu |

| Python Multipart | 0.0.34 |

| Pillow | 13.0.0 |



The requirements file uses the PyTorch CPU package index.



\## 6. Model Configuration



The model weights are located at:



```text

models/yolo11n.pt

```



The model is loaded through the inference module using the Ultralytics YOLO interface.



Ensure the model file is available before starting the application.



\## 7. Run the Application



Start the API:



```bash

uvicorn main:app --reload

```



Open the interactive API documentation:



```text

http://127.0.0.1:8000/docs

```



Check application health:



```text

http://127.0.0.1:8000/health

```



\## 8. Test Object Detection



Submit a sample image using:



```bash

curl -X POST "http://127.0.0.1:8000/predict" -F "file=@sample\_images/car.jpg"

```



The API returns:



\- Uploaded filename.

\- Total detections.

\- Object class names.

\- Confidence scores.

\- Bounding box coordinates.

\- Annotated image path.

\- JSON result path.



\## 9. Output Storage



For local execution:



```text

results/

```



For Vercel deployment:



```text

/tmp/day18-results/

```



Vercel temporary storage is not persistent and should not be treated as permanent output storage.



\## 10. Reproducibility Practices



To improve consistency:



1\. Use the same model weights.

2\. Install the pinned dependencies.

3\. Maintain the same source-code version.

4\. Use consistent input images when comparing predictions.

5\. Record model configuration and evaluation metrics.

6\. Track modifications through Git commits.



\## 11. Verification



Check installed dependencies:



```bash

pip check

```



Check Git changes:



```bash

git status

```



Review project history:



```bash

git log --oneline

```



\## 12. Important Limitations



Predictions may vary depending on input images, software environments and model weights.



The exact training provenance of the YOLO11n weights used in Day 18 has not yet been independently verified.



The Day 14 YOLOv8n experiment is a separate training experiment and should not be used as evidence of YOLO11n training history.



\## 13. Maintenance



Update this guide whenever dependencies, model weights, API implementation or deployment configuration changes.

