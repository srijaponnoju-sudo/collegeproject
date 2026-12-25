"""Predict with a saved known-attack model."""
import pandas as pd

from acd.models.known import KnownAttackModel


def predict_file(model_path, table: pd.DataFrame):
    model = KnownAttackModel.load(model_path)
    proba = model.predict_proba(table)
    return pd.DataFrame({"prediction": model.classes[proba.argmax(axis=1)],
                         "confidence": proba.max(axis=1)}, index=table.index)
