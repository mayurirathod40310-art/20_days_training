\# Day 13 – Dataset Quality and Annotation QA



\## Overview

This project implements a Python-based YOLO dataset validator to check dataset quality and annotation consistency.



\## Learning Objectives

\- Understand YOLO dataset directory structure.

\- Validate dataset configuration using data.yaml.

\- Check image and label paths.

\- Identify missing and inconsistent annotations.

\- Validate class IDs and bounding-box coordinates.

\- Calculate class distribution.

\- Identify duplicate images across train, val and test splits.



\## Project Structure



```text

Day\_13\_Dataset\_Quality\_Annotation\_QA/

│

├── dataset/

│   ├── data.yaml

│   ├── images/

│   │   ├── train/

│   │   ├── val/

│   │   └── test/

│   └── labels/

│       ├── train/

│       ├── val/

│       └── test/

│

├── create\_sample\_dataset.py

├── create\_sample\_labels.py

├── dataset\_validator.py

├── qa\_checklist.md

└── README.md

```



\## Technologies Used

\- Python

\- Pillow

\- PyYAML

\- pathlib

\- hashlib

\- collections



\## How to Run



\### 1. Install dependencies



```bash

python -m pip install Pillow PyYAML

```



\### 2. Generate sample images



```bash

python create\_sample\_dataset.py

```



\### 3. Generate sample annotations



```bash

python create\_sample\_labels.py

```



\### 4. Run the dataset validator



```bash

python dataset\_validator.py

```



\## Validation Features

1\. Dataset directory verification.

2\. YAML configuration checking.

3\. Image and label matching.

4\. Empty and missing annotation detection.

5\. Class ID validation.

6\. Bounding-box coordinate validation.

7\. Class distribution reporting.

8\. Train, validation and test split counts.

9\. Exact duplicate image detection across splits.



\## Testing

The validator was tested using both valid and intentionally incorrect annotations.



It successfully identified:

\- Invalid class IDs.

\- Out-of-range coordinates.

\- Incorrect annotation formats.

\- Missing label files.

\- Duplicate images across splits.



\## Final Result

The restored sample dataset successfully passed validation with zero errors and zero warnings.



\## Reference Material

\- https://docs.ultralytics.com/datasets/detect/

\- https://docs.ultralytics.com/datasets/



\## Conclusion

This project demonstrates how automated dataset validation can help identify annotation problems and improve dataset quality before model training.



