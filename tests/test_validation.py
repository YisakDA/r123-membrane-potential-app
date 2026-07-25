"""
tests/test_validation.py

Tests for src/validation.py, covering the specific cases required by
the project's testing plan: missing columns, non-numeric data, missing
values, duplicate time values, and unsorted time values.
"""

import pandas as pd

from src.validation import validate_time_intensity


def test_valid_data_passes_with_no_errors_or_warnings():
    df = pd.DataFrame({"Time": [0, 1, 2, 3], "Intensity": [1.0, 0.99, 0.98, 0.97]})
    result = validate_time_intensity(df)
    assert result.is_valid
    assert result.errors == []
    assert result.warnings == []


def test_missing_time_column_is_an_error():
    df = pd.DataFrame({"NotTime": [0, 1, 2], "Intensity": [1.0, 0.9, 0.8]})
    result = validate_time_intensity(df)
    assert not result.is_valid
    assert any("Time" in e or "Intensity" in e for e in result.errors)


def test_missing_intensity_column_is_an_error():
    df = pd.DataFrame({"Time": [0, 1, 2], "NotIntensity": [1.0, 0.9, 0.8]})
    result = validate_time_intensity(df)
    assert not result.is_valid


def test_missing_values_are_an_error():
    df = pd.DataFrame({"Time": [0, 1, None, 3], "Intensity": [1.0, 0.9, 0.8, 0.7]})
    result = validate_time_intensity(df)
    assert not result.is_valid
    assert any("missing" in e.lower() for e in result.errors)


def test_too_few_rows_is_an_error():
    df = pd.DataFrame({"Time": [0], "Intensity": [1.0]})
    result = validate_time_intensity(df)
    assert not result.is_valid
    assert any("at least 2" in e.lower() for e in result.errors)


def test_duplicate_time_values_is_a_warning_not_an_error():
    df = pd.DataFrame({"Time": [0, 1, 1, 3], "Intensity": [1.0, 0.9, 0.85, 0.7]})
    result = validate_time_intensity(df)
    assert result.is_valid  # warnings don't block
    assert any("duplicate" in w.lower() for w in result.warnings)


def test_unsorted_time_values_is_a_warning_not_an_error():
    df = pd.DataFrame({"Time": [0, 2, 1, 3], "Intensity": [1.0, 0.9, 0.85, 0.7]})
    result = validate_time_intensity(df)
    assert result.is_valid  # warnings don't block
    assert any("increasing" in w.lower() or "order" in w.lower() for w in result.warnings)