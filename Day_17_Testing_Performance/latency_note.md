\# Day 17 – Latency and Performance Note



\## Test Environment

\- Python: 3.13.7

\- Framework: FastAPI

\- Testing: pytest and TestClient

\- Model: Mocked YOLO model

\- Image size: 640 × 480 pixels

\- Number of requests: 10



\## Performance Results



| Metric | Result |

|---|---:|

| Total requests | 10 |

| Average latency | 9.85 ms |

| Minimum latency | 6.44 ms |

| Maximum latency | 37.11 ms |



\## Observations



\- All 10 API requests completed successfully.

\- Average API overhead was 9.85 ms.

\- The maximum latency was higher than the minimum due to request and system overhead variations.

\- A mocked YOLO model was used to isolate API overhead.



\## Cold Start Considerations



The actual YOLO model is loaded during FastAPI application startup using the lifespan event.



Initial startup may take additional time because model weights need to be loaded into memory.



\## Memory Considerations



\- YOLO model weights consume system or GPU memory.

\- Image processing requires additional memory.

\- Large image uploads can increase memory usage.

\- The API currently limits uploaded images to 10 MB.



\## Conclusion



The FastAPI endpoint successfully handled 10 performance-test requests with an average measured latency of 9.85 ms using a mocked model.



Actual YOLO inference latency and memory consumption were not measured in this experiment.



