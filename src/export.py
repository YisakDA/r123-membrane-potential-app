"""
src/export.py

Builds downloadable Excel and CSV exports of the analysis results.
Files are built in-memory (BytesIO) so Streamlit can offer them as
direct downloads without writing to disk.
"""

import io
from datetime import datetime

import pandas as pd


def build_excel_export(
    results_df: pd.DataFrame,
    original_df: pd.DataFrame,
    source_filename: str,
    sheet_name_used: str,
    n_rows_processed: int,
    warnings: list,
) -> bytes:
    """
    Build a multi-sheet Excel workbook containing:
      - 'Results': the processed Time/Intensity/Membrane_Potential_mV table
      - 'Original Input': the raw Time/Intensity table as uploaded
      - 'Metadata': analysis summary (filename, timestamp, row count, warnings)

    Returns the workbook as raw bytes, ready to hand to st.download_button.
    """
    buffer = io.BytesIO()

    metadata_rows = [
        ("Application", "R123 Membrane Potential Converter"),
        ("App version", "0.1.0 (development)"),
        ("Processing date/time", datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
        ("Input filename", source_filename),
        ("Source sheet used", sheet_name_used),
        ("Rows processed", n_rows_processed),
    ]
    for i, w in enumerate(warnings, start=1):
        metadata_rows.append((f"Warning {i}", w))

    metadata_df = pd.DataFrame(metadata_rows, columns=["Field", "Value"])

    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        results_df.to_excel(writer, sheet_name="Results", index=False)
        original_df.to_excel(writer, sheet_name="Original Input", index=False)
        metadata_df.to_excel(writer, sheet_name="Metadata", index=False)

    buffer.seek(0)
    return buffer.getvalue()


def build_csv_export(results_df: pd.DataFrame) -> bytes:
    """Build a plain CSV of the results table, returned as bytes."""
    return results_df.to_csv(index=False).encode("utf-8")