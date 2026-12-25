from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from acd.data.inspection import load_table, quality_report, safe_split

ROOT = Path(__file__).resolve().parents[1]


def sample():
    n = 200
    return pd.DataFrame({"ip": range(n), "a": range(n), "b": 1,
                         "label": ["x", "y"] * (n // 2)})


def test_quality_report_finds_problems():
    df = sample().astype({"a": float})
    df.loc[0, "a"] = np.inf
    df.loc[1, "a"] = np.nan
    report = quality_report(df, "label")
    assert report["infinite"] == {"a": 1}
    assert report["missing"] == {"a": 1}
    assert report["constant"] == ["b"]


def test_split_has_no_shared_rows_and_no_identifiers():
    df = pd.concat([sample(), sample()], ignore_index=True)
    train, val, test = safe_split(df, "label", drop=["ip"])
    assert "ip" not in train.columns
    assert len(train) + len(val) + len(test) == 200
    assert not set(train.a) & set(val.a)
    assert not set(train.a) & set(test.a)
    assert not set(val.a) & set(test.a)


def test_split_is_reproducible():
    first = safe_split(sample(), "label")[0]
    second = safe_split(sample(), "label")[0]
    pd.testing.assert_frame_equal(first, second)


def test_load_rejects_unknown_type(tmp_path):
    bad = tmp_path / "a.txt"
    bad.write_text("x")
    with pytest.raises(ValueError):
        load_table(bad)


def test_feature_mapping_is_complete():
    m = pd.read_csv(ROOT / "data" / "feature_mappings" / "feature_mapping.csv")
    assert set(m.status) <= {"compatible", "partial", "excluded"}
    assert m.loc[m.status != "compatible", "reason"].notna().all()
    assert not m.duplicated(["dataset", "source_feature"]).any()
