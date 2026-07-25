"""
tests/test_data_loader.py

Tests for src/data_loader.py, covering the messy-header detection logic
and edge cases: empty files, files with no numeric data, and files with
a realistic metadata preamble (like the lab's actual data files).
"""

import io

import pandas as pd
import pytest

from src.data_loader import load_time_intensity_data


def _make_excel_bytes(rows: list) -> io.BytesIO:
    """Build an in-memory .xlsx file from a list of row-tuples, no header."""
    df = pd.DataFrame(rows)
    buffer = io.BytesIO()
    df.to_excel(buffer, index=False, header=False, engine="openpyxl")
    buffer.seek(0)
    return buffer


def test_clean_two_column_file_loads_correctly():
    rows = [(0, 1.0), (1, 0.99), (2, 0.98), (3, 0.97)]
    result = load_time_intensity_data(_make_excel_bytes(rows))
    assert result.success
    assert len(result.data) == 4
    assert list(result.data.columns) == ["Time", "Intensity"]


def test_file_with_messy_header_preamble_is_handled():
    # Mimics the lab's real files: stray metadata, then a text header row,
    # then real numeric data.
    rows = [
        (408, None),
        (1190, None),
        ("D1", None),
        ("X", "Y"),
        (0, 1.02),
        (1, 1.01),
        (2, 1.00),
    ]
    result = load_time_intensity_data(_make_excel_bytes(rows))
    assert result.success
    assert len(result.data) == 3  # only the 3 genuinely numeric rows
    assert result.data["Time"].tolist() == [0, 1, 2]


def test_file_with_no_numeric_data_fails_gracefully():
    rows = [("X", "Y"), ("foo", "bar"), (None, None)]
    result = load_time_intensity_data(_make_excel_bytes(rows))
    assert not result.success
    assert "could not find" in result.message.lower()


def test_empty_file_fails_gracefully():
    rows = []
    result = load_time_intensity_data(_make_excel_bytes(rows))
    assert not result.success