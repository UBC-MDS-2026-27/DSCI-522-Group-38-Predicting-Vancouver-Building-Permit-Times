"""Reusable regression evaluation metrics for the Team 38 project."""

import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def calculate_regression_metrics(y_true, y_pred):
    """Compute MAE, RMSE, and R-squared for regression predictions.

    Parameters
    ----------
    y_true : array-like of shape (n_samples,)
        Observed numerical target values.
    y_pred : array-like of shape (n_samples,)
        Predicted numerical target values.

    Returns
    -------
    dict[str, float]
        Keys ``mae``, ``rmse``, and ``r2``; values are Python floats.

    Raises
    ------
    ValueError
        If inputs are non-numeric, not one-dimensional, of unequal
        lengths, have fewer than two values, or contain NaN/infinity.
    """
    try:
        actual = np.asarray(y_true, dtype=float)
        predicted = np.asarray(y_pred, dtype=float)
    except (TypeError, ValueError) as exc:
        raise ValueError("Actual and predicted values must be numeric.") from exc

    if actual.ndim != 1 or predicted.ndim != 1:
        raise ValueError("Actual and predicted values must be one-dimensional.")
    if actual.size != predicted.size:
        raise ValueError("Actual and predicted values must have equal lengths.")
    if actual.size < 2:
        raise ValueError("At least two observations are required to compute R-squared.")
    if not np.isfinite(actual).all() or not np.isfinite(predicted).all():
        raise ValueError("Actual and predicted values must be finite.")

    return {
        "mae": float(mean_absolute_error(actual, predicted)),
        "rmse": float(np.sqrt(mean_squared_error(actual, predicted))),
        "r2": float(r2_score(actual, predicted)),
    }
