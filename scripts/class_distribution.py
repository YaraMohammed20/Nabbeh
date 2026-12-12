
import pandas as pd
from pathlib import Path
from collections import Counter

BASE_DIR = Path(__file__).resolve().parents[1]

GROUND_TRUTH = (
    BASE_DIR / "data" / "raw" / "FSD50K" / "FSD50K.ground_truth"
)

OUTPUT_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load ground truth
dev = pd.read_csv(GROUND_TRUTH / "dev.csv")
eval_data = pd.read_csv(GROUND_TRUTH / "eval.csv")

# Count labels across clips
def count_labels(data):
    counts = Counter()

    for labels in data["labels"].dropna():
        for label in labels.split(","):
            counts[label.strip()] += 1

    return counts

dev_counts = count_labels(dev)
eval_counts = count_labels(eval_data)

# Combine counts
all_classes = set(dev_counts) | set(eval_counts)

distribution = pd.DataFrame([
    {
        "class_name": label,
        "dev_count": dev_counts[label],
        "eval_count": eval_counts[label],
        "total_count": dev_counts[label] + eval_counts[label]
    }
    for label in all_classes
])

distribution = distribution.sort_values(
    "total_count",
    ascending=False
)

# Save results
output_file = OUTPUT_DIR / "class_distribution.csv"
distribution.to_csv(output_file, index=False)

print("===== CLASS DISTRIBUTION =====")
print(distribution.head(20).to_string(index=False))

print("\nTotal unique labels:", len(distribution))
print("Saved to:", output_file)
