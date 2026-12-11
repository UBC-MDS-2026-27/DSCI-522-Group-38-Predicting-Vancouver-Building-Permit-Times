"""Unit tests for Team 38 regression evaluation metrics."""

import numpy as np
import pytest

from src.calculate_regression_metrics import calculate_regression_metrics


def test_perfect_predictions():
    """Normal case: perfect predictions yield zero errors and R² of one."""
    result = calculate_regression_metrics([10, 20, 30], [10, 20, 30])
    assert result == {"mae": 0.0, "rmse": 0.0, "r2": 1.0}


def test_imperfect_predictions():
    """Normal case: errors and explained variance match hand calculations."""
    # Residuals [-1, 1, -1]: MAE = 1, RMSE = 1, R² = 1 - 3/8.
    result = calculate_regression_metrics([1, 3, 5], [2, 2, 6])
    assert result["mae"] == pytest.approx(1.0)
    assert result["rmse"] == pytest.approx(1.0)
    assert result["r2"] == pytest.approx(0.625)


def test_edge_case_two_observations():
    """Edge case: the smallest valid input length is accepted."""
    result = calculate_regression_metrics(np.array([0, 2]), np.array([0, 2]))
    assert result["mae"] == pytest.approx(0.0)
    assert result["r2"] == pytest.approx(1.0)


def test_error_mismatched_lengths():
    """Error case: predictions must correspond to every observed value."""
    with pytest.raises(ValueError, match="equal lengths"):
        calculate_regression_metrics([1, 2, 3], [1, 2])


def test_error_nonfinite_values():
    """Error case: a NaN or infinite prediction must be rejected."""
    with pytest.raises(ValueError, match="finite"):
        calculate_regression_metrics([1, 2], [1, np.nan])
