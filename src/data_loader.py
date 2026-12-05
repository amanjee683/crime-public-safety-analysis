"""
Module for loading crime and public safety datasets.
"""

from pathlib import Path
from typing import Union

import pandas as pd


def load_crime_data(filepath: Union[str, Path]) -> pd.DataFrame:
    """
    Load crime dataset from a CSV or JSON file.

    Parameters
    ----------
    filepath : str or Path
        Path to the input CSV or JSON file.

    Returns
    -------
    pd.DataFrame
        Loaded dataset.

    Raises
    ------
    FileNotFoundError
        If the file does not exist.
    ValueError
        If the file format is unsupported or the file is empty.
    """
    filepath = Path(filepath)

    if not filepath.exists():
        raise FileNotFoundError(f"Dataset not found at: {filepath}")

    suffix = filepath.suffix.lower()

    try:
        if suffix == ".csv":
            df = pd.read_csv(filepath)
        elif suffix == ".json":
            df = pd.read_json(filepath)
        else:
            raise ValueError(
                f"Unsupported file format '{suffix}'. "
                "Please provide a CSV or JSON file."
            )
    except Exception as exc:
        raise ValueError(f"Failed to read file {filepath}: {exc}") from exc

    if df.empty:
        raise ValueError(f"The file {filepath} is empty.")

    print(f"Loaded dataset with shape {df.shape} from {filepath}")
    return df


def save_processed_data(df: pd.DataFrame, output_path: Union[str, Path]) -> None:
    """
    Save a processed DataFrame to CSV.

    Parameters
    ----------
    df : pd.DataFrame
        The processed dataset.
    output_path : str or Path
        Destination path for the CSV file.
    """
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Processed data saved to {output_path}")
