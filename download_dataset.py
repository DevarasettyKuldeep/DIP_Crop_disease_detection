"""Download the crop-pest-and-disease-detection dataset into ``./dataset``.

Configure Kaggle credentials in your user Kaggle configuration directory when
required. Credentials must never be stored in this repository.
"""
from pathlib import Path
import os
import shutil
import kagglehub

DATASET_SLUG = "nirmalsankalana/crop-pest-and-disease-detection"
TARGET_DIR = Path("dataset")

print(f"Downloading dataset: {DATASET_SLUG}")
print("This may take several minutes depending on dataset size...\n")

# Download to kagglehub cache
cached_path = kagglehub.dataset_download(DATASET_SLUG)
print(f"\nDownloaded to cache: {cached_path}")

# Copy from cache to local project folder
if TARGET_DIR.exists():
    raise FileExistsError(
        f"'{TARGET_DIR}/' already exists. Remove or rename it yourself before "
        "running this script so an existing local dataset is not deleted."
    )

shutil.copytree(cached_path, TARGET_DIR)
print(f"\nDataset copied to: {TARGET_DIR.resolve()}")

# Show folder structure
print("\nDataset structure:")
for root, dirs, files in os.walk(TARGET_DIR):
    depth = Path(root).relative_to(TARGET_DIR).parts
    depth = 0 if depth == (".",) else len(depth)
    indent = "  " * depth
    print(f"{indent}{os.path.basename(root)}/")
    if depth == 1:
        print(f"{indent}  [{len(files)} images]")
    if depth > 1:
        break

print("\nDone! You can now run the notebooks.")
