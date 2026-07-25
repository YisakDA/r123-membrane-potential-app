"""
tests/test_membrane_model.py

Verifies the Python translation of calculateI0.m against hand-computed
values using the exact same formula and constants.
"""

from src.membrane_model import calculate_intensity


def test_calculate_intensity_at_r123o():
    """
    Check calculate_intensity against a hand-computed value using the
    initial dye concentration R123o = 1e-6 (from Driver.m).
    """
    C = 1e-6
    k0, k1, k2, k3 = 8.15e4, 5.16e4, 1.01e6, 3.91e12

    expected = k0 * C / (1 + k1 * C + k2 * C**2 + k3 * C**3)
    actual = calculate_intensity(C)

    assert abs(actual - expected) < 1e-12, f"Expected {expected}, got {actual}"


def test_calculate_intensity_zero_concentration():
    """At C=0, intensity should be exactly 0 (no dye, no signal)."""
    assert calculate_intensity(0.0) == 0.0


def test_calculate_intensity_is_positive_for_small_positive_C():
    """For small positive concentrations, intensity should be positive."""
    assert calculate_intensity(1e-8) > 0