"""
src/data_loader.py

Reads an uploaded Excel file and extracts a clean (Time, Intensity) table
from the first two columns of the first sheet.

Background: the lab's raw data files have a messy few-row preamble
(stray metadata values, a text header row like "X, Y, X, Y") before the
actual numeric time/intensity data begins. This module dynamically finds
where the real numeric data starts and ends, rather than assuming a fixed
row number - so it works across files with slightly different preambles.
"""

from dataclasses import dataclass
from typing import Optional

import pandas as pd


@dataclass
class LoadResult:
    """Container for the outcome of loading an uploaded file."""
    success: bool
    data: Optional[pd.DataFrame]  # columns: 'Time', 'Intensity'
    sheet_name: Optional[str]
    data_start_row: Optional[int]  # 0-indexed row in the raw sheet where data begins
    data_end_row: Optional[int]    # 0-indexed row in the raw sheet where data ends (inclusive)
    message: str


def _is_numeric(value) -> bool:
    """Return True if value can be cleanly interpreted as a finite number."""
    if value is None:
        return False
    try:
        f = float(value)
    except (TypeError, ValueError):
        return False
    return pd.notna(f) and f not in (float("inf"), float("-inf"))


def _find_numeric_data_block(raw: pd.DataFrame) -> tuple[Optional[int], Optional[int]]:
    """
    Scan the first two columns of `raw` (a header-less DataFrame) to find
    the first row where both columns are numeric, and the last row before
    the numeric block ends (allowing single stray blank/text rows to be
    treated as the true end, not a gap).

    Returns (start_row, end_row) as 0-indexed row positions into `raw`,
    or (None, None) if no numeric block is found.
    """
    n_rows = len(raw)
    col_a = raw.iloc[:, 0]
    col_b = raw.iloc[:, 1]

    start_row = None
    for i in range(n_rows):
        if _is_numeric(col_a.iloc[i]) and _is_numeric(col_b.iloc[i]):
            start_row = i
            break

    if start_row is None:
        return None, None

    end_row = start_row
    i = start_row
    while i < n_rows:
        if _is_numeric(col_a.iloc[i]) and _is_numeric(col_b.iloc[i]):
            end_row = i
            i += 1
        else:
            # Stop at the first row that breaks the numeric run.
            break

    return start_row, end_row


def load_time_intensity_data(uploaded_file) -> LoadResult:
    """
    Load an uploaded Excel file and extract (Time, Intensity) from the
    first two columns of its first sheet.

    Parameters
    ----------
    uploaded_file : file-like object
        A file object as provided by Streamlit's file_uploader.

    Returns
    -------
    LoadResult
        Contains the cleaned DataFrame (if successful) plus metadata
        about which sheet and rows were used, and a human-readable
        status message.
    """
    try:
        xls = pd.ExcelFile(uploaded_file)
    except Exception as exc:
        return LoadResult(
            success=False, data=None, sheet_name=None,
            data_start_row=None, data_end_row=None,
            message=f"Could not read this file as an Excel workbook. Details: {exc}",
        )

    if len(xls.sheet_names) == 0:
        return LoadResult(
            success=False, data=None, sheet_name=None,
            data_start_row=None, data_end_row=None,
            message="The workbook does not contain any sheets.",
        )

    sheet_name = xls.sheet_names[0]  # per project decision: always use the first sheet

    try:
        raw = pd.read_excel(xls, sheet_name=sheet_name, header=None)
    except Exception as exc:
        return LoadResult(
            success=False, data=None, sheet_name=sheet_name,
            data_start_row=None, data_end_row=None,
            message=f"Could not read sheet '{sheet_name}'. Details: {exc}",
        )

    if raw.shape[1] < 2:
        return LoadResult(
            success=False, data=None, sheet_name=sheet_name,
            data_start_row=None, data_end_row=None,
            message=f"Sheet '{sheet_name}' has fewer than 2 columns; cannot extract Time and Intensity.",
        )

    start_row, end_row = _find_numeric_data_block(raw)

    if start_row is None:
        return LoadResult(
            success=False, data=None, sheet_name=sheet_name,
            data_start_row=None, data_end_row=None,
            message=(
                f"Could not find any numeric Time/Intensity data in the first two "
                f"columns of sheet '{sheet_name}'."
            ),
        )

    data_block = raw.iloc[start_row:end_row + 1, 0:2].copy()
    data_block.columns = ["Time", "Intensity"]
    data_block["Time"] = data_block["Time"].astype(float)
    data_block["Intensity"] = data_block["Intensity"].astype(float)
    data_block.reset_index(drop=True, inplace=True)

    n_points = len(data_block)
    message = (
        f"Loaded {n_points} data points from sheet '{sheet_name}' "
        f"(rows {start_row + 1}-{end_row + 1} of the raw sheet, 1-indexed)."
    )

    return LoadResult(
        success=True, data=data_block, sheet_name=sheet_name,
        data_start_row=start_row, data_end_row=end_row,
        message=message,
    )