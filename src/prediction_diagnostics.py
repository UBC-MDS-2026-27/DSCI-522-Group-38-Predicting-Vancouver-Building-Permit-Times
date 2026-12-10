"""Summarize building permit prediction errors."""

import numpy as np
import pandas as pd


def prediction_diagnostics(y_true, y_pred):
    """Summarize prediction errors using actual minus predicted values.

    Parameters
    ----------
    y_true : array-like of shape (n_observations,)
        Finite numeric observed processing times in days.
    y_pred : array-like of shape (n_observations,)
        Finite numeric predicted processing times in days.
        Negative predictions are allowed. Values are paired by position,
        ignoring pandas index labels.

    Returns
    -------
    pandas.Series
        Numeric diagnostic values with these index labels, in order:
        "Test observations", "Underpredicted observations",
        "Overpredicted observations", "Median absolute error (days)",
        "Median residual (days)", "Mean residual (days)",
        "Negative predictions", "Minimum predicted time (days)",
        and "Maximum predicted time (days)".

        Positive residuals indicate underprediction; negative residuals
        indicate overprediction. Exact predictions count as neither.

    Raises
    ------
    ValueError
        If either input is empty, non-numeric, not one-dimensional,
        contains NaN or infinity, or the input lengths differ.

    Notes
    -----
    A single observation is valid. This function returns a summary;
    it does not write files or modify the inputs.
    """
    try:
        actual = np.asarray(y_true, dtype=float)
        predicted = np.asarray(y_pred, dtype=float)
    except (TypeError, ValueError) as exc:
        raise ValueError("Inputs must contain numeric values.") from exc

    if actual.ndim != 1 or predicted.ndim != 1:
        raise ValueError("Inputs must be one-dimensional.")

    if actual.size == 0 or predicted.size == 0:
        raise ValueError("Inputs must not be empty.")

    if actual.size != predicted.size:
        raise ValueError("Inputs must have the same length.")

    if not np.isfinite(actual).all() or not np.isfinite(predicted).all():
        raise ValueError("Inputs must contain only finite values.")

    residuals = actual - predicted

    return pd.Series(
        {
            "Test observations": len(actual),
            "Underpredicted observations": int((residuals > 0).sum()),
            "Overpredicted observations": int((residuals < 0).sum()),
            "Median absolute error (days)": float(np.median(np.abs(residuals))),
            "Median residual (days)": float(np.median(residuals)),
            "Mean residual (days)": float(np.mean(residuals)),
            "Negative predictions": int((predicted < 0).sum()),
            "Minimum predicted time (days)": float(np.min(predicted)),
            "Maximum predicted time (days)": float(np.max(predicted)),
        }
    )
