
from pathlib import Path
import pandas as pd
import subprocess
import tempfile
import shutil

# ==========================================
# NABBEH | MISSING TARGET AUDIO EXTRACTION
# ==========================================

ROOT = Path(__file__).resolve().parent.parent

SEVEN_ZIP = Path(
    r"C:\Program Files\Unity 2020.3.49f1\Editor\Data\Tools\7z.exe"
)

METADATA_FILE = ROOT / "data/processed/target_audio_metadata.csv"
ARCHIVES_DIR = ROOT / "data/raw/archives"
OUTPUT_DIR = ROOT / "data/processed/audio"

ARCHIVES = {
    "dev": ARCHIVES_DIR / "Dev/FSD50K.dev_audio.zip",
    "eval": ARCHIVES_DIR / "Eval/FSD50K.eval_audio.zip",
}

ARCHIVE_FOLDERS = {
    "dev": "FSD50K.dev_audio",
    "eval": "FSD50K.eval_audio",
}


def get_file_id(value):
    """Convert metadata filename ID to a WAV filename."""
    name = Path(str(value)).stem

    if name.endswith(".0"):
        name = name[:-2]

    return name


def main():

    print("=" * 55)
    print("NABBEH | MISSING TARGET AUDIO EXTRACTION")
    print("=" * 55)

    # Check required files
    if not SEVEN_ZIP.exists():
        raise FileNotFoundError(f"7-Zip not found: {SEVEN_ZIP}")

    if not METADATA_FILE.exists():
        raise FileNotFoundError(f"Metadata not found: {METADATA_FILE}")

    # Load metadata
    df = pd.read_csv(METADATA_FILE)

    required_columns = {"split", "fname"}
    if not required_columns.issubset(df.columns):
        raise ValueError("Metadata must contain split and fname columns.")

    df = df.drop_duplicates(subset=["split", "fname"]).copy()

    total_extracted = 0
    total_missing = 0
    total_failed = 0

    print(f"\nUnique metadata files: {len(df)}")

    for split in ["dev", "eval"]:

        print("\n" + "-" * 45)
        print(f"Processing: {split.upper()}")
        print("-" * 45)

        archive = ARCHIVES[split]
        output_folder = OUTPUT_DIR / split.capitalize()

        output_folder.mkdir(parents=True, exist_ok=True)

        if not archive.exists():
            print(f"ERROR: Archive not found: {archive}")
            total_failed += 1
            continue

        split_df = df[df["split"].astype(str).str.lower() == split]

        expected_ids = {
            get_file_id(value)
            for value in split_df["fname"]
        }

        existing_ids = {
            path.stem
            for path in output_folder.glob("*.wav")
        }

        missing_ids = sorted(expected_ids - existing_ids)

        print(f"Metadata files: {len(expected_ids)}")
        print(f"Already extracted: {len(expected_ids) - len(missing_ids)}")
        print(f"Missing files: {len(missing_ids)}")

        if not missing_ids:
            print("Nothing to extract.")
            continue

        # Create temporary extraction workspace
        with tempfile.TemporaryDirectory(prefix=f"nabbeh_{split}_") as temp:

            temp_dir = Path(temp)
            list_file = temp_dir / "files_to_extract.txt"
            extraction_dir = temp_dir / "extracted"

            extraction_dir.mkdir()

            archive_folder = ARCHIVE_FOLDERS[split]

            # 7-Zip expects paths relative to the archive root
            archive_entries = [
                f"{archive_folder}\\{file_id}.wav"
                for file_id in missing_ids
            ]

            list_file.write_text(
                "\n".join(archive_entries),
                encoding="utf-8"
            )

            command = [
                str(SEVEN_ZIP),
                "e",
                str(archive),
                f"@{list_file}",
                f"-o{extraction_dir}",
                "-y",
                "-bso1",
                "-bsp1",
            ]

            print("\nStarting selective extraction...")
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                errors="replace"
            )

            if result.stdout:
                print(result.stdout[-2500:])

            if result.stderr:
                print("7-Zip messages:")
                print(result.stderr[-1500:])

            # Move successfully extracted files to final folders
            extracted_count = 0
            failed_ids = []

            for file_id in missing_ids:

                extracted_file = extraction_dir / f"{file_id}.wav"
                destination = output_folder / f"{file_id}.wav"

                if extracted_file.exists() and extracted_file.stat().st_size > 0:

                    if not destination.exists():
                        shutil.move(
                            str(extracted_file),
                            str(destination)
                        )

                    extracted_count += 1

                else:
                    failed_ids.append(file_id)

            total_extracted += extracted_count
            total_failed += len(failed_ids)

            print(f"\nSuccessfully extracted: {extracted_count}")
            print(f"Failed or not found: {len(failed_ids)}")
            print(f"7-Zip exit code: {result.returncode}")

            if failed_ids:
                failed_file = (
                    ROOT / "data/processed"
                    / f"failed_extraction_{split}.txt"
                )

                failed_file.write_text(
                    "\n".join(failed_ids),
                    encoding="utf-8"
                )

                print(f"Failed IDs saved to: {failed_file}")

    # Final report
    print("\n" + "=" * 55)
    print("NABBEH | EXTRACTION SUMMARY")
    print("=" * 55)

    final_dev = len(list((OUTPUT_DIR / "Dev").glob("*.wav")))
    final_eval = len(list((OUTPUT_DIR / "Eval").glob("*.wav")))

    print(f"Newly extracted: {total_extracted}")
    print(f"Failed or missing: {total_failed}")
    print(f"Final Dev WAV files: {final_dev}")
    print(f"Final Eval WAV files: {final_eval}")
    print(f"Final total WAV files: {final_dev + final_eval}")

    print("\nExtraction process finished.")


if __name__ == "__main__":
    main()
