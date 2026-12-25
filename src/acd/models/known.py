"""Known-attack classifiers with training-only preprocessing and a fixed feature schema."""
import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (accuracy_score, average_precision_score, classification_report,
                             confusion_matrix, roc_auc_score)
from sklearn.utils.class_weight import compute_sample_weight

BIG = float(np.finfo("float32").max)

GRIDS = {
    "random_forest": [{"max_depth": d, "weighting": w} for d in (20, 30) for w in ("none", "sqrt")],
    "xgboost": [{"max_depth": d, "weighting": w} for d in (6, 8) for w in ("none", "sqrt")],
}


class KnownAttackModel:
    def __init__(self, kind, max_depth=20, weighting="none", seed=42, trees=100):
        if kind not in GRIDS:
            raise ValueError(f"Unknown model: {kind}")
        self.kind, self.seed, self.trees = kind, seed, trees
        self.params = {"max_depth": max_depth, "weighting": weighting}

    def fit(self, X, y):
        self.features = list(X.columns)
        clean = X.astype("float64").where(lambda v: v.abs() <= BIG)
        self.low = clean.min().fillna(0)
        self.high = clean.max().fillna(0)
        self.median = clean.median().fillna(0)
        self.classes = np.array(sorted(y.unique()))
        codes = np.searchsorted(self.classes, y)
        weights = None
        if self.params["weighting"] == "sqrt":
            weights = np.sqrt(compute_sample_weight("balanced", codes))
        depth = self.params["max_depth"]
        if self.kind == "random_forest":
            self.model = RandomForestClassifier(n_estimators=self.trees, max_depth=depth,
                                                n_jobs=-1, random_state=self.seed)
        else:
            from xgboost import XGBClassifier
            self.model = XGBClassifier(n_estimators=self.trees * 2, max_depth=depth,
                                       learning_rate=0.1, tree_method="hist",
                                       n_jobs=-1, random_state=self.seed)
        self.model.fit(self.transform(X), codes, sample_weight=weights)
        return self

    def transform(self, X):
        missing = [c for c in self.features if c not in X.columns]
        if missing:
            raise ValueError(f"Missing features: {missing}")
        if list(X.columns) != self.features:
            raise ValueError("Feature order or set differs from training")
        data = X.astype("float64").clip(self.low, self.high, axis=1)
        return data.fillna(self.median).astype("float32")

    def predict_proba(self, X):
        return self.model.predict_proba(self.transform(X))

    def predict(self, X):
        return self.classes[self.predict_proba(X).argmax(axis=1)]

    def save(self, path):
        joblib.dump(self, path, compress=3)

    @staticmethod
    def load(path):
        """Load only model files that you created yourself."""
        return joblib.load(path)


def evaluate(y_true, proba, classes):
    """All metrics come from true labels and saved probabilities."""
    classes = np.asarray(classes)
    y_true = np.asarray(y_true)
    pred = classes[proba.argmax(axis=1)]
    report = classification_report(y_true, pred, labels=classes, output_dict=True,
                                   zero_division=0)
    roc, pr = {}, {}
    for i, name in enumerate(classes):
        positive = y_true == name
        if positive.any() and not positive.all():
            roc[str(name)] = float(roc_auc_score(positive, proba[:, i]))
            pr[str(name)] = float(average_precision_score(positive, proba[:, i]))
    return {
        "accuracy": float(accuracy_score(y_true, pred)),
        "macro": report["macro avg"],
        "weighted": report["weighted avg"],
        "per_class": {str(c): report[str(c)] for c in classes},
        "roc_auc": roc,
        "pr_auc": pr,
        "macro_roc_auc": float(np.mean(list(roc.values()))),
        "macro_pr_auc": float(np.mean(list(pr.values()))),
        "classes": [str(c) for c in classes],
        "confusion_matrix": confusion_matrix(y_true, pred, labels=classes).tolist(),
    }


def capped_sample(df, label, cap, seed=42):
    """Smaller tuning set that keeps every row of rare classes."""
    parts = [g.sample(min(len(g), cap), random_state=seed) for _, g in df.groupby(label)]
    return pd.concat(parts, ignore_index=True)
