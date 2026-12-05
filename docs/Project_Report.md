# Crime and Public Safety Data Analysis
## Project Report (Software Development Life Cycle & Implementation)

**Topic**: Crime and Public Safety Data Analysis  
**Tools**: Python, NumPy, pandas, Matplotlib, Seaborn, pytest  
**Dataset**: Simulated crime statistics (inspired by NCRB patterns) for Indian states, 2018–2024  

---

## 1. Problem Statement, Objectives and Scope

### Problem Statement
Public safety agencies and researchers need reliable tools to clean, analyse and visualise crime statistics. Raw open data often contains missing values, inconsistent types and duplicates. A modular, tested application that follows good software-engineering practice can turn such data into actionable insights while remaining reproducible and maintainable.

### Objectives
1. Design and implement a complete data-analysis application following the five SDLC stages.
2. Load crime data from CSV, clean it robustly, compute summary statistics and produce meaningful visualisations.
3. Organise the code into reusable modules with clear interfaces and PEP-8 compliance.
4. Validate critical functions with unit tests (pytest).
5. Demonstrate version-control practices and produce full documentation so that any user can reproduce the results.

### Scope
- **In scope**: Loading CSV/JSON, preprocessing (missing values, duplicates, type coercion), descriptive statistics, at least three Matplotlib charts, modular design, unit testing, Git workflow, README and Jupyter demonstration.
- **Out of scope**: Real-time data feeds, machine-learning forecasting, geospatial mapping beyond a simple heatmap, interactive web dashboards, official NCRB data acquisition pipelines.

---

## 2. Functional and Non-Functional Requirements

### Functional Requirements
| ID | Requirement |
|----|-------------|
| FR1 | System shall read a crime dataset from CSV (or JSON). |
| FR2 | System shall detect and handle missing values using median/mode imputation. |
| FR3 | System shall identify and remove duplicate records. |
| FR4 | System shall coerce inconsistent data types (e.g. “N/A” → NaN → numeric). |
| FR5 | System shall compute mean, median, standard deviation, min, max and frequency distributions. |
| FR6 | System shall generate at least three meaningful charts and save them to disk. |
| FR7 | System shall persist the cleaned dataset and summary tables. |
| FR8 | Critical functions shall be covered by automated unit tests. |

### Non-Functional Requirements
| ID | Requirement |
|----|-------------|
| NFR1 | Code shall follow PEP 8 style guidelines. |
| NFR2 | Modules shall be loosely coupled and independently testable. |
| NFR3 | Application shall run on Python 3.10+ with a virtual environment. |
| NFR4 | Results shall be fully reproducible given the same input file and seed. |
| NFR5 | Documentation (README, docstrings, notebook) shall allow a new user to set up and run the project in under 15 minutes. |

---

## 3. Application of the Five SDLC Stages

### 3.1 Requirements
Stakeholder needs were captured from the assignment brief: clean data, statistics, visualisations, modularity, testing and documentation. Functional and non-functional requirements were listed (see Section 2). Acceptance criteria include successful execution of `python -m src.main`, all pytest tests passing, and generation of charts + cleaned CSV.

### 3.2 Design
- **Architecture**: Layered modular design – Data Loader → Preprocessor → Analyzer → Visualizer, orchestrated by a thin `main` entry point.
- **Data flow**: Raw CSV → cleaned DataFrame → statistics tables + PNG charts → `output/` directory.
- **Key design decisions**: 
  - Pure functions where possible (easier testing).
  - Explicit error handling for missing files and unsupported formats.
  - Configuration via function parameters rather than hard-coded paths.

### 3.3 Implementation
Python packages under `src/`:
- `data_loader.py` – load/save
- `preprocessor.py` – cleaning pipeline
- `analyzer.py` – statistics
- `visualizer.py` – Matplotlib/Seaborn charts
- `main.py` – orchestration

Libraries: NumPy, pandas, Matplotlib, Seaborn. Code follows PEP 8 (meaningful names, docstrings, type hints where helpful).

### 3.4 Testing
Eight unit tests written with pytest cover:
- Missing-value detection and imputation
- Duplicate removal
- Data-type coercion of invalid strings
- Full pipeline on clean and dirty data
- Edge cases (empty DataFrame)

All tests pass (`pytest tests/ -v`).

### 3.5 Deployment
The application is deployed as a pure Python package that runs locally. Users create a virtual environment, install `requirements.txt`, and execute `python -m src.main`. Outputs appear in the `output/` folder. The same workflow works on Windows, macOS and Linux.

---

## 4. System Architecture / Workflow

```
┌─────────────────┐
│  CSV / JSON     │
│  (raw data)     │
└────────┬────────┘
         │ load_crime_data()
         ▼
┌─────────────────┐
│  Data Loader    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Preprocessor   │  fix types → drop duplicates → impute missing
└────────┬────────┘
         │
         ├──────────────────┐
         ▼                  ▼
┌─────────────────┐  ┌─────────────────┐
│   Analyzer      │  │   Visualizer    │
│  (statistics)   │  │  (4 charts)     │
└────────┬────────┘  └────────┬────────┘
         │                    │
         ▼                    ▼
┌─────────────────┐  ┌─────────────────┐
│ summary CSVs    │  │ PNG files       │
│ processed CSV   │  │ in output/      │
└─────────────────┘  └─────────────────┘
```

Major components communicate only through pandas DataFrames, keeping coupling low.

---

## 5. Technical Specifications

| Aspect                    | Specification                                      |
|---------------------------|----------------------------------------------------|
| Language                  | Python 3.10+                                       |
| Core libraries            | NumPy, pandas, Matplotlib, Seaborn                 |
| Testing framework         | pytest                                             |
| Input format              | CSV (JSON also supported)                          |
| Expected outputs          | Cleaned CSV, summary statistics CSV, 4 PNG charts  |
| Coding standard           | PEP 8                                              |
| Version control           | Git + GitHub (main + feature branches)             |
| Documentation             | README.md, docstrings, Jupyter notebook            |

---

## 6. Results Summary

After running the pipeline on the simulated dataset (1 058 rows → 1 050 after cleaning):

- **Top crime types by volume**: Theft, Cheating, Burglary, Crime Against Women, Assault.
- **Yearly totals** remain relatively stable across 2018–2024 (range ≈ 352 k – 388 k cases in the simulation).
- **State ranking** (absolute cases) is dominated by larger states such as Maharashtra, Bihar and Uttar Pradesh, as expected from population size.
- All four visualisations were successfully generated and saved under `output/`.

---

## 7. How Modular Programming, Testing and Version Control Were Incorporated

- **Modular programming**: Each responsibility lives in its own module with a clear public API and docstrings. The main script only wires the modules together.
- **Testing**: Eight pytest cases exercise both happy-path and failure-mode behaviour. Continuous local execution of `pytest` gives immediate feedback.
- **Version control**: The repository is intended to contain at least five meaningful commits (dataset, loader, preprocessor, analyzer+visualizer, tests+docs). A development branch (e.g. `feature/preprocessing`) can be created, worked on, and merged into `main` via a pull request or fast-forward merge.

---

## 8. Limitation and Future Improvement

**Limitation**  
The current dataset is simulated. While useful for demonstrating the engineering pipeline, it cannot support real policy conclusions. Aggregate state-level data also hides important intra-state variation.

**Future Improvement**  
Replace the simulated file with real open-government tables (NCRB annual publications or city open-data portals), add district-level geospatial analysis, and optionally expose the cleaned data through a lightweight Streamlit dashboard.

---

## 9. Data Ethics Considerations

- The supplied dataset contains no personally identifiable information.
- Simulated data is clearly labelled as such; users must not treat the numbers as official statistics.
- When real crime data are used, licensing terms of the publisher (NCRB, city portals, etc.) must be respected and under-reporting bias acknowledged.
- Results should never be used for operational decisions without independent validation against authoritative sources.

---

## 10. Conclusion

The project successfully delivers a complete, modular, tested and documented crime-data analysis application that satisfies all stated requirements of the assignment. The same structure can be reused for any tabular public-safety or social dataset simply by swapping the input file and adjusting a few column names.
