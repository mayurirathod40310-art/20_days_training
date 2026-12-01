\# Day 13 – Dataset Quality and Annotation QA Checklist



\## 1. Dataset Directory Structure



\- \[ ] Dataset root directory exists.

\- \[ ] `data.yaml` file is available.

\- \[ ] Images folder contains train, val and test directories.

\- \[ ] Labels folder contains train, val and test directories.

\- \[ ] Dataset paths in YAML are correct.



\## 2. Image and Label Verification



\- \[ ] All image files are readable.

\- \[ ] Every image has a corresponding label file.

\- \[ ] No unnecessary annotation files exist.

\- \[ ] Image and label filenames match.

\- \[ ] Empty annotation files are reviewed.



\## 3. Annotation Format Verification



\- \[ ] Each annotation contains exactly five values.

\- \[ ] Class IDs are integers.

\- \[ ] Class IDs match the classes defined in data.yaml.

\- \[ ] Coordinates are numeric and finite.

\- \[ ] Coordinates are normalized between 0 and 1.

\- \[ ] Bounding-box width and height are greater than zero.

\- \[ ] Bounding boxes remain within image boundaries.



\## 4. Class Distribution



\- \[ ] Number of objects per class is checked.

\- \[ ] Missing classes are identified.

\- \[ ] Class imbalance is reviewed.

\- \[ ] Incorrect class assignments are reviewed.



\## 5. Data Split Verification



\- \[ ] Training split is checked.

\- \[ ] Validation split is checked.

\- \[ ] Testing split is checked.

\- \[ ] Image and label counts are compared.

\- \[ ] Duplicate images across splits are identified.

\- \[ ] Data leakage is reviewed.



\## 6. Final Quality Assurance



\- \[ ] All detected errors are resolved.

\- \[ ] Warnings are reviewed.

\- \[ ] Dataset validator runs successfully.

\- \[ ] Final validation report is reviewed.

\- \[ ] Dataset is ready for further model development.



\## 7. Testing Evidence



| Test Case | Expected Result | Status |

|---|---|---|

| Valid dataset | Validation passed | Passed |

| Invalid class ID | Error detected | Passed |

| Invalid coordinates | Error detected | Passed |

| Missing label | Error detected | Passed |

| Malformed annotation | Error detected | Passed |

| Duplicate images | Leakage detected | Passed |



\*\*Conclusion:\*\* The dataset validator checks directory structure, image-label matching, annotation format, class IDs, bounding-box coordinates, split counts and duplicate images across dataset splits.



