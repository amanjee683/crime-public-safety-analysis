"""
Main entry point for the Crime and Public Safety Data Analysis application.

Usage
-----
python -m src.main
# or
python src/main.py
"""

from pathlib import Path
import sys

# Ensure the package root is on the path when run as a script
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.data_loader import load_crime_data, save_processed_data
from src.preprocessor import preprocess_pipeline, identify_missing_values
from src.analyzer import (
    compute_summary_statistics,
    frequency_distribution,
    top_crime_types,
    yearly_trend,
    group_statistics,
)
from src.visualizer import generate_all_visualizations


def run_analysis(
    input_path: str = "data/crime_public_safety.csv",
    output_dir: str = "output",
) -> None:
    """
    Execute the full analysis pipeline:
    load → preprocess → analyse → visualise → save.

    Parameters
    ----------
    input_path : str
        Path to the raw CSV/JSON dataset.
    output_dir : str
        Directory where processed data and plots will be written.
    """
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    print("\n" + "=" * 60)
    print("CRIME AND PUBLIC SAFETY DATA ANALYSIS")
    print("=" * 60)

    # 1. Load
    print("\n>>> Step 1: Loading data")
    df_raw = load_crime_data(input_path)

    print("\nMissing values before preprocessing:")
    print(identify_missing_values(df_raw))

    # 2. Preprocess
    print("\n>>> Step 2: Preprocessing")
    df = preprocess_pipeline(df_raw)

    # 3. Analysis
    print("\n>>> Step 3: Computing summary statistics")
    summary = compute_summary_statistics(
        df, numeric_cols=["Cases_Reported", "Victims", "Crime_Rate_per_100k"]
    )
    print("\nSummary Statistics:")
    print(summary)

    print("\nTop 5 Crime Types by total cases:")
    print(top_crime_types(df, n=5))

    print("\nYearly Trend (total cases):")
    print(yearly_trend(df))

    print("\nFrequency of Crime Types:")
    print(frequency_distribution(df, "Crime_Type"))

    print("\nCases by State (sum / mean):")
    print(group_statistics(df, group_by="State", value_col="Cases_Reported").head(10))

    # 4. Visualizations
    print("\n>>> Step 4: Generating visualizations")
    chart_paths = generate_all_visualizations(df, output_dir=output_path)

    # 5. Save processed data
    print("\n>>> Step 5: Saving processed dataset")
    processed_file = output_path / "processed_crime_data.csv"
    save_processed_data(df, processed_file)

    # Also save summary table
    summary.to_csv(output_path / "summary_statistics.csv")
    print(f"Summary statistics saved to {output_path / 'summary_statistics.csv'}")

    print("\n" + "=" * 60)
    print("ANALYSIS COMPLETE")
    print(f"Processed data and charts are in: {output_path.resolve()}")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    run_analysis()
