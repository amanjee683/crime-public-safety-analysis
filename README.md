# Crime and Public Safety Data Analysis

A modular Python application that loads, cleans, analyses and visualises crime and public-safety statistics. Built as a complete academic project covering the Software Development Life Cycle (SDLC), modular design, unit testing, version control and documentation.

## Project Objectives

- Demonstrate the full SDLC (requirements → design → implementation → testing → deployment).
- Perform robust data preprocessing (missing values, duplicates, inconsistent types).
- Compute meaningful summary statistics and generate insightful visualisations.
- Follow clean modular programming practices and PEP 8.
- Provide reproducible results via a well-documented repository.

## Features

- **Data Input**: Reads CSV (or JSON) crime datasets.
- **Preprocessing**: Detects and handles missing values, removes duplicates, coerces data types.
- **Analysis**: Mean, median, standard deviation, min/max, frequency distributions, group-by statistics, yearly trends.
- **Visualisation**: At least three charts (top crime types, yearly trend, state comparison) plus an optional heatmap, all saved as PNG files.
- **Modular Design**: Separate modules for loading, preprocessing, analysis and visualisation.
- **Unit Testing**: Comprehensive pytest suite covering valid, missing and invalid data cases.
- **Reproducibility**: `requirements.txt`, virtual-environment instructions and a Jupyter notebook demonstration.

## Dataset

The included dataset (`data/crime_public_safety.csv`) is a **simulated** dataset constructed to reflect realistic patterns observed in public NCRB-style statistics for Indian states (2018–2024). It contains intentional missing values and a few duplicate rows so that the preprocessing pipeline can be demonstrated.

**Columns**
- `Year`
- `State`
- `Crime_Type`
- `Cases_Reported`
- `Victims`
- `Crime_Rate_per_100k`
- `Source`

**Important**: This is simulated data for educational purposes only. It is **not** official NCRB data. Always consult official sources (ncrb.gov.in) for real policy or research work.

## Project Structure

```
crime_public_safety_analysis/
├── data/
│   └── crime_public_safety.csv          # Raw dataset
├── src/
│   ├── __init__.py
│   ├── data_loader.py                   # Load / save functions
│   ├── preprocessor.py                  # Cleaning pipeline
│   ├── analyzer.py                      # Statistics
│   ├── visualizer.py                    # Matplotlib / Seaborn charts
│   └── main.py                          # Entry point
├── tests/
│   ├── test_preprocessor.py             # pytest unit tests (preprocessing)
│   └── test_analyzer_loader.py          # pytest unit tests (loader + analyzer)
├── notebooks/
│   └── crime_analysis_demo.ipynb        # Interactive demonstration
├── output/                              # Generated after running the app
│   ├── processed_crime_data.csv
│   ├── summary_statistics.csv
│   ├── top_crime_types.png
│   ├── yearly_trend.png
│   ├── state_comparison.png
│   └── crime_heatmap.png
├── docs/                                # Design document / report
├── pytest.ini
├── requirements.txt
└── README.md
```

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/amanjee683/crime-public-safety-analysis.git
cd crime-public-safety-analysis
```

### 2. Create and activate a virtual environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

From the project root:

```bash
python -m src.main
```

or

```bash
python src/main.py
```

This will:
1. Load the raw CSV
2. Run the full preprocessing pipeline
3. Print summary statistics and key insights
4. Generate and save four visualisations in `output/`
5. Save the cleaned dataset and summary table

## Running the Unit Tests

```bash
pytest -v
```

Expected result: **17 tests passed**, covering:
- Missing-value detection and imputation
- Duplicate removal
- Data-type coercion
- Full pipeline on clean and dirty data
- Dataset loading (valid file, missing file, unsupported format)
- Summary statistics, frequency distributions and invalid-column errors

## Jupyter Notebook

Open and run the demonstration notebook:

```bash
jupyter notebook notebooks/crime_analysis_demo.ipynb
```

The notebook walks through loading, cleaning, analysis, visualisation and interpretation of results.

## Data Ethics Considerations

- **Privacy**: The dataset is fully simulated / aggregated. No individual-level or personally identifiable information is present.
- **Licensing**: Simulated data is provided for educational use. When using real open-government datasets always respect the licence terms of the original publisher (NCRB, city open-data portals, etc.).
- **Responsible Use**: Crime statistics can be sensitive. Avoid drawing causal conclusions from correlational data. Be transparent about data limitations (under-reporting, classification changes, simulation). Do not use the outputs for operational policing decisions without proper validation against official sources.
- **Bias Awareness**: Simulated data inherits the distributional assumptions of its generation process. Real-world crime data often suffers from reporting bias across regions and demographic groups.

## Technical Specifications

| Item                    | Choice                          |
|-------------------------|---------------------------------|
| Language                | Python 3.10+                    |
| Core libraries          | NumPy, pandas, Matplotlib, Seaborn |
| Testing                 | pytest                          |
| Packaging / modules     | Standard Python packages        |
| Input format            | CSV (JSON also supported)       |
| Output                  | Cleaned CSV + PNG charts + summary tables |

## Author / Student Information

- Name: Aman
- Roll No: 4
- Topic: Crime and Public Safety Data Analysis
- Assignment: Software Development for Data Science (Crime and Public Safety)
- GitHub: https://github.com/amanjee683/crime-public-safety-analysis

## Licence

This project is released for academic purposes. Feel free to adapt the code structure for your own datasets.