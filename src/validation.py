"""
src/validation.py

Validation checks for the (Time, Intensity) data extracted by
data_loader.py. Never silently removes or modifies data - only reports
issues so the user can decide how to proceed.
"""

from dataclasses import dataclass, field

import numpy as np
import pandas as pd


@dataclass
class ValidationResult:
    """Outcome of validating a (Time, Intensity) DataFrame."""
    is_valid: bool  # False means the data cannot safely be analyzed
    errors: list = field(default_factory=list)    # block analysis
    warnings: list = field(default_factory=list)  # do not block, but inform the user
    n_rows: int = 0


def validate_time_intensity(df: pd.DataFrame) -> ValidationResult:
    """
    Validate a DataFrame with 'Time' and 'Intensity' columns.

    Checks performed:
      - Required columns present
      - No missing (NaN) values
      - No infinite values
      - No duplicated Time values (warning)
      - Time values are monotonically increasing (warning if not)
      - At least 2 data points present (error if fewer)

    Nothing is modified or dropped here - this function only inspects
    and reports.
    """
    errors = []
    warnings = []

    if "Time" not in df.columns or "Intensity" not in df.columns:
        return ValidationResult(
            is_valid=False,
            errors=["Expected columns 'Time' and 'Intensity' were not found."],
            warnings=[],
            n_rows=len(df),
        )

    n_rows = len(df)

    if n_rows < 2:
        errors.append(f"Only {n_rows} data point(s) found; at least 2 are required.")

    # Missing values
    n_missing_time = df["Time"].isna().sum()
    n_missing_intensity = df["Intensity"].isna().sum()
    if n_missing_time > 0:
        errors.append(f"{n_missing_time} missing (blank/non-numeric) Time value(s) found.")
    if n_missing_intensity > 0:
        errors.append(f"{n_missing_intensity} missing (blank/non-numeric) Intensity value(s) found.")

    # Infinite values
    n_inf_time = np.isinf(df["Time"]).sum() if df["Time"].notna().all() else 0
    n_inf_intensity = np.isinf(df["Intensity"]).sum() if df["Intensity"].notna().all() else 0
    if n_inf_time > 0:
        errors.append(f"{n_inf_time} infinite Time value(s) found.")
    if n_inf_intensity > 0:
        errors.append(f"{n_inf_intensity} infinite Intensity value(s) found.")

    # Duplicate time values (warning, not blocking)
    n_duplicates = df["Time"].duplicated().sum()
    if n_duplicates > 0:
        warnings.append(f"{n_duplicates} duplicated Time value(s) found.")

    # Monotonic time (warning, not blocking)
    if n_rows >= 2 and df["Time"].is_monotonic_increasing is False:
        warnings.append("Time values are not strictly increasing (data may be out of order).")

    is_valid = len(errors) == 0

    return ValidationResult(
        is_valid=is_valid,
        errors=errors,
        warnings=warnings,
        n_rows=n_rows,
    )