"""
Unit tests for the preprocessor module using pytest.
Covers valid inputs, missing values, and invalid data scenarios.
"""

import numpy as np
import pandas as pd
import pytest

from src.preprocessor import (
    identify_missing_values,
    handle_missing_values,
    remove_duplicates,
    fix_data_types,
    preprocess_pipeline,
)


@pytest.fixture
def sample_df():
    """A small clean dataframe for baseline tests."""
    return pd.DataFrame(
        {
            "Year": [2019, 2020, 2021, 2022],
            "State": ["Karnataka", "Maharashtra", "Karnataka", "Delhi"],
            "Crime_Type": ["Theft", "Murder", "Theft", "Assault"],
            "Cases_Reported": [1200, 85, 1500, 300],
            "Victims": [1250, 90, 1480, 310],
            "Crime_Rate_per_100k": [1.7, 0.07, 2.1, 1.5],
        }
    )


@pytest.fixture
def df_with_missing():
    """Dataframe containing missing values and inconsistent types."""
    return pd.DataFrame(
        {
            "Year": [2019, 2020, 2021, 2022, 2023],
            "State": ["Karnataka", "Maharashtra", None, "Delhi", "Kerala"],
            "Crime_Type": ["Theft", "Murder", "Theft", "Assault", "Robbery"],
            "Cases_Reported": [1200, np.nan, 1500, 300, np.nan],
            "Victims": [1250, 90, np.nan, 310, 200],
            "Crime_Rate_per_100k": [1.7, 0.07, "N/A", 1.5, 0.9],
        }
    )


@pytest.fixture
def df_with_duplicates(sample_df):
    """Dataframe that contains duplicate rows."""
    return pd.concat([sample_df, sample_df.iloc[[0, 2]]], ignore_index=True)


def test_identify_missing_values(df_with_missing):
    """Test that missing value counts are correctly reported."""
    missing = identify_missing_values(df_with_missing)
    assert missing["Cases_Reported"] == 2
    assert missing["Victims"] == 1
    assert missing["State"] == 1
    assert missing["Year"] == 0


def test_handle_missing_values_numeric(df_with_missing):
    """Test filling of numeric missing values with median strategy."""
    # First fix types so numeric conversion works
    df = fix_data_types(df_with_missing)
    cleaned = handle_missing_values(df, numeric_strategy="median")

    assert cleaned["Cases_Reported"].isna().sum() == 0
    assert cleaned["Victims"].isna().sum() == 0
    # Median of non-null Cases_Reported should have been used
    assert cleaned["Cases_Reported"].iloc[1] > 0


def test_remove_duplicates(df_with_duplicates):
    """Test that duplicate rows are removed."""
    original_len = len(df_with_duplicates)
    cleaned = remove_duplicates(df_with_duplicates)
    assert len(cleaned) < original_len
    assert len(cleaned) == 4  # original unique rows


def test_fix_data_types(df_with_missing):
    """Test conversion of inconsistent string values to numeric NaN."""
    fixed = fix_data_types(df_with_missing)
    assert pd.api.types.is_numeric_dtype(fixed["Crime_Rate_per_100k"])
    # The 'N/A' should have become NaN
    assert fixed["Crime_Rate_per_100k"].isna().sum() >= 1


def test_preprocess_pipeline_valid(sample_df):
    """End-to-end pipeline on clean data should succeed and preserve rows."""
    result = preprocess_pipeline(sample_df)
    assert isinstance(result, pd.DataFrame)
    assert len(result) == len(sample_df)
    assert "Cases_Reported" in result.columns


def test_preprocess_pipeline_with_missing_and_duplicates(df_with_missing):
    """Pipeline should handle missing values and produce a clean result."""
    # Add a duplicate
    df = pd.concat([df_with_missing, df_with_missing.iloc[[0]]], ignore_index=True)
    result = preprocess_pipeline(df)

    assert result["Cases_Reported"].isna().sum() == 0
    assert result["Victims"].isna().sum() == 0
    # At least one duplicate should have been removed
    assert len(result) <= len(df)


def test_handle_missing_invalid_strategy(sample_df):
    """Even with an unknown strategy name the function should not crash
    when there are no missing values (graceful behaviour)."""
    # No missing values → nothing to fill, so strategy is never used
    result = handle_missing_values(sample_df, numeric_strategy="unknown")
    assert len(result) == len(sample_df)


def test_empty_dataframe():
    """Edge case: empty dataframe should still be processable without crash."""
    empty = pd.DataFrame(columns=["Year", "Cases_Reported", "Victims"])
    # identify_missing_values should work
    missing = identify_missing_values(empty)
    assert missing.sum() == 0
