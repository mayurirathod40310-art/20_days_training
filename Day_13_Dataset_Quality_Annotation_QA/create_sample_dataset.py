

from pathlib import Path
from PIL import Image

BASE_DIR = Path("dataset")

splits = {
    "train": 6,
    "val": 2,
    "test": 2
}

colors = [
    "red", "blue", "green", "yellow",
    "orange", "purple", "cyan", "pink",
    "gray", "brown"
]

index = 0

for split, count in splits.items():
    image_dir = BASE_DIR / "images" / split

    for i in range(1, count + 1):
        image_path = image_dir / f"image_{i}.jpg"

        image = Image.new(
            "RGB",
            (640, 480),
            color=colors[index]
        )

        image.save(image_path)
        index += 1

print("Unique sample images created successfully!")



