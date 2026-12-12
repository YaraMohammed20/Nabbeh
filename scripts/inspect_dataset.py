
import pandas as pd
from pathlib import Path

# Dataset paths
BASE_DIR = Path(__file__).resolve().parents[1]

GROUND_TRUTH = BASE_DIR / "data" / "raw" / "FSD50K" / "FSD50K.ground_truth"

# Load dataset files
dev = pd.read_csv(GROUND_TRUTH / "dev.csv")
eval_data = pd.read_csv(GROUND_TRUTH / "eval.csv")
vocabulary = pd.read_csv(
    GROUND_TRUTH / "vocabulary.csv",
    header=None
)

print("\nVocabulary shape:", vocabulary.shape)
print(vocabulary.head())
print(vocabulary.tail())

# Basic inspection
print("===== FSD50K DATASET OVERVIEW =====")

print(f"Development samples: {len(dev)}")
print(f"Evaluation samples: {len(eval_data)}")
print(f"Total samples: {len(dev) + len(eval_data)}")

print("\n===== DEV DATA =====")
print(dev.head())
print(dev.info())

print("\n===== EVAL DATA =====")
print(eval_data.head())

print("\n===== VOCABULARY =====")
print(vocabulary.head())
print(f"Total sound classes: {len(vocabulary)}")

# Check missing values
print("\n===== MISSING VALUES =====")
print(dev.isnull().sum())
print(eval_data.isnull().sum())

# Check duplicate records
print("\n===== DUPLICATES =====")
print("Dev:", dev.duplicated(subset="fname").sum())
print("Eval:", eval_data.duplicated(subset="fname").sum())
