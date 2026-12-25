"""Tune on validation, train, save and report known-attack models."""
import argparse
import json
import logging
import platform
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import sklearn

SRC = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC))

from acd.models.known import GRIDS, KnownAttackModel, capped_sample, evaluate  # noqa: E402


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--dataset", required=True)
    p.add_argument("--data-dir", default="/content")
    p.add_argument("--prefix", default="")
    p.add_argument("--label", default="Attack")
    p.add_argument("--drop", nargs="*", default=["Label"])
    p.add_argument("--tune-cap", type=int, default=30000)
    p.add_argument("--trees", type=int, default=100)
    p.add_argument("--models", nargs="*", default=list(GRIDS))
    p.add_argument("--final-test", action="store_true")
    p.add_argument("--out", default="phase3_out")
    a = p.parse_args()

    out = Path(a.out) / a.dataset
    out.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s",
                        handlers=[logging.StreamHandler(),
                                  logging.FileHandler(out / "training.log")])
    log = logging.getLogger("train")

    def read(split):
        df = pd.read_parquet(Path(a.data_dir) / f"{a.prefix}{split}.parquet")
        return df.drop(columns=[c for c in a.drop if c in df.columns])

    train, val = read("train"), read("val")
    features = [c for c in train.columns if c != a.label]
    tune = capped_sample(train, a.label, a.tune_cap)

    for kind in a.models:
        trials = []
        for params in GRIDS[kind]:
            m = KnownAttackModel(kind, trees=a.trees, **params).fit(tune[features], tune[a.label])
            f1 = evaluate(val[a.label], m.predict_proba(val[features]), m.classes)["macro"]["f1-score"]
            trials.append({**params, "val_macro_f1": f1})
            log.info("%s %s macro F1 %.4f", kind, params, f1)
        best = max(trials, key=lambda t: t["val_macro_f1"])
        params = {k: best[k] for k in ("max_depth", "weighting")}

        start = time.time()
        model = KnownAttackModel(kind, trees=a.trees, **params).fit(train[features], train[a.label])
        train_seconds = time.time() - start
        model_path = out / f"{kind}.joblib"
        model.save(model_path)

        splits = {"validation": val}
        if a.final_test:
            splits["test"] = read("test")
        results = {}
        for name, data in splits.items():
            start = time.time()
            proba = model.predict_proba(data[features])
            latency = (time.time() - start) / len(data) * 1000 * 1000
            y = data[a.label].to_numpy().astype(str)
            np.savez_compressed(out / f"{kind}_{name}_predictions.npz", y_true=y,
                                proba=proba.astype("float32"), classes=model.classes.astype(str))
            results[name] = evaluate(y, proba.astype("float32"), model.classes)
            results[name]["ms_per_1000_rows"] = latency

        head = val[features].head(100)
        head.to_parquet(out / "check.parquet")
        code = (f"import sys; sys.path.insert(0, r'{SRC}'); import pandas as pd; "
                "from acd.models.known import KnownAttackModel as K; "
                f"print('|'.join(K.load(r'{model_path}').predict(pd.read_parquet(r'{out / 'check.parquet'}'))))")
        fresh = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True)
        reload_ok = fresh.stdout.strip().split("|") == [str(v) for v in model.predict(head)]
        (out / "check.parquet").unlink()

        report = {
            "dataset": a.dataset, "model": kind, "params": params, "trees": a.trees,
            "seed": model.seed, "features": features,
            "rows": {"train": len(train), "validation": len(val), "tuning": len(tune)},
            "trials": trials, "train_seconds": train_seconds,
            "model_mb": model_path.stat().st_size / 1e6, "reload_check": reload_ok,
            "versions": {"python": platform.python_version(), "sklearn": sklearn.__version__},
            "limitations": ["random split, not time based", "only classes seen in training"],
            "results": results,
        }
        (out / f"{kind}_report.json").write_text(json.dumps(report, indent=2))
        for name, r in results.items():
            log.info("%s %s: accuracy %.4f macro F1 %.4f weighted F1 %.4f", kind, name,
                     r["accuracy"], r["macro"]["f1-score"], r["weighted"]["f1-score"])
        log.info("%s train %.0fs size %.1fMB reload_ok %s", kind, train_seconds,
                 report["model_mb"], reload_ok)


if __name__ == "__main__":
    main()
