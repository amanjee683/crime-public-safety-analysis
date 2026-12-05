"""
Module for preprocessing crime and public safety data.
Handles missing values, duplicates, and data type inconsistencies.
"""

from typing import Optional

import numpy as np
import pandas as pd


def identify_missing_values(df: pd.DataFrame) -> pd.Series:
    """
    Return the count of missing values per column.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.

    Returns
    -------
    pd.Series
        Number of missing values for each column.
    """
    return df.isna().sum()


def handle_missing_values(
    df: pd.DataFrame,
    numeric_strategy: str = "median",
    drop_threshold: float = 0.5,
) -> pd.DataFrame:
    """
    Handle missing values in the dataset.

    - Drops columns with more than `drop_threshold` fraction missing.
    - For remaining numeric columns, fills with median (or mean).
    - For object columns, fills with mode or 'Unknown'.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe (will be copied).
    numeric_strategy : str
        'median' or 'mean' for numeric columns.
    drop_threshold : float
        Fraction of missing values above which a column is dropped.

    Returns
    -------
    pd.DataFrame
        Cleaned dataframe.
    """
    df = df.copy()
    n_rows = len(df)

    # Drop columns with excessive missingness
    missing_frac = df.isna().mean()
    cols_to_drop = missing_frac[missing_frac > drop_threshold].index.tolist()
    if cols_to_drop:
        print(f"Dropping columns with >{drop_threshold*100}% missing: {cols_to_drop}")
        df = df.drop(columns=cols_to_drop)

    for col in df.columns:
        if df[col].isna().sum() == 0:
            continue

        if pd.api.types.is_numeric_dtype(df[col]):
            if numeric_strategy == "median":
                fill_value = df[col].median()
            else:
                fill_value = df[col].mean()
            df[col] = df[col].fillna(fill_value)
            print(f"Filled missing values in '{col}' with {numeric_strategy}={fill_value:.2f}")
        else:
            mode_val = df[col].mode()
            fill_value = mode_val.iloc[0] if not mode_val.empty else "Unknown"
            df[col] = df[col].fillna(fill_value)
            print(f"Filled missing values in '{col}' with mode/Unknown='{fill_value}'")

    return df


def remove_duplicates(df: pd.DataFrame, subset: Optional[list] = None) -> pd.DataFrame:
    """
    Remove duplicate rows.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.
    subset : list, optional
        Columns to consider for identifying duplicates.
        If None, all columns are used.

    Returns
    -------
    pd.DataFrame
        Dataframe with duplicates removed.
    """
    before = len(df)
    df = df.drop_duplicates(subset=subset, keep="first").reset_index(drop=True)
    after = len(df)
    print(f"Removed {before - after} duplicate rows ({before} → {after})")
    return df


def fix_data_types(df: pd.DataFrame) -> pd.DataFrame:
    """
    Correct inconsistent data types, especially numeric columns
    that may contain string placeholders such as 'N/A'.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.

    Returns
    -------
    pd.DataFrame
        Dataframe with corrected types.
    """
    df = df.copy()

    # Columns that should be numeric
    numeric_candidates = ["Cases_Reported", "Victims", "Crime_Rate_per_100k", "Year"]

    for col in numeric_candidates:
        if col not in df.columns:
            continue

        # Replace common non-numeric placeholders
        df[col] = df[col].replace(["N/A", "NA", "null", "None", "-", ""], np.nan)

        # Coerce to numeric
        df[col] = pd.to_numeric(df[col], errors="coerce")

        print(f"Converted '{col}' to numeric (non-convertible values → NaN)")

    # Ensure Year is integer after cleaning
    if "Year" in df.columns:
        df["Year"] = df["Year"].astype("Int64")

    return df


def preprocess_pipeline(df: pd.DataFrame) -> pd.DataFrame:
    """
    Full preprocessing pipeline for the crime dataset.

    Steps
    -----
    1. Fix data types
    2. Remove duplicates
    3. Handle remaining missing values

    Parameters
    ----------
    df : pd.DataFrame
        Raw dataframe.

    Returns
    -------
    pd.DataFrame
        Fully preprocessed dataframe.
    """
    print("=" * 50)
    print("Starting preprocessing pipeline")
    print("=" * 50)

    print("\n[1/3] Fixing data types...")
    df = fix_data_types(df)

    print("\n[2/3] Removing duplicates...")
    df = remove_duplicates(df)

    print("\n[3/3] Handling missing values...")
    df = handle_missing_values(df, numeric_strategy="median")

    print("\nPreprocessing complete.")
    print(f"Final shape: {df.shape}")
    print("=" * 50)
    return df
