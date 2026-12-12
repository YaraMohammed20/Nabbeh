
import json
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

GT_DIR = BASE_DIR / "data" / "raw" / "FSD50K" / "FSD50K.ground_truth"
META_DIR = BASE_DIR / "data" / "raw" / "FSD50K" / "FSD50K.metadata"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

vocabulary = pd.read_csv(
    GT_DIR / "vocabulary.csv",
    header=None
)

with open(
    META_DIR / "class_info_FSD50K.json",
    "r",
    encoding="utf-8"
) as file:
    class_info = json.load(file)

# الأصوات اللي محتاجين نراجعها في Nabbeh
target_classes = [
    "Alarm",
    "Siren",
    "Fire",
    "Vehicle_horn_and_car_horn_and_honking",
    "Doorbell",
    "Knock",
    "Crying_and_sobbing",
    "Shout",
    "Glass",
    "Bark",
    "Dog",
    "Child_speech_and_kid_speaking",
    "Screaming",
    "Explosion"
]

results = []

for _, row in vocabulary.iterrows():

    class_name = str(row.iloc[1])
    mid = str(row.iloc[2])

    if class_name not in target_classes:
        continue

    details = class_info.get(mid, {})

    examples = details.get("examples", [])
    verification = details.get("verification_examples", [])

    print(f"\n===== {class_name} =====")
    print("MID:", mid)
    print("Examples:", examples)
    print("Verification examples:", verification)

    for example_id in examples:
        results.append({
            "class_name": class_name,
            "mid": mid,
            "example_type": "example",
            "freesound_id": example_id
        })

    for example_id in verification:
        results.append({
            "class_name": class_name,
            "mid": mid,
            "example_type": "verification",
            "freesound_id": example_id
        })

df = pd.DataFrame(results)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

output_file = OUTPUT_DIR / "target_class_examples.csv"
df.to_csv(output_file, index=False)

print("\n===== SUMMARY =====")
print("Target classes found:", df["class_name"].nunique())
print("Total example references:", len(df))
print("Saved to:", output_file)
