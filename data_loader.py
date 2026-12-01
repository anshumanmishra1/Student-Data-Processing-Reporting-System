
import pandas as pd
from pathlib import Path


def load_csv(file_path, expected_columns=None):
    """Load CSV file and validate its columns."""

    file_path = Path(file_path)

    try:
        if not file_path.exists():
            print(f"File not found: {file_path}")
            return None

        df = pd.read_csv(file_path)

        print(f"\nLoaded successfully: {file_path.name}")
        print("Rows and Columns:", df.shape)

        if expected_columns is not None:
            missing_columns = [
                col for col in expected_columns
                if col not in df.columns
            ]

            if missing_columns:
                print("Missing columns:", missing_columns)
                return None

        return df

    except Exception as e:
        print(f"Error loading {file_path.name}: {e}")
        return None


def load_from_records(records):
    """Create DataFrame from dictionary records."""

    try:
        df = pd.DataFrame(records)

        print("\nDataFrame created from records successfully.")

        return df

    except Exception as e:
        print("Error creating DataFrame:", e)
        return None
