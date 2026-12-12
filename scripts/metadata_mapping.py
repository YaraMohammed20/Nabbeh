
import pandas as pd
import json
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_DIR = BASE_DIR / "data" / "raw" / "FSD50K"
GT_DIR = DATA_DIR / "FSD50K.ground_truth"
META_DIR = DATA_DIR / "FSD50K.metadata"

# Load vocabulary without assuming column positions
vocabulary = pd.read_csv(
    GT_DIR / "vocabulary.csv",
    header=None
)

# Load class metadata
with open(
    META_DIR / "class_info_FSD50K.json",
    "r",
    encoding="utf-8"
) as file:
    metadata = json.load(file)

# Identify class names and MIDs from each row
class_mapping = []

for _, row in vocabulary.iterrows():
    values = [str(v).strip() for v in row if pd.notna(v)]

    mid = next(
        (v for v in values if re.fullmatch(r"/m/[a-zA-Z0-9_]+", v)),
        None
    )

    class_name = next(
        (v for v in values if v != mid and not v.isdigit()),
        None
    )

    if mid and class_name:
        class_mapping.append({
            "class_name": class_name,
            "mid": mid
        })

# Match vocabulary with metadata
results = []

for item in class_mapping:
    class_name = item["class_name"]
    mid = item["mid"]

    details = metadata.get(mid, {})

    results.append({
        "class_name": class_name,
        "mid": mid,
        "metadata_found": bool(details),
        "examples_count": len(details.get("examples", [])),
        "verification_examples_count": len(
            details.get("verification_examples", [])
        ),
        "faq_available": bool(details.get("faq"))
    })

result = pd.DataFrame(results)

# Save metadata inventory
output_dir = BASE_DIR / "data" / "processed"
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "metadata_inventory.csv"
result.to_csv(output_file, index=False)

print("===== METADATA MAPPING RESULTS =====")
print(result.to_string(index=False))

print("\nTotal vocabulary classes:", len(class_mapping))
print("Matched metadata:", result["metadata_found"].sum())
print("Unmatched metadata:", (~result["metadata_found"]).sum())

print("\nSaved to:", output_file)

# Inspect target sound examples
targets = [
    "Alarm", "Siren", "Doorbell", "Knock",
    "Crying_and_sobbing", "Shout",
    "Glass", "Bark", "Dog",
    "Vehicle_horn_and_car_horn_and_honking"
]

print("\n===== NABBEH TARGET EXAMPLES =====")

for target in targets:
    match = result[result["class_name"] == target]

    if not match.empty:
        print(
            target,
            "->",
            int(match.iloc[0]["examples_count"]),
            "examples"
        )
