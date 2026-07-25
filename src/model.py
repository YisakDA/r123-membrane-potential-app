"""
src/model.py

PLACEHOLDER MODEL - TEMPORARY.

This file will eventually contain the real R123 -> membrane potential
conversion, translated from Driver.m / r2fi.m (the Huang et al. 2007
intensity model solved via constrained nonlinear optimization).

For now, it returns a simple, clearly-fake transformation of the input
intensity, purely so we can build and test the full upload -> run ->
results -> download workflow before the real science is translated.

Real model integration happens in Phase 7. Do not treat any output from
this placeholder as scientifically meaningful.
"""

import numpy as np
import pandas as pd


def run_placeholder_model(df: pd.DataFrame) -> pd.DataFrame:
    """
    PLACEHOLDER - TEMPORARY. Not scientifically meaningful.

    Takes a DataFrame with 'Time' and 'Intensity' columns and returns a
    new DataFrame with an added 'Membrane_Potential_mV' column, computed
    with a simple fake linear transform just to produce plausible-looking
    numbers in the 100-200 mV range for UI testing purposes.

    Parameters
    ----------
    df : pd.DataFrame
        Must contain 'Time' and 'Intensity' columns.

    Returns
    -------
    pd.DataFrame
        Copy of the input with an added 'Membrane_Potential_mV' column.
    """
    result = df.copy()

    # PLACEHOLDER MATH - arbitrary, not derived from any real model.
    # Just maps intensity (~0.6-1.0 in this dataset) onto a plausible
    # mV-looking range so the plotting/download UI can be tested.
    fake_mv = 100 + (1.0 - result["Intensity"]) * 200
    result["Membrane_Potential_mV"] = fake_mv

    return result