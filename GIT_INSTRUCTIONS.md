# Git / GitHub Instructions for This Project

## 1. Create the repository on GitHub
1. Go to github.com → New repository
2. Name it e.g. `crime-public-safety-analysis`
3. Do **not** initialise with README (we already have one)
4. Create the repository

## 2. Local setup and first commits

```bash
cd crime_public_safety_analysis

git init
git add .
git commit -m "Initial commit: project structure, requirements and README"

git add data/crime_public_safety.csv
git commit -m "Add simulated crime dataset (NCRB-inspired, 2018-2024)"

git add src/data_loader.py src/preprocessor.py
git commit -m "Implement data loading and preprocessing modules"

git add src/analyzer.py src/visualizer.py src/main.py
git commit -m "Add analysis, visualisation modules and main entry point"

git add tests/ notebooks/ docs/
git commit -m "Add unit tests, Jupyter notebook and project report"
```

## 3. Development branch example

```bash
git checkout -b feature/improve-visuals
# make some changes to visualizer.py
git add src/visualizer.py
git commit -m "Improve chart styling and add heatmap"
git checkout main
git merge feature/improve-visuals
```

## 4. Push to GitHub

```bash
git remote add origin https://github.com/<your-username>/crime-public-safety-analysis.git
git branch -M main
git push -u origin main
```

## 5. Virtual environment (for any user cloning the repo)

```bash
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
pip install -r requirements.txt
python -m src.main
pytest tests/ -v
```
