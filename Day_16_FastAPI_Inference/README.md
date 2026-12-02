

\# Day 16 – Serve Inference with FastAPI



\## Overview

This project exposes a YOLO object detection model through a REST API built using FastAPI.



Users can upload an image and receive object detection results in JSON format.



\## Learning Outcomes

\- Build an API using FastAPI.

\- Handle image uploads and request validation.

\- Load a YOLO model during application startup.

\- Return structured detection results using Pydantic.

\- Handle invalid uploads and inference errors.

\- Explore automatic API documentation using Swagger UI.



\## Technologies Used

\- Python

\- FastAPI

\- Uvicorn

\- Ultralytics YOLO11n

\- Pydantic

\- Pillow



\## Project Structure



```text

Day\_16\_FastAPI\_Inference/

│

├── main.py

├── requirements.txt

├── README.md

└── sample\_images/

```



\## Model



The project uses the pretrained YOLO11n model from:



`../Day\_14\_YOLO\_Fine\_Tuning/yolo11n.pt`



The model is loaded once during application startup using FastAPI's lifespan management.



\## Installation



Activate the project's virtual environment:



```cmd

..\\.venv\\Scripts\\activate

```



Install dependencies:



```cmd

pip install -r requirements.txt

```



\## Run the API



```cmd

python -m uvicorn main:app --reload

```



API address:



`http://127.0.0.1:8000`



\## Available Endpoints



| Method | Endpoint | Description |

|---|---|---|

| GET | `/` | API welcome message |

| GET | `/health` | Check API and model status |

| POST | `/predict` | Upload image and detect objects |



\## Image Upload Validation



\- Supported formats: JPEG, PNG and WEBP.

\- Maximum image size: 10 MB.

\- Empty files are rejected.

\- Invalid image files are rejected.

\- Unsupported content types are rejected.



\## Example Request



Using Swagger UI:



1\. Open `http://127.0.0.1:8000/docs`.

2\. Expand POST `/predict`.

3\. Click Try it out.

4\. Upload an image.

5\. Click Execute.



\### Example Response



```json

{

&#x20; "filename": "sample.jpg",

&#x20; "total\_detections": 1,

&#x20; "detections": \[

&#x20;   {

&#x20;     "class\_name": "person",

&#x20;     "confidence": 0.94,

&#x20;     "bbox": \[120, 80, 340, 420]

&#x20;   }

&#x20; ]

}

```



The values above are illustrative.



\### Response Schema



\- `filename`: Uploaded image filename.

\- `total\_detections`: Total detected objects.

\- `detections`: List of detected objects.

\- `class\_name`: Predicted object class.

\- `confidence`: Model confidence score.

\- `bbox`: Bounding box coordinates `\[x1, y1, x2, y2]`.



\## Error Handling



| Status Code | Description |

|---|---|

| 400 | Empty or invalid image |

| 413 | Image exceeds 10 MB |

| 415 | Unsupported image format |

| 500 | Object detection failure |

| 503 | Model unavailable |



\## Testing



Successfully tested:

\- GET `/`

\- GET `/health`

\- POST `/predict`



The API successfully accepted an image and returned a valid JSON response.



\## Conclusion



Day 16 demonstrates how to deploy an object detection model behind a documented REST API using FastAPI. The application supports image uploads, model lifecycle management, request validation and structured JSON responses.



