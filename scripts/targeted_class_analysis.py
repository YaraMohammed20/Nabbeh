
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

FILE = BASE_DIR / "data" / "processed" / "class_distribution.csv"

df = pd.read_csv(FILE)

# Sounds relevant to Nabbeh
keywords = [
    "alarm",
    "siren",
    "fire",
    "horn",
    "doorbell",
    "door_knock",
    "knock",
    "baby",
    "cry",
    "speech",
    "calling",
    "shout",
    "glass",
    "break",
    "bark",
    "dog",
    "emergency",
    "vehicle"
]

# Find matching classes
matches = df[
    df["class_name"].str.lower().apply(
        lambda label: any(word in label for word in keywords)
    )
].copy()

matches = matches.sort_values("total_count", ascending=False)

print("===== NABBEH TARGETED SOUND ANALYSIS =====")
print(matches.to_string(index=False))

print("\nTotal matching classes:", len(matches))

# Save results
output = BASE_DIR / "data" / "processed" / "nabbeh_targeted_classes.csv"

matches.to_csv(output, index=False)

print("\nSaved to:", output)
