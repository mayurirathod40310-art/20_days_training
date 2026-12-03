\# Day 17 – Testing and Performance



\## Objective

Test the Day 16 FastAPI object detection application and measure basic API latency.



\## Project Structure



```text

Day\_17\_Testing\_Performance/

│

├── tests/

│   └── test\_api.py

│

├── performance\_test.py

├── latency\_note.md

└── README.md

```



\## Technologies Used

\- Python 3.13.7

\- FastAPI

\- Pytest

\- HTTPX

\- Pillow

\- Unittest Mock

\- YOLO



\## Automated Testing



Four automated tests were implemented:



1\. \*\*Valid Image Test:\*\* Checks successful processing of a valid JPEG image.

2\. \*\*Invalid File Test:\*\* Checks rejection of unsupported file uploads.

3\. \*\*Response Shape Test:\*\* Verifies the JSON response structure and detection fields.

4\. \*\*Empty Detection Test:\*\* Checks correct handling of images with no detected objects.



\### Run Tests



```bash

python -m pytest tests -v

```



\### Test Results



\- Total tests: 4

\- Passed: 4

\- Failed: 0



YOLO was mocked during testing to avoid loading actual model weights.



\## Performance Testing



A performance script was created to measure API request latency using a mocked model.



\### Results



| Metric | Result |

|---|---:|

| Total Requests | 10 |

| Average Latency | 9.85 ms |

| Minimum Latency | 6.44 ms |

| Maximum Latency | 37.11 ms |



\*\*Note:\*\* These measurements represent API overhead with a mocked model, not actual YOLO inference performance.



See `latency\_note.md` for detailed observations.



\## Key Learnings



\- Writing automated API tests using pytest.

\- Testing FastAPI endpoints with TestClient.

\- Mocking machine learning models during testing.

\- Validating API responses and error handling.

\- Measuring basic request latency.

\- Understanding cold-start and memory considerations.



\## Conclusion



Successfully implemented automated tests for the FastAPI object detection application and measured basic API latency using a mocked YOLO model.



