"""
Module for generating visualizations of crime and public safety data.
"""

from pathlib import Path
from typing import Optional, Union

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Set a clean style
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams["figure.figsize"] = (10, 6)
plt.rcParams["axes.titlesize"] = 14
plt.rcParams["axes.labelsize"] = 12


def plot_top_crime_types(
    df: pd.DataFrame,
    output_dir: Union[str, Path],
    n: int = 8,
    value_col: str = "Cases_Reported",
) -> Path:
    """
    Horizontal bar chart of the top N crime types by total cases.

    Parameters
    ----------
    df : pd.DataFrame
        Preprocessed dataframe.
    output_dir : str or Path
        Directory to save the figure.
    n : int
        Number of top crime types.
    value_col : str
        Column containing case counts.

    Returns
    -------
    Path
        Path to the saved figure.
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    top = (
        df.groupby("Crime_Type")[value_col]
        .sum()
        .sort_values(ascending=True)
        .tail(n)
    )

    fig, ax = plt.subplots(figsize=(10, 6))
    top.plot(kind="barh", ax=ax, color="steelblue")
    ax.set_title(f"Top {n} Crime Types by Total Cases Reported")
    ax.set_xlabel("Total Cases Reported")
    ax.set_ylabel("Crime Type")
    plt.tight_layout()

    save_path = output_dir / "top_crime_types.png"
    fig.savefig(save_path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {save_path}")
    return save_path


def plot_yearly_trend(
    df: pd.DataFrame,
    output_dir: Union[str, Path],
    value_col: str = "Cases_Reported",
) -> Path:
    """
    Line chart showing total cases over years.

    Parameters
    ----------
    df : pd.DataFrame
        Preprocessed dataframe.
    output_dir : str or Path
        Directory to save the figure.
    value_col : str
        Column containing case counts.

    Returns
    -------
    Path
        Path to the saved figure.
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    yearly = df.groupby("Year")[value_col].sum().sort_index()

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(yearly.index, yearly.values, marker="o", linewidth=2, color="darkred")
    ax.set_title("Yearly Trend of Total Cases Reported")
    ax.set_xlabel("Year")
    ax.set_ylabel("Total Cases Reported")
    ax.set_xticks(yearly.index)
    ax.grid(True, alpha=0.3)
    plt.tight_layout()

    save_path = output_dir / "yearly_trend.png"
    fig.savefig(save_path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {save_path}")
    return save_path


def plot_state_comparison(
    df: pd.DataFrame,
    output_dir: Union[str, Path],
    value_col: str = "Cases_Reported",
    top_n: int = 10,
) -> Path:
    """
    Bar chart comparing total cases across top states.

    Parameters
    ----------
    df : pd.DataFrame
        Preprocessed dataframe.
    output_dir : str or Path
        Directory to save the figure.
    value_col : str
        Column containing case counts.
    top_n : int
        Number of top states to show.

    Returns
    -------
    Path
        Path to the saved figure.
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    state_totals = (
        df.groupby("State")[value_col]
        .sum()
        .sort_values(ascending=False)
        .head(top_n)
    )

    fig, ax = plt.subplots(figsize=(12, 6))
    state_totals.plot(kind="bar", ax=ax, color="teal")
    ax.set_title(f"Top {top_n} States by Total Cases Reported")
    ax.set_xlabel("State")
    ax.set_ylabel("Total Cases Reported")
    ax.tick_params(axis="x", rotation=45)
    plt.tight_layout()

    save_path = output_dir / "state_comparison.png"
    fig.savefig(save_path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {save_path}")
    return save_path


def plot_crime_heatmap(
    df: pd.DataFrame,
    output_dir: Union[str, Path],
    value_col: str = "Cases_Reported",
) -> Path:
    """
    Heatmap of average cases by State vs Crime Type (optional 4th chart).

    Parameters
    ----------
    df : pd.DataFrame
        Preprocessed dataframe.
    output_dir : str or Path
        Directory to save the figure.
    value_col : str
        Column containing case counts.

    Returns
    -------
    Path
        Path to the saved figure.
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    pivot = df.pivot_table(
        values=value_col,
        index="State",
        columns="Crime_Type",
        aggfunc="mean",
    )

    fig, ax = plt.subplots(figsize=(14, 10))
    sns.heatmap(
        pivot,
        annot=False,
        cmap="YlOrRd",
        ax=ax,
        cbar_kws={"label": "Average Cases"},
    )
    ax.set_title("Average Cases by State and Crime Type")
    plt.tight_layout()

    save_path = output_dir / "crime_heatmap.png"
    fig.savefig(save_path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {save_path}")
    return save_path


def generate_all_visualizations(
    df: pd.DataFrame,
    output_dir: Union[str, Path] = "output",
) -> dict:
    """
    Generate all required visualizations and return their paths.

    Parameters
    ----------
    df : pd.DataFrame
        Preprocessed dataframe.
    output_dir : str or Path
        Directory to save figures.

    Returns
    -------
    dict
        Mapping of chart name → saved Path.
    """
    output_dir = Path(output_dir)
    paths = {
        "top_crime_types": plot_top_crime_types(df, output_dir),
        "yearly_trend": plot_yearly_trend(df, output_dir),
        "state_comparison": plot_state_comparison(df, output_dir),
        "crime_heatmap": plot_crime_heatmap(df, output_dir),
    }
    return paths
