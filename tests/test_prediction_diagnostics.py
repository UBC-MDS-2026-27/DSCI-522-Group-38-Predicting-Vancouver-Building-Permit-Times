import pandas as pd
import pytest

from src.prediction_diagnostics import prediction_diagnostics

STATISTICS = [
    "Test observations",
    "Underpredicted observations",
    "Overpredicted observations",
    "Median absolute error (days)",
    "Median residual (days)",
    "Mean residual (days)",
    "Negative predictions",
    "Minimum predicted time (days)",
    "Maximum predicted time (days)",
]


def test_mixed_prediction_errors():
    """Normal case: underpredictions, overpredictions and an exact match."""
    result = prediction_diagnostics([10, 20, 30, 40], [8, 22, 25, 40])

    assert isinstance(result, pd.Series)
    assert result.index.tolist() == STATISTICS
    assert result.tolist() == pytest.approx([4, 2, 1, 2, 1, 1.25, 0, 8, 40])


def test_negative_predictions():
    """Normal case: negative predictions are counted correctly."""
    result = prediction_diagnostics([0, 4, 10], [-2, 6, 8])

    assert isinstance(result, pd.Series)
    assert result.index.tolist() == STATISTICS
    assert result.tolist() == pytest.approx([3, 2, 1, 2, 2, 2 / 3, 1, -2, 8])


def test_single_exact_prediction():
    """Edge case: a single exact prediction has zero error."""
    result = prediction_diagnostics([5], [5])

    assert isinstance(result, pd.Series)
    assert result.index.tolist() == STATISTICS
    assert result.tolist() == pytest.approx([1, 0, 0, 0, 0, 0, 0, 5, 5])


def test_mismatched_lengths():
    """Error case: actual and predicted values must have equal lengths."""
    with pytest.raises(ValueError):
        prediction_diagnostics([10, 20], [10])
