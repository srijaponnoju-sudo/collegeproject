"""Common checks for tabular data."""
import numpy as np
import pandas as pd

from acd.utils.errors import DataValidationError


def require_columns(frame: pd.DataFrame, columns: list[str]) -> None:
    if frame.empty:
        raise DataValidationError("Dataset is empty.")
    if frame.columns.duplicated().any():
        raise DataValidationError("Dataset has duplicate column names.")
    missing = sorted(set(columns) - set(frame.columns))
    if missing:
        raise DataValidationError(f"Missing columns: {missing}")


def quality_report(frame: pd.DataFrame) -> dict:
    numeric = frame.select_dtypes(include="number")
    return {
        "rows": len(frame),
        "columns": frame.shape[1],
        "missing_values": int(frame.isna().sum().sum()),
        "infinite_values": int(np.isinf(numeric.to_numpy(dtype="float64", na_value=np.nan)).sum()),
        "duplicate_rows": int(frame.duplicated().sum()),
    }
