
import pandas as pd
import numpy as np


def clean_data(df, id_column, numeric_columns, text_columns):
    """Clean DataFrame and return cleaned data with summary."""

    df = df.copy()

    original_rows = len(df)

    # Remove duplicate records
    df = df.drop_duplicates()

    # Remove duplicate IDs
    if id_column in df.columns:
        df = df.drop_duplicates(subset=[id_column])

    # Convert numeric columns
    for col in numeric_columns:
        if col in df.columns:
            df[col] = pd.to_numeric(
                df[col], errors="coerce"
            )

            # Replace missing values with median
            if df[col].notna().any():
                df[col] = df[col].fillna(df[col].median())

    # Clean text columns
    for col in text_columns:
        if col in df.columns:
            df[col] = (
                df[col]
                .astype("string")
                .str.strip()
                .str.title()
            )

            df[col] = df[col].fillna("Unknown")

    # Create data quality summary
    summary = {
        "original_rows": original_rows,
        "cleaned_rows": len(df),
        "duplicates_removed": original_rows - len(df),
        "missing_values": df.isnull().sum().to_dict()
    }

    print("\nData Cleaning Completed")
    print("Original Rows:", original_rows)
    print("Cleaned Rows:", len(df))
    print("Duplicates Removed:", summary["duplicates_removed"])

    # Return exactly TWO values
    return df, summary
