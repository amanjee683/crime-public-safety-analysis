"""
Unit tests for the data_loader and analyzer modules using pytest.
Covers valid inputs, missing/invalid data and error handling.
"""

import pandas as pd
import pytest

from src.analyzer import (
    compute_summary_statistics,
    frequency_distribution,
    top_crime_types,
    yearly_trend,
)
from src.data_loader import load_crime_data, save_processed_data


@pytest.fixture
def clean_df():
    """Small clean dataframe with known values."""
    return pd.DataFrame(
        {
            "Year": [2020, 2020, 2021, 2021],
            "State": ["Karnataka", "Delhi", "Karnataka", "Delhi"],
            "Crime_Type": ["Theft", "Theft", "Assault", "Theft"],
            "Cases_Reported": [100, 200, 50, 150],
            "Victims": [110, 210, 55, 160],
        }
    )


# ---------- data_loader ----------

def test_load_crime_data_valid_csv(tmp_path, clean_df):
    """A valid CSV file should load into an identical dataframe."""
    path = tmp_path / "data.csv"
    clean_df.to_csv(path, index=False)
    loaded = load_crime_data(path)
    assert loaded.shape == clean_df.shape


def test_load_crime_data_missing_file(tmp_path):
    """A non-existent file should raise FileNotFoundError."""
    with pytest.raises(FileNotFoundError):
        load_crime_data(tmp_path / "does_not_exist.csv")


def test_load_crime_data_unsupported_format(tmp_path):
    """An unsupported file type should raise ValueError."""
    path = tmp_path / "data.txt"
    path.write_text("not a dataset")
    with pytest.raises(ValueError):
        load_crime_data(path)


def test_save_processed_data_creates_file(tmp_path, clean_df):
    """Saving should create the output folder and the CSV file."""
    out = tmp_path / "new_folder" / "out.csv"
    save_processed_data(clean_df, out)
    assert out.exists()


# ---------- analyzer ----------

def test_compute_summary_statistics_values(clean_df):
    """Mean, median and max should match hand-calculated values."""
    summary = compute_summary_statistics(clean_df, ["Cases_Reported"])
    assert summary.loc["Cases_Reported", "Mean"] == 125.0
    assert summary.loc["Cases_Reported", "Median"] == 125.0
    assert summary.loc["Cases_Reported", "Max"] == 200


def test_compute_summary_statistics_no_numeric_columns():
    """A dataframe with no numeric columns should raise ValueError."""
    df = pd.DataFrame({"State": ["Delhi", "Kerala"]})
    with pytest.raises(ValueError):
        compute_summary_statistics(df)


def test_frequency_distribution_counts(clean_df):
    """Theft appears 3 times and Assault once."""
    counts = frequency_distribution(clean_df, "Crime_Type")
    assert counts["Theft"] == 3
    assert counts["Assault"] == 1


def test_frequency_distribution_invalid_column(clean_df):
    """An unknown column name should raise ValueError."""
    with pytest.raises(ValueError):
        frequency_distribution(clean_df, "Not_A_Column")


def test_top_crime_types_and_yearly_trend(clean_df):
    """Totals per crime type and per year should be correct."""
    top = top_crime_types(clean_df, n=1)
    assert top.index[0] == "Theft"
    assert top.iloc[0] == 450
    trend = yearly_trend(clean_df)
    assert trend[2020] == 300
    assert trend[2021] == 200
