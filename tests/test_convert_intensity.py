"""
tests/test_convert_intensity.py

Sanity check for convert_intensity_to_membrane_potential: verifies it
runs without error on a few sample intensity values, and that results
fall within the physically-expected bounds (0-250 mV, per Driver.m).
"""

from src.membrane_model import convert_intensity_to_membrane_potential


def test_runs_without_error_on_a_few_points():
    """Should run without raising, and return one value per input."""
    sample_intensities = [1.02, 1.00, 0.85, 0.65]
    results = convert_intensity_to_membrane_potential(sample_intensities)

    assert len(results) == len(sample_intensities)


def test_results_within_bounds():
    """All returned membrane potentials should be within the solver's bounds (0-250 mV)."""
    sample_intensities = [1.02, 1.00, 0.85, 0.65]
    results = convert_intensity_to_membrane_potential(sample_intensities)

    for value in results:
        assert 0 <= value <= 250