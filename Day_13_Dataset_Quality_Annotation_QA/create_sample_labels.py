
from pathlib import Path

BASE_DIR = Path("dataset")

splits = {
    "train": 6,
    "val": 2,
    "test": 2
}

sample_annotations = [
    "0 0.50 0.50 0.30 0.40",
    "1 0.40 0.45 0.25 0.30",
    "2 0.60 0.55 0.20 0.25"
]

for split, count in splits.items():
    label_dir = BASE_DIR / "labels" / split

    for i in range(1, count + 1):
        label_path = label_dir / f"image_{i}.txt"

        annotation = sample_annotations[(i - 1) % 3]

        label_path.write_text(annotation + "\n")

print("Sample YOLO annotation files created successfully!")


