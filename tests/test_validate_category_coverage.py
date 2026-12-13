import pandas as pd
import pytest

from src.validate_category_coverage import validate_category_coverage


def test_accepts_complete_column():
    data = pd.DataFrame({"TypeOfWork": ["New Building", "Addition / Alteration"]})
    assert validate_category_coverage(data, {"TypeOfWork": 0.0}) is data


def test_accepts_missing_values_below_limit():
    data = pd.DataFrame({"GeoLocalArea": ["Downtown", "Kitsilano"] * 25 + [None]})
    assert validate_category_coverage(data, {"GeoLocalArea": 0.02}) is data


def test_accepts_missing_rate_equal_to_limit():
    data = pd.DataFrame(
        {
            "PermitCategory": [
                "New Build - Low Density Housing",
                "New Build - Standalone Laneway",
                None,
                None,
            ]
        }
    )
    assert validate_category_coverage(data, {"PermitCategory": 0.50}) is data


def test_rejects_missing_rate_above_limit():
    data = pd.DataFrame({"GeoLocalArea": ["Downtown", "Kitsilano", None]})
    with pytest.raises(ValueError, match="GeoLocalArea is 33.33% missing"):
        validate_category_coverage(data, {"GeoLocalArea": 0.02})


def test_rejects_column_with_one_observed_level():
    data = pd.DataFrame({"TypeOfWork": ["New Building", "New Building"]})
    with pytest.raises(ValueError, match="TypeOfWork must have at least two"):
        validate_category_coverage(data, {"TypeOfWork": 0.0})