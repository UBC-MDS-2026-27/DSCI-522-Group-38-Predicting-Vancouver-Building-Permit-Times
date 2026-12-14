def validate_category_coverage(data, max_missing):
    """Validate missing rates and observed levels in categorical permit columns.

    Args:
        data: A cleaned pandas DataFrame that passed schema validation.
        max_missing: Mapping of categorical column names to allowed missing fractions.

    Returns:
        The validated DataFrame.

    Raises:
        ValueError: A column exceeds its limit or has fewer than two observed levels.
    """
    for name, limit in max_missing.items():
        column = data[name]
        missing_rate = column.isna().mean()

        if missing_rate > limit:
            raise ValueError(
                f"{name} is {missing_rate:.2%} missing. Limit: {limit:.0%}."
            )

        if column.nunique() < 2:
            raise ValueError(f"{name} must have at least two observed levels.")

    return data
