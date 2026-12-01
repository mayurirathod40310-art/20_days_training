

\# Day 14 – YOLO Fine-Tuning



\## Objective

Fine-tune a pretrained YOLO object detection model using

transfer learning and conduct a small controlled experiment.



\## Environment

\- Python: 3.13.7

\- Ultralytics: 8.3.251

\- PyTorch: 2.11.0+cu128

\- GPU: NVIDIA GeForce RTX 2050

\- CUDA: Available



\## Experiment Configuration



| Parameter | Value |

|---|---|

| Model | YOLOv8 Nano (yolov8n.pt) |

| Pretrained weights | Yes |

| Dataset | COCO8 |

| Epochs | 3 |

| Image size | 320 |

| Batch size | 2 |

| Device | GPU 0 |

| Workers | 0 |

| Random seed | 42 |



\## Training Command



```bash

python train.py

```



\## Validation Results



| Metric | Epoch 1 | Epoch 2 | Epoch 3 |

|---|---:|---:|---:|

| Precision | 0.6433 | 0.6687 | 0.6687 |

| Recall | 0.6333 | 0.5500 | 0.5500 |

| mAP50 | 0.6210 | 0.6146 | 0.6146 |

| mAP50-95 | 0.4537 | 0.4030 | 0.4030 |



\## Observations



\- Pretrained YOLOv8 Nano weights were used for transfer learning.

\- Training completed successfully for three epochs.

\- Precision improved slightly after the first epoch.

\- Recall and mAP decreased after the first epoch.

\- The experiment demonstrates that additional epochs do not

&#x20; always improve validation performance on a small dataset.

\- The experiment is a learning baseline, not a production model.



\## Generated Artifacts



\- `train.py` – Training script

\- `experiment\_config.yaml` – Experiment configuration

\- `runs/detect/runs/day14/yolo\_finetuning/args.yaml` – Actual settings

\- `runs/detect/runs/day14/yolo\_finetuning/results.csv` – Training metrics

\- `runs/detect/runs/day14/yolo\_finetuning/results.png` – Results graph

\- `runs/detect/runs/day14/yolo\_finetuning/weights/best.pt` – Best checkpoint

\- `runs/detect/runs/day14/yolo\_finetuning/weights/last.pt` – Last checkpoint



\## Learning Outcomes



\- Understood transfer learning using pretrained YOLO weights.

\- Learned important YOLO training parameters.

\- Executed a small GPU-based training experiment.

\- Recorded experiment settings, metrics and checkpoints.

\- Examined validation performance across epochs. 



