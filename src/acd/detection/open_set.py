"""Open-set detector: XGBoost ensemble, SHAP reconstruction, uncertainty, GMM, autoencoder."""
import joblib
import numpy as np
import pandas as pd
import xgboost as xgb
from sklearn.ensemble import IsolationForest
from sklearn.mixture import GaussianMixture
from sklearn.neural_network import MLPRegressor

from acd.detection.policy import decide

BIG = float(np.finfo("float32").max)


class Autoencoder:
    def __init__(self, seed=42, log=True, max_iter=40):
        self.seed, self.log, self.max_iter = seed, log, max_iter

    def _prepare(self, x):
        x = np.asarray(x, dtype="float64")
        return np.sign(x) * np.log1p(np.abs(x)) if self.log else x

    def _scale(self, x):
        return np.clip((self._prepare(x) - self.mean) / self.std, -10, 10)

    def fit(self, x):
        data = self._prepare(x)
        self.mean, self.std = data.mean(0), data.std(0)
        self.std[self.std == 0] = 1
        z = self._scale(x)
        self.net = MLPRegressor(hidden_layer_sizes=(32, 16, 8, 16, 32), batch_size=min(256, len(z)),
                                early_stopping=len(z) >= 100, max_iter=self.max_iter,
                                random_state=self.seed).fit(z, z)
        return self

    def error(self, x):
        z = self._scale(x)
        return ((self.net.predict(z) - z) ** 2).mean(1)


class OpenSetDetector:
    def __init__(self, benign, config):
        self.benign, self.cfg = benign, dict(config)

    def clean(self, table):
        missing = [c for c in self.features if c not in table.columns]
        if missing:
            raise ValueError(f"Missing features: {missing}")
        if list(table.columns) != self.features:
            raise ValueError("Feature order or set differs from training")
        data = table.astype("float64").clip(self.low, self.high, axis=1)
        return data.fillna(self.median).astype("float32")

    def _ensemble(self, x):
        """Return member probabilities and mean SHAP values (rows, classes, features)."""
        matrix = xgb.DMatrix(x.to_numpy())
        probs, shap = [], 0
        for member in self.members:
            probs.append(member.predict(matrix).reshape(len(x), -1))
            contrib = member.predict(matrix, pred_contribs=True)
            shap = shap + contrib.reshape(len(x), len(self.classes), -1)[:, :, :-1]
        return np.stack(probs), shap / len(self.members)

    def _signals(self, table):
        x = self.clean(table)
        probs, shap = self._ensemble(x)
        mean = probs.mean(0)
        best = mean.argmax(1)
        entropy = lambda p: -(p * np.log(p + 1e-12)).sum(-1)
        total, aleatoric = entropy(mean), entropy(probs).mean(0)
        chosen = shap[np.arange(len(x)), best]
        return x, {"predicted": self.classes[best], "confidence": mean.max(1),
                   "epistemic": np.maximum(total - aleatoric, 0), "aleatoric": aleatoric,
                   "shap": chosen}

    def fit(self, train, train_y, val, val_y):
        """val is halved: one half fits the GMM, the other half sets the thresholds."""
        seed = self.cfg["seed"]
        self.features = list(train.columns)
        finite = train.astype("float64").where(lambda v: v.abs() <= BIG)
        self.low, self.high = finite.min().fillna(0), finite.max().fillna(0)
        self.median = finite.median().fillna(0)
        x = self.clean(train)
        train_y = np.asarray(train_y)
        self.classes = np.unique(train_y)
        if self.benign not in self.classes or len(self.classes) < 3:
            raise ValueError("Training needs benign and at least two attack classes")
        codes = np.searchsorted(self.classes, train_y)
        params = {"objective": "multi:softprob", "num_class": len(self.classes),
                  "max_depth": self.cfg["max_depth"], "eta": 0.2, "subsample": 0.8,
                  "colsample_bytree": 0.8, "tree_method": "hist"}
        matrix = xgb.DMatrix(x.to_numpy(), label=codes)
        self.members = [xgb.train({**params, "seed": seed + i}, matrix, self.cfg["boost_rounds"])
                        for i in range(self.cfg["ensemble_members"])]

        benign_x = x[train_y == self.benign]
        self.anomaly = Autoencoder(seed).fit(benign_x)
        self.forest = IsolationForest(random_state=seed, n_jobs=-1).fit(benign_x)

        _, train_sig = self._signals(train)
        weight = np.abs(train_sig["shap"]).mean(0)
        order = np.argsort(weight)[::-1]
        share = np.cumsum(weight[order]) / weight.sum()
        self.keep = np.sort(order[: np.searchsorted(share, self.cfg["shap_coverage"]) + 1])
        self.shap_model = Autoencoder(seed, log=False).fit(train_sig["shap"][:, self.keep])

        half = np.random.default_rng(seed).random(len(val)) < 0.5
        fit_scores = self._raw(val[half])
        pairs = self._pairs(fit_scores)
        self.center, self.spread = pairs.mean(0), pairs.std(0) + 1e-12
        pairs = (pairs - self.center) / self.spread
        options = [GaussianMixture(k, covariance_type=c, random_state=seed, reg_covar=1e-4).fit(pairs)
                   for k in range(1, 7) for c in ("full", "diag") if len(pairs) >= k * 10]
        self.gmm = min(options, key=lambda g: g.bic(pairs))

        thr = self.scores(val[~half])
        y = np.asarray(val_y)[~half]
        level = self.cfg["unknown_percentile"]
        self.limits = {name: float(np.percentile(thr[name], level))
                       for name in ("low_confidence", "autoencoder", "isolation_forest",
                                    "shap_error", "epistemic", "gmm")}
        right = thr["predicted"] == y
        self.policy_limits = {
            "unknown": self.limits["gmm"],
            "anomaly": float(np.percentile(thr["autoencoder"][y == self.benign],
                                           self.cfg["anomaly_percentile"])),
            "confidence": float(np.percentile(thr["confidence"][right],
                                              self.cfg["confidence_percentile"])),
        }
        return self

    def _raw(self, table):
        x, s = self._signals(table)
        s["shap_error"] = self.shap_model.error(s.pop("shap")[:, self.keep])
        s["autoencoder"] = self.anomaly.error(x)
        s["isolation_forest"] = -self.forest.score_samples(x)
        s["low_confidence"] = 1 - s["confidence"]
        return s

    @staticmethod
    def _pairs(s):
        return np.column_stack([np.log(s["shap_error"] + 1e-12), np.log(s["epistemic"] + 1e-12)])

    def scores(self, table):
        s = self._raw(table)
        s["gmm"] = -self.gmm.score_samples((self._pairs(s) - self.center) / self.spread)
        return s

    def decide(self, table):
        s = self.scores(table)
        return pd.DataFrame({
            "decision": decide(s["predicted"], s["confidence"], s["gmm"], s["autoencoder"],
                               self.policy_limits, self.benign),
            "predicted_class": s["predicted"], "confidence": s["confidence"]}, index=table.index)

    def save(self, path):
        joblib.dump(self, path, compress=3)

    @staticmethod
    def load(path):
        """Load only model files that you created yourself."""
        return joblib.load(path)
