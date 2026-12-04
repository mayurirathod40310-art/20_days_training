\# Day 18 – Capstone Integration: YOLO Object Detection API



\## Project Overview



This project integrates the computer vision workflow developed during the 20 Days Training into a single object detection application.



It uses the YOLO11n model to detect objects in uploaded images and provides detection results through a FastAPI REST API. The application is deployed on Vercel.



\## Features



\- YOLO11n-based object detection

\- Image upload through a REST API

\- Detection class, confidence score, and bounding box coordinates

\- Annotated image generation

\- JSON result generation

\- Application logging

\- Image format and file-size validation

\- Health-check endpoint

\- Vercel deployment



\## Tech Stack



\- Python

\- Ultralytics YOLO

\- FastAPI

\- PyTorch (CPU)

\- OpenCV Headless

\- Pillow

\- Uvicorn

\- Vercel



\## Project Structure



```text

Day\_18\_Capstone\_Integration/

│

├── config/

│   └── settings.py

│

├── models/

│   └── yolo11n.pt

│

├── src/

│   ├── inference.py

│   └── logger.py

│

├── sample\_images/

│   └── car.jpg

│

├── results/

├── tests/

│

├── main.py

├── requirements.txt

├── vercel.json

└── README.md

```



\## Installation and Local Setup



1\. Clone the repository:



```bash

git clone https://github.com/mayurirathod40310-art/20\_days\_training.git

```



2\. Navigate to the project directory:



```bash

cd 20\_days\_training/CSV\_Row\_Counter/Day\_18\_Capstone\_Integration

```



3\. Create and activate a virtual environment:



```bash

python -m venv venv

```



Windows:



```cmd

venv\\Scripts\\activate

```



4\. Install dependencies:



```bash

pip install -r requirements.txt

```



5\. Start the API:



```bash

uvicorn main:app --reload

```



\## API Endpoints



| Method | Endpoint | Description |

|---|---|---|

| GET | `/` | Application information |

| GET | `/health` | API and model health status |

| POST | `/predict` | Perform object detection on an uploaded image |

| GET | `/docs` | Interactive API documentation |



\### Supported Image Formats



\- JPEG

\- PNG

\- WEBP



Maximum upload size: 4 MB.



\## Testing Object Detection



Use the following command to submit an image:



```bash

curl -X POST "http://127.0.0.1:8000/predict" -F "file=@sample\_images/car.jpg"

```



Example detection response:



```json

{

&#x20; "filename": "car.jpg",

&#x20; "total\_detections": 1,

&#x20; "detections": \[

&#x20;   {

&#x20;     "class\_name": "car",

&#x20;     "confidence": 0.9087,

&#x20;     "bbox": \[172.32, 199.03, 600.09, 400.94]

&#x20;   }

&#x20; ]

}

```



The response also includes the paths to the generated annotated image and JSON result.



\## Deployment



The application is deployed using Vercel.



\*\*Live Application:\*\*  

https://day-18-capstone-integration.vercel.app



\*\*Health Check:\*\*  

https://day-18-capstone-integration.vercel.app/health



\*\*API Documentation:\*\*  

https://day-18-capstone-integration.vercel.app/docs



\## Deployment Considerations



\- The application uses CPU-based inference.

\- Vercel serverless functions have execution and resource limitations.

\- Generated result files are stored temporarily under `/tmp` in the deployed environment.

\- Temporary files are not persistent and may disappear when the serverless environment is recycled.

\- Local execution stores results in the project's `results/` directory.



\## Learning Outcomes



\- Integrated computer vision inference with a REST API.

\- Implemented image validation and structured JSON responses.

\- Added application logging and result generation.

\- Tested API functionality locally and in a deployed environment.

\- Deployed a machine learning application using Vercel.



\## Project Status



\*\*Completed – Day 18 of the 20 Days Training\*\*



The deployed API was tested successfully with a sample car image and returned the expected object detection result. 



