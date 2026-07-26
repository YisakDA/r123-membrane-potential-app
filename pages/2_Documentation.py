"""
pages/2_Documentation.py

Documentation page: explains the tool's purpose, input requirements,
output format, validation rules, limitations, and troubleshooting.
"""

import streamlit as st

from src.theme import apply_theme

st.set_page_config(page_title="Documentation", page_icon="📖", layout="wide")

apply_theme()

st.title("Documentation")

st.markdown(
    """
    ## Purpose

    This tool converts measured Rhodamine-123 (R123) fluorescence intensity
    into calculated mitochondrial membrane potential (ΔΨm, in mV), using the
    intensity model described in Huang et al., *Ann Biomed Eng.* 2007;
    35(7):1276-1285 (heart-tissue-fit parameters). For each measured intensity
    value, the model solves a constrained nonlinear optimization problem for
    the dye concentration outside the mitochondria and the membrane potential
    that best reproduce that measurement.

    This is a direct translation of the lab's original MATLAB implementation
    (`Driver.m` / `r2fi.m`) - the equations, constants, and bounds are
    preserved exactly from that source.

    ---

    ## Required Input Format

    - **File type:** Excel workbook (`.xlsx`)
    - **Sheet used:** the **first sheet** in the workbook (by position),
      regardless of its name
    - **Columns used:** only the **first two columns** (A and B) of that
      sheet - any additional columns are ignored
    - **Column meaning:**
        - Column A → **Time**, in **seconds**
        - Column B → **R123 Intensity** (normalized, dimensionless -
          typically in the range of roughly 0.5-1.1 for a healthy trace)

    **A note on header rows:** raw data files from this lab typically have
    a few rows of stray metadata and a text header (e.g., "X, Y, X, Y")
    before the real numeric data begins. The app automatically detects
    where the real numeric data starts and ends in columns A/B - you do
    **not** need to manually delete these rows before uploading.

    ---

    ## Data Validation Rules

    Before analysis can run, the app checks the uploaded data for:

    - **Missing values** (blocking) - any blank or non-numeric cell in
      the detected Time/Intensity range will prevent analysis from running.
    - **Infinite values** (blocking) - same as above.
    - **Fewer than 2 data points** (blocking).
    - **Duplicated Time values** (warning only - analysis can still proceed).
    - **Non-monotonic (out-of-order) Time values** (warning only - analysis
      can still proceed).

    The app never silently deletes, modifies, or excludes any data - if a
    problem is found, it is reported to you directly so you can decide how
    to proceed (e.g., by fixing the source file and re-uploading).

    ---

    ## Output Columns

    After running the analysis, the results table and downloadable files
    contain:

    | Column | Description | Units |
    |---|---|---|
    | `Time` | Original time values from the uploaded file | seconds |
    | `Intensity` | Original normalized R123 intensity from the uploaded file | dimensionless |
    | `Membrane_Potential_mV` | Calculated mitochondrial membrane potential | millivolts (mV) |

    The downloadable Excel workbook additionally includes:
    - **Original Input** sheet - the raw Time/Intensity data as extracted
      from your upload, before analysis.
    - **Metadata** sheet - processing date/time, input filename, source
      sheet used, number of rows processed, and any validation warnings.

    ---

    ## Analysis Workflow

    1. Upload an `.xlsx` file on the **Analysis** page.
    2. The app automatically detects and extracts the Time/Intensity data.
    3. Validation results are shown (errors block analysis; warnings do not).
    4. Review the data preview table and the initial intensity-vs-time plot.
    5. Click **"Run Membrane-Potential Analysis"**. This runs a separate
       optimization for every data point, so larger files take
       proportionally longer (roughly 500 points may take up to a couple
       of minutes).
    6. Review the results table and the membrane-potential-vs-time plot.
    7. Download results as Excel (`.xlsx`, multi-sheet) or CSV.

    ---

    ## Limitations

    - **Scientific model verification:** the Python implementation has been
      verified function-by-function against the original MATLAB source code
      (identical formulas, constants, and bounds), and produces output in
      the physically expected range (roughly 100-200 mV, consistent with
      the original MATLAB script's own plotting range). However, a formal
      point-by-point numeric comparison against actual MATLAB-generated
      output for this dataset has not yet been performed and documented.
    - **Sheet/column assumptions:** only the first sheet and first two
      columns of the uploaded workbook are used. If your data is organized
      differently, results will be incorrect - check the Data Preview
      table carefully after upload.
    - **Per-point optimization:** each data point is solved independently;
      the model does not enforce any smoothness or relationship between
      consecutive time points.
    - **Heart-tissue-fit parameters:** the intensity-model constants
      (`k0, k1, k2, k3`) are fit specifically for heart tissue per
      Huang et al. 2007. Applying this tool to data from other tissue
      types may not be scientifically appropriate.

    ---

    ## Troubleshooting

    - **"Could not find any numeric Time/Intensity data"** - the app
      couldn't locate two numeric columns in the first sheet. Check that
      your file's first sheet has time and intensity values in columns A
      and B somewhere in the sheet.
    - **Analysis takes a long time / seems stuck** - this is expected for
      larger files; watch the progress bar, which updates every 10 points.
    - **Missing/infinite value errors** - open the source Excel file and
      check the relevant rows in columns A/B for blank cells, text, or
      formula errors (like `#DIV/0!`).
    - **Results look physically implausible** (e.g., pinned at 0 or 250 mV
      for many points) - this may indicate the optimizer is struggling to
      fit that particular intensity value; consider double-checking the
      corresponding raw intensity values in your source file.

    ---

    ## Example Usage

    A typical file: an Excel workbook exported from your data-acquisition
    software, with time (seconds) in column A and normalized R123 intensity
    in column B, starting a few rows down after some header/metadata rows.
    No preprocessing needed - just upload it directly on the Analysis page.
    """
)