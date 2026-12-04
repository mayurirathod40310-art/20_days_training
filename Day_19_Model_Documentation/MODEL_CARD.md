\# Model Card – YOLO11n Object Detection API



\## 1. Model Overview



| Field | Details |

|---|---|

| Model Name | YOLO11n |

| Model Type | Object Detection |

| Framework | Ultralytics YOLO |

| API Framework | FastAPI |

| API Version | 2.0.0 |

| Model Weights | models/yolo11n.pt |

| Deployment | Vercel |



This model is integrated into a FastAPI application to detect objects in uploaded images and return structured detection results.



\## 2. Intended Use



The model is intended for:



\- Educational computer vision experiments.

\- Object detection demonstrations.

\- Learning machine learning model deployment.

\- Testing image inference through REST APIs.

\- Exploring automated image analysis.



\## 3. Out-of-Scope Use



The model should not be used as the sole basis for:



\- Safety-critical decisions.

\- Identifying or tracking individuals.

\- High-impact decisions affecting people.

\- Security enforcement or automated surveillance.

\- Applications requiring guaranteed detection accuracy.



Human verification is recommended before acting on predictions.



\## 4. Performance and Evaluation



The Day 18 API was tested using sample images.



One documented example detected a car with a confidence score of 0.9087.



This is an individual prediction, not an overall model accuracy measurement.



\*\*Aggregate evaluation metrics for the exact YOLO11n weights used by Day 18 have not been independently established.\*\*



The Day 14 training experiment used YOLOv8n with COCO8. Its evaluation results must not be attributed to the YOLO11n model without further verification.



\## 5. Data Provenance



\- The Day 18 API uses the YOLO11n weights stored in `models/yolo11n.pt`.

\- The model file is present in the Day 18 project repository.

\- The exact origin and training history of these YOLO11n weights have not been independently verified.

\- Day 14 separately documented a controlled YOLOv8n transfer-learning experiment using the COCO8 dataset.



The Day 14 experiment and Day 18 deployed model are documented separately because they use different model architectures.



Dataset licensing and model-weight redistribution permissions should be checked before commercial use.



\## 6. Limitations



\- Detection performance may vary with image quality and lighting.

\- Small, blurred or partially hidden objects may be missed.

\- False positives and false negatives are possible.

\- Performance on unfamiliar environments is not guaranteed.

\- Limited evaluation evidence prevents claims of broad real-world reliability.



\## 7. Bias and Fairness



The model may perform differently across object categories, environments and image conditions.



Potential limitations include:



\- Uneven representation of object categories.

\- Differences in lighting and image quality.

\- Poor performance on unfamiliar visual environments.

\- Dataset-related representation bias.



Broader testing is required to identify and measure these differences.



\## 8. Privacy and Data Handling



The API accepts JPEG, PNG and WEBP images with a maximum upload size of 4 MB.



Uploaded images are processed for inference. The application generates annotated images and JSON result files.



\- Local results are stored in the project's `results/` directory.

\- Vercel results are stored temporarily in `/tmp/day18-results`.

\- Temporary serverless storage is not guaranteed to be persistent.

\- Uploaded images may contain personal or sensitive information.



Users should upload only images they are authorized to process and should avoid submitting sensitive information unnecessarily.



\## 9. Failure Modes



Possible failure modes include:



\- Incorrect object classification.

\- Missing objects.

\- Incorrect bounding box coordinates.

\- Low-confidence predictions.

\- Unsupported image formats.

\- Corrupted or unreadable image files.

\- Model loading or inference failures.

\- Resource limitations during deployment.



The API includes input validation and error handling, but these safeguards do not guarantee correct predictions.



\## 10. Responsible Use



This project is intended for educational and experimental purposes.



Model predictions should be treated as estimates rather than verified facts. Important decisions should not depend exclusively on automated predictions.



\## 11. Versioning and Maintenance



The Day 18 project uses pinned dependencies documented in its `requirements.txt` file.



Model weights, source code, configuration and evaluation results should be versioned and documented whenever changes are made.



This model card should be updated when the model, data, evaluation evidence or intended use changes.



\## 12. References



\- Google Model Cards: https://modelcards.withgoogle.com/about

\- NIST AI Risk Management Framework: https://www.nist.gov/itl/ai-risk-management-framework



\---



\*\*Documentation Status:\*\* Day 19 – Initial Model Card  

\*\*Project:\*\* Day 18 Capstone Integration

