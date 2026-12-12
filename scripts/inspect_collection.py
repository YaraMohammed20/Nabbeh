
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

COLLECTION_DIR = (
    BASE_DIR
    / "data"
    / "raw"
    / "FSD50K"
    / "FSD50K.ground_truth"
    / "collection"
)

print("===== COLLECTION FILES =====")

if not COLLECTION_DIR.exists():
    print("Collection folder not found!")
else:
    for item in sorted(COLLECTION_DIR.iterdir()):
        if item.is_file():
            print(f"FILE: {item.name} | SIZE: {item.stat().st_size:,} bytes")
        else:
            print(f"FOLDER: {item.name}")
