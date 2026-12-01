
from pathlib import Path
from collections import Counter
import hashlib
import math
import yaml
from PIL import Image

# Dataset configuration
DATASET_DIR = Path("dataset")
YAML_FILE = DATASET_DIR / "data.yaml"

SPLITS = ["train", "val", "test"]
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

errors = []
warnings = []
class_distribution = Counter()
split_counts = {}

def report_error(message):
    errors.append(message)
    print("[ERROR]", message)

def report_warning(message):
    warnings.append(message)
    print("[WARNING]", message)

def get_hash(image_path):
    hasher = hashlib.sha256()

    with image_path.open("rb") as file:
        for chunk in iter(lambda: file.read(8192), b""):
            hasher.update(chunk)

    return hasher.hexdigest()


# 1. Check dataset configuration
print("\n========== DATASET VALIDATION ==========\n")

if not YAML_FILE.exists():
    report_error("data.yaml file is missing.")
    class_ids = set()
else:
    try:
        with YAML_FILE.open("r", encoding="utf-8") as file:
            config = yaml.safe_load(file)

        names = config.get("names", {})

        if isinstance(names, list):
            class_ids = set(range(len(names)))
        elif isinstance(names, dict):
            class_ids = {int(key) for key in names}
        else:
            class_ids = set()

        if not class_ids:
            report_error("No valid classes found in data.yaml.")

        print("Classes found:", class_ids)

    except Exception as e:
        report_error(f"Invalid data.yaml: {e}")
        class_ids = set()


# 2. Check folders and files
image_hashes = {}

for split in SPLITS:
    print(f"\n--- Checking {split.upper()} split ---")

    image_dir = DATASET_DIR / "images" / split
    label_dir = DATASET_DIR / "labels" / split

    if not image_dir.is_dir():
        report_error(f"Missing image folder: {image_dir}")
        split_counts[split] = 0
        continue

    if not label_dir.is_dir():
        report_error(f"Missing label folder: {label_dir}")
        split_counts[split] = 0
        continue

    images = sorted(
        p for p in image_dir.iterdir()
        if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS
    )

    labels = sorted(label_dir.glob("*.txt"))

    split_counts[split] = len(images)

    print("Images:", len(images))
    print("Labels:", len(labels))

    image_stems = {p.stem for p in images}
    label_stems = {p.stem for p in labels}

    # Check missing and orphan labels
    for stem in image_stems - label_stems:
        report_error(f"{split}: Missing label for {stem}")

    for stem in label_stems - image_stems:
        report_warning(f"{split}: Label has no matching image: {stem}")

    # Validate each image and annotation
    for image_path in images:

        try:
            with Image.open(image_path) as img:
                img.verify()
        except Exception:
            report_error(f"Invalid or unreadable image: {image_path}")
            continue

        digest = get_hash(image_path)

        if digest in image_hashes:
            previous = image_hashes[digest]
            if previous[0] != split:
                report_error(
                    f"Image leakage: {previous[0]}/{previous[1]} "
                    f"and {split}/{image_path.name} are identical."
                )
        else:
            image_hashes[digest] = (split, image_path.name)

        label_path = label_dir / f"{image_path.stem}.txt"

        if not label_path.exists():
            continue

        try:
            lines = label_path.read_text(
                encoding="utf-8"
            ).splitlines()

            if not lines:
                report_warning(
                    f"Empty annotation file: {label_path}"
                )
                continue

            for line_number, line in enumerate(lines, start=1):
                parts = line.split()

                if len(parts) != 5:
                    report_error(
                        f"{label_path}, line {line_number}: "
                        "Expected exactly 5 values."
                    )
                    continue

                try:
                    class_value = float(parts[0])
                    coordinates = [float(v) for v in parts[1:]]

                    if (not math.isfinite(class_value)
                            or not class_value.is_integer()):
                        report_error(
                            f"{label_path}, line {line_number}: "
                            "Class ID must be an integer."
                        )
                        continue

                    class_id = int(class_value)

                    if class_id not in class_ids:
                        report_error(
                            f"{label_path}, line {line_number}: "
                            f"Invalid class ID {class_id}."
                        )
                        continue

                    if not all(math.isfinite(v) for v in coordinates):
                        report_error(
                            f"{label_path}, line {line_number}: "
                            "Coordinates must be finite numbers."
                        )
                        continue

                    x, y, width, height = coordinates

                    if not all(0 <= v <= 1 for v in coordinates):
                        report_error(
                            f"{label_path}, line {line_number}: "
                            "Coordinates must be between 0 and 1."
                        )
                        continue

                    if width == 0 or height == 0:
                        report_error(
                            f"{label_path}, line {line_number}: "
                            "Bounding box has zero area."
                        )
                        continue

                    if (x - width / 2 < 0 or
                        x + width / 2 > 1 or
                        y - height / 2 < 0 or
                        y + height / 2 > 1):
                        report_error(
                            f"{label_path}, line {line_number}: "
                            "Bounding box extends outside the image."
                        )
                        continue

                    class_distribution[class_id] += 1

                except ValueError:
                    report_error(
                        f"{label_path}, line {line_number}: "
                        "Non-numeric annotation value."
                    )

        except OSError as e:
            report_error(f"Cannot read {label_path}: {e}")


# 3. Display split counts and class distribution
print("\n========== SPLIT COUNTS ==========")

for split, count in split_counts.items():
    print(f"{split.upper()}: {count} images")

print("\n========== CLASS DISTRIBUTION ==========")

for class_id in sorted(class_ids):
    print(f"Class {class_id}: {class_distribution[class_id]} objects")


# 4. Final validation report
print("\n========== FINAL QA REPORT ==========")
print("Total errors:", len(errors))
print("Total warnings:", len(warnings))

if errors:
    print("RESULT: VALIDATION FAILED")
else:
    print("RESULT: VALIDATION PASSED")

print("\nDataset validation completed.")

