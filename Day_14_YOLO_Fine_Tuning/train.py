
from ultralytics import YOLO
import torch

def main():
    print("Starting Day 14: YOLO Fine-Tuning")

    print("PyTorch version:", torch.__version__)
    print("CUDA available:", torch.cuda.is_available())

    if not torch.cuda.is_available():
        raise RuntimeError("CUDA GPU is not available.")

    print("GPU:", torch.cuda.get_device_name(0))

    # Load pretrained YOLOv8 Nano weights
    model = YOLO("yolov8n.pt")

    # Run a small controlled training experiment
    results = model.train(
        data="coco8.yaml",
        epochs=3,
        imgsz=320,
        batch=2,
        device=0,
        workers=0,
        project="runs/day14",
        name="yolo_finetuning",
        exist_ok=True,
        seed=42,
        deterministic=True,
        plots=True
    )

    print("Training completed!")
    print("Best checkpoint:", results.save_dir / "weights" / "best.pt")

if __name__ == "__main__":
    main()

