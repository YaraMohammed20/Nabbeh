
import pandas as pd
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_DIR = BASE_DIR / "data" / "raw" / "FSD50K"

GT_DIR = DATA_DIR / "FSD50K.ground_truth"
META_DIR = DATA_DIR / "FSD50K.metadata"

# Load vocabulary
vocabulary = pd.read_csv(
    GT_DIR / "vocabulary.csv",
    header=None
)

print("===== VOCABULARY STRUCTURE =====")
print("Shape:", vocabulary.shape)
print(vocabulary.head(10).to_string(index=False))

# Search relevant class names
keywords = [
    "alarm", "siren", "fire", "horn",
    "door", "knock", "cry", "baby",
    "speech", "shout", "glass", "break",
    "dog", "bark", "calling"
]

print("\n===== MATCHING VOCABULARY CLASSES =====")

for _, row in vocabulary.iterrows():
    row_text = " ".join(str(x) for x in row.values)

    if any(word in row_text.lower() for word in keywords):
        print(row_text)

# Inspect metadata structure

metadata_file = META_DIR / "class_info_FSD50K.json"

with open(metadata_file, "r", encoding="utf-8") as file:
    class_info = json.load(file)

print("\n===== METADATA STRUCTURE =====")

print("Type:", type(class_info))
print("Total entries:", len(class_info))

# Display first 3 keys
for key in list(class_info.keys())[:3]:
    print("\nKey:", key)
    print("Value:")
    print(json.dumps(class_info[key], indent=2)[:1500])

# Match vocabulary MIDs with metadata keys
print("\n===== VOCABULARY / METADATA MATCHING =====")

for _, row in vocabulary.iterrows():

    class_name = row.iloc[0]
    mid = row.iloc[1]

    if mid in class_info:
        print(f"{class_name} -> Metadata found")
