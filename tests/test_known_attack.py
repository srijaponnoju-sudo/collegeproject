import numpy as np
import pandas as pd
import pytest

from acd.detection.known_inference import predict_file
from acd.models.known import KnownAttackModel, evaluate


def data():
    rng = np.random.default_rng(1)
    y = pd.Series(["Benign", "dos", "ddos"] * 40)
    code = y.map({"Benign": 0, "dos": 5, "ddos": 10})
    X = pd.DataFrame({"a": code + rng.random(120), "b": rng.random(120)})
    return X, y


def trained(kind="random_forest"):
    X, y = data()
    return KnownAttackModel(kind, trees=10).fit(X, y), X, y


@pytest.mark.parametrize("kind", ["random_forest", "xgboost"])
def test_models_learn_and_metrics_work(kind):
    if kind == "xgboost":
        pytest.importorskip("xgboost")
    model, X, y = trained(kind)
    result = evaluate(y, model.predict_proba(X), model.classes)
    assert result["accuracy"] > 0.95
    assert np.sum(result["confusion_matrix"]) == len(y)


def test_wrong_order_and_missing_feature_are_rejected():
    model, X, _ = trained()
    with pytest.raises(ValueError, match="order"):
        model.predict(X[["b", "a"]])
    with pytest.raises(ValueError, match="Missing"):
        model.predict(X[["a"]])


def test_limits_come_from_training_only():
    model, X, _ = trained()
    bad = X.head(3).copy()
    bad.loc[bad.index[0], "a"] = np.inf
    bad.loc[bad.index[1], "a"] = np.nan
    bad.loc[bad.index[2], "a"] = 1e39
    clean = model.transform(bad)
    assert np.isfinite(clean.to_numpy()).all()
    assert clean["a"].max() <= np.float32(X["a"].max())


def test_saved_model_gives_same_predictions(tmp_path):
    model, X, _ = trained()
    model.save(tmp_path / "m.joblib")
    out = predict_file(tmp_path / "m.joblib", X)
    assert list(out.prediction) == list(model.predict(X))
