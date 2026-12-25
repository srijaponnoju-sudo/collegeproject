"""Reusable dataset quality checks and leakage-safe splitting."""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split


def load_table(path, max_rows=None):
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"File not found: {path}")
    if path.suffix.lower() == ".csv":
        df = pd.read_csv(path, nrows=max_rows, low_memory=False)
    elif path.suffix.lower() == ".parquet":
        df = pd.read_parquet(path)
        df = df if max_rows is None else df.head(max_rows)
    else:
        raise ValueError("Only .csv and .parquet files are supported")
    df.columns = df.columns.str.strip()
    return df


def quality_report(df, label):
    if df.empty:
        raise ValueError("The table has no rows")
    if label not in df.columns:
        raise ValueError(f"Label column not found: {label}")
    num = df.drop(columns=label).select_dtypes("number")
    missing = df.isna().sum()
    infinite = np.isinf(num).sum()
    top_share = {c: df[c].value_counts(normalize=True, dropna=False).iloc[0] for c in num}
    counts = df[label].value_counts()
    return {
        "rows": int(len(df)),
        "dtypes": {c: str(t) for c, t in df.dtypes.items()},
        "missing": {c: int(v) for c, v in missing.items() if v},
        "infinite": {c: int(v) for c, v in infinite.items() if v},
        "duplicate_rows": int(df.duplicated().sum()),
        "constant": [c for c, s in top_share.items() if s == 1],
        "near_constant": [c for c, s in top_share.items() if 0.999 <= s < 1],
        "class_counts": {str(k): int(v) for k, v in counts.items()},
        "imbalance_ratio": float(counts.max() / counts.min()),
    }


def safe_split(df, label, drop=(), seed=42):
    """Drop identifiers, remove repeated feature rows, then split 70/15/15."""
    data = df.drop(columns=[c for c in drop if c in df.columns])
    features = [c for c in data.columns if c != label]
    data = data.drop_duplicates(subset=features, ignore_index=True)
    train, rest = train_test_split(data, test_size=0.30, stratify=data[label], random_state=seed)
    val, test = train_test_split(rest, test_size=0.50, stratify=rest[label], random_state=seed)
    return train, val, test
