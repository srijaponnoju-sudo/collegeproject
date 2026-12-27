import numpy as np
import pandas as pd
import pytest

from acd.detection.open_set import OpenSetDetector
from acd.detection.policy import BENIGN, KNOWN, REVIEW, UNKNOWN, decide

LIMITS = {"unknown": 1.0, "anomaly": 1.0, "confidence": 0.5}
CFG = {"unknown_percentile": 95, "anomaly_percentile": 95, "confidence_percentile": 5,
       "ensemble_members": 2, "boost_rounds": 5, "max_depth": 3, "shap_coverage": 0.9, "seed": 42}


@pytest.mark.parametrize("pred,conf,unknown,anomaly,expected", [
    ("Benign", 0.9, 0, 0, BENIGN),
    ("dos", 0.9, 0, 0, KNOWN),
    ("dos", 0.2, 0, 0, REVIEW),
    ("Benign", 0.9, 0, 2, REVIEW),
    ("Benign", 0.9, 2, 0, REVIEW),
    ("Benign", 0.9, 2, 2, UNKNOWN),
    ("dos", 0.9, 2, 0, UNKNOWN),
])
def test_policy(pred, conf, unknown, anomaly, expected):
    assert decide([pred], [conf], [unknown], [anomaly], LIMITS, "Benign")[0] == expected


def data(seed):
    rng = np.random.default_rng(seed)
    y = np.array(["Benign", "dos", "ddos"] * 100)
    shift = pd.Series(y).map({"Benign": 0, "dos": 5, "ddos": 10}).to_numpy()
    x = pd.DataFrame({"a": shift + rng.random(300), "b": rng.random(300), "c": rng.random(300)})
    return x, y


@pytest.fixture(scope="module")
def model():
    return OpenSetDetector("Benign", CFG).fit(*data(1), *data(2))


def test_saved_model_gives_same_decisions(model, tmp_path):
    x, _ = data(3)
    model.save(tmp_path / "m.joblib")
    again = OpenSetDetector.load(tmp_path / "m.joblib")
    pd.testing.assert_frame_equal(model.decide(x), again.decide(x))


def test_feature_checks(model):
    x, _ = data(3)
    with pytest.raises(ValueError, match="order"):
        model.decide(x[["b", "a", "c"]])
    with pytest.raises(ValueError, match="Missing"):
        model.decide(x[["a"]])
