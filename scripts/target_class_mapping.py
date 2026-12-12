
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT = BASE_DIR / "data" / "processed" / "class_distribution.csv"
OUTPUT = BASE_DIR / "data" / "processed" / "target_class_mapping.csv"

df = pd.read_csv(INPUT)

# Nabbeh target sounds and their available FSD50K labels
targets = {
    "Emergency Alarm": ["Alarm"],
    "Emergency Siren": ["Siren"],
    "Fire Alarm": ["Fire"],
    "Car Horn": ["Vehicle_horn_and_car_horn_and_honking"],
    "Doorbell": ["Doorbell"],
    "Door Knock": ["Knock"],
    "Baby Crying": ["Crying_and_sobbing"],
    "Human Calling": ["Shout", "Speech"],
    "Glass Breaking": ["Glass"],
    "Dog Barking": ["Bark", "Dog"],
}

rows = []

for target, candidates in targets.items():

    for candidate in candidates:

        match = df[df["class_name"] == candidate]

        if not match.empty:
            count = int(match.iloc[0]["total_count"])

            rows.append({
                "target_sound": target,
                "fsd50k_class": candidate,
                "samples": count,
                "status": "Available - Needs Verification"
            })

        else:
            rows.append({
                "target_sound": target,
                "fsd50k_class": candidate,
                "samples": 0,
                "status": "Not Found - Needs Research"
            })

result = pd.DataFrame(rows)

result.to_csv(OUTPUT, index=False)

print("===== TARGET CLASS MAPPING =====")
print(result.to_string(index=False))

print("\nTotal target sounds:", len(targets))
print("Available mappings:", (result["samples"] > 0).sum())
print("Saved to:", OUTPUT)
