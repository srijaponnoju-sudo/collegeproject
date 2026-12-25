"""One-time test-set evaluation of the models already chosen on validation data."""
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from acd.models.known import KnownAttackModel, evaluate  # noqa: E402

SETS = {"nf_ton_iot_v2": ("", "Attack", "nf"),
        "ciciot2023": ("cic_", "label", "cic"),
        "cicddos2019": ("ddos_", "label", "ddos")}

dataset = sys.argv[1]
data_dir = Path(sys.argv[2] if len(sys.argv) > 2 else "/content")
prefix, label, short = SETS[dataset]
folder = ROOT / "reports" / "results" / "phase3" / dataset
out = data_dir / "final_out"
out.mkdir(parents=True, exist_ok=True)


def read(split):
    df = pd.read_parquet(data_dir / f"{prefix}{split}.parquet")
    return df.drop(columns=["Label"], errors="ignore")


val, test = read("val"), read("test")
for path in sorted(folder.glob("*_report.json")):
    run = path.stem.replace("_report", "")
    report = json.loads(path.read_text(encoding="utf-8-sig"))
    if "test" in report["results"]:
        print(run, "already tested, skipped")
        continue
    kind, features = report["model"], report["features"]
    saved = [ROOT / "models" / "trained" / f"p3_{short}_{'rf' if kind == 'random_forest' else kind}.joblib",
             data_dir / "phase3_out" / dataset / f"{kind}.joblib"]
    found = next((p for p in saved if p.is_file()), None)
    if found:
        model = KnownAttackModel.load(found)
    else:
        print(run, "model file not found, training again with the same settings", flush=True)
        train = read("train")
        model = KnownAttackModel(kind, trees=report["trees"], seed=report["seed"],
                                 **report["params"]).fit(train[features], train[label])
        del train

    y_val = val[label].to_numpy().astype(str)
    now = evaluate(y_val, model.predict_proba(val[features]).astype("float32"), model.classes)
    before = report["results"]["validation"]["macro"]["f1-score"]
    if abs(now["macro"]["f1-score"] - before) > 0.002:
        sys.exit(f"{run}: validation score differs ({now['macro']['f1-score']:.4f} vs {before:.4f}). "
                 "Test set not used.")

    start = time.time()
    proba = model.predict_proba(test[features]).astype("float32")
    latency = (time.time() - start) / len(test) * 1000 * 1000
    y = test[label].to_numpy().astype(str)
    np.savez_compressed(out / f"{run}_test_predictions.npz", y_true=y, proba=proba,
                        classes=model.classes.astype(str))
    result = evaluate(y, proba, model.classes)
    result["ms_per_1000_rows"] = latency
    report["results"]["test"] = result
    (out / f"{run}_report.json").write_text(json.dumps(report, indent=2))
    print(f"{run} TEST: accuracy {result['accuracy']:.4f} macro F1 "
          f"{result['macro']['f1-score']:.4f} | validation was {before:.4f}", flush=True)
