"""
Module for computing summary statistics on crime data.
"""

from typing import Dict, List, Optional, Union

import numpy as np
import pandas as pd


def compute_summary_statistics(
    df: pd.DataFrame,
    numeric_cols: Optional[List[str]] = None,
) -> pd.DataFrame:
    """
    Compute descriptive statistics (mean, median, std, min, max, count)
    for numeric columns.

    Parameters
    ----------
    df : pd.DataFrame
        Preprocessed dataframe.
    numeric_cols : list of str, optional
        Columns to analyse. If None, all numeric columns are used.

    Returns
    -------
    pd.DataFrame
        Summary statistics table.
    """
    if numeric_cols is None:
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()

    # Keep only existing columns
    numeric_cols = [c for c in numeric_cols if c in df.columns]

    if not numeric_cols:
        raise ValueError("No numeric columns available for summary statistics.")

    summary = df[numeric_cols].agg(
        ["count", "mean", "median", "std", "min", "max"]
    ).T.round(2)

    summary.columns = ["Count", "Mean", "Median", "Std Dev", "Min", "Max"]
    return summary


def frequency_distribution(
    df: pd.DataFrame,
    column: str,
    top_n: Optional[int] = None,
) -> pd.Series:
    """
    Compute frequency distribution (value counts) for a categorical column.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.
    column : str
        Column name.
    top_n : int, optional
        Return only the top N most frequent values.

    Returns
    -------
    pd.Series
        Value counts sorted descending.
    """
    if column not in df.columns:
        raise ValueError(f"Column '{column}' not found in dataframe.")

    counts = df[column].value_counts()
    if top_n is not None:
        counts = counts.head(top_n)
    return counts


def group_statistics(
    df: pd.DataFrame,
    group_by: Union[str, List[str]],
    value_col: str = "Cases_Reported",
    agg_funcs: Optional[List[str]] = None,
) -> pd.DataFrame:
    """
    Compute aggregated statistics grouped by one or more columns.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.
    group_by : str or list of str
        Column(s) to group by.
    value_col : str
        Numeric column to aggregate.
    agg_funcs : list of str, optional
        Aggregation functions. Default: ['sum', 'mean', 'median', 'count'].

    Returns
    -------
    pd.DataFrame
        Grouped statistics.
    """
    if agg_funcs is None:
        agg_funcs = ["sum", "mean", "median", "count"]

    if value_col not in df.columns:
        raise ValueError(f"Value column '{value_col}' not found.")

    result = df.groupby(group_by)[value_col].agg(agg_funcs).round(2)
    return result


def top_crime_types(
    df: pd.DataFrame,
    n: int = 5,
    value_col: str = "Cases_Reported",
) -> pd.Series:
    """
    Return the top N crime types by total cases.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.
    n : int
        Number of top crime types.
    value_col : str
        Column containing case counts.

    Returns
    -------
    pd.Series
        Top crime types and their total cases.
    """
    return (
        df.groupby("Crime_Type")[value_col]
        .sum()
        .sort_values(ascending=False)
        .head(n)
    )


def yearly_trend(
    df: pd.DataFrame,
    value_col: str = "Cases_Reported",
) -> pd.Series:
    """
    Compute total cases per year.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.
    value_col : str
        Column to sum.

    Returns
    -------
    pd.Series
        Yearly totals indexed by Year.
    """
    return df.groupby("Year")[value_col].sum().sort_index()
