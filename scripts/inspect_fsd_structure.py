
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
FSD_DIR = BASE_DIR / "data" / "raw" / "FSD50K"

print("===== FSD50K DIRECTORY STRUCTURE =====")
print("FSD50K path:", FSD_DIR)
print("Exists:", FSD_DIR.exists())

if FSD_DIR.exists():
    for item in sorted(FSD_DIR.iterdir()):
        if item.is_dir():
            print(f"\n[FOLDER] {item.name}")

            for sub_item in sorted(item.iterdir()):
                kind = "FOLDER" if sub_item.is_dir() else "FILE"
                print(f"    [{kind}] {sub_item.name}")

                if sub_item.is_dir():
                    for child in list(sub_item.iterdir())[:10]:
                        child_kind = "FOLDER" if child.is_dir() else "FILE"
                        print(f"        [{child_kind}] {child.name}")

        else:
            print(f"[FILE] {item.name}")
