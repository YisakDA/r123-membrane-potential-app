# R123 Membrane Potential Converter

A web application that converts Rhodamine-123 (R123) fluorescence intensity
measurements into calculated mitochondrial membrane potential (ΔΨm), using
the intensity model described in Huang et al., *Annals of Biomedical
Engineering* 35.7 (2007): 1276-1285.

Developed by the MCW Computational Biology Laboratory, Medical College
of Wisconsin.

## What it does

1. Upload an Excel file containing R123 fluorescence intensity data.
2. The app automatically detects and validates the time/intensity data.
3. Runs the Huang et al. membrane-potential conversion model - a
   constrained nonlinear optimization solved independently for each
   time point.
4. View results as an interactive plot and table.
5. Download results as Excel (multi-sheet) or CSV.

This is a Python/Streamlit reimplementation of the lab's original MATLAB
scripts (`Driver.m` / `r2fi.m`), preserving the original equations,
constants, and bounds exactly (see `Reference/` for the original MATLAB
source).

## Input format

- Excel workbook (`.xlsx`)
- Uses the **first sheet** of the workbook
- Uses only the **first two columns**: Time (seconds) and normalized
  R123 intensity
- The app automatically detects where numeric data begins/ends, so
  stray header/metadata rows at the top of the sheet do not need to be
  manually removed

See the in-app **Documentation** page for full details on validation
rules, output columns, and limitations.

## Running locally

Requires Python 3.9-3.13.

```powershell
# Clone the repository
git clone https://github.com/MCWComputationalBiologyLab/<repo-name>.git
cd <repo-name>

# Create and activate a virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install dependencies
python -m pip install -r requirements.txt

# Run the app
python -m streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`.

## Running tests

```powershell
python -m pip install pytest
python -m pytest tests/ -v
```

## Project structure