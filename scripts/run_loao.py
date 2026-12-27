"""Leave-one-attack-class-out experiments. Finished experiments are skipped on rerun."""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import yaml
from sklearn.metrics import average_precision_score, f1_score, roc_auc_score

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from acd.detection.open_set import OpenSetDetector  # noqa: E402
from acd.detection.policy import BENIGN, KNOWN, REVIEW, UNKNOWN, decide  # noqa: E402

SETS = {"nf_ton_iot_v2": ("", "Attack", "Benign"),
        "ciciot2023": ("cic_", "label", "BenignTraffic"),
        "cicddos2019": ("ddos_", "label", "BENIGN")}
METHODS = ["low_confidence", "autoencoder", "isolation_forest", "shap_error", "epistemic", "gmm"]
DECISIONS = [BENIGN, KNOWN, UNKNOWN, REVIEW]


def capped(df, label, cap, seed):
    return pd.concat([g.sample(min(len(g), cap), random_state=seed)
                      for _, g in df.groupby(label)], ignore_index=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--dataset", required=True, choices=list(SETS))
    p.add_argument("--data-dir", default="/content")
    p.add_argument("--split", default="val", choices=["val", "test"])
    p.add_argument("--attacks", nargs="*")
    p.add_argument("--cap-train", type=int, default=5000)
    p.add_argument("--cap-val", type=int, default=3000)
    p.add_argument("--cap-eval", type=int, default=5000)
    p.add_argument("--min-rows", type=int, default=20)
    a = p.parse_args()

    cfg = yaml.safe_load((ROOT / "configs" / "open_set.yaml").read_text())
    seed = cfg["seed"]
    prefix, label, benign = SETS[a.dataset]
    out = Path(a.data_dir) / "phase4_out" / f"{a.dataset}_{a.split}"
    out.mkdir(parents=True, exist_ok=True)

    def read(split):
        df = pd.read_parquet(Path(a.data_dir) / f"{prefix}{split}.parquet")
        return df.drop(columns=["Label"], errors="ignore")

    train = capped(read("train"), label, a.cap_train, seed)
    full_val = read("val")
    val = capped(full_val, label, a.cap_val, seed)
    ev = capped(full_val if a.split == "val" else read("test"), label, a.cap_eval, seed)
    features = [c for c in train.columns if c != label]
    rows = ev[label].value_counts()
    attacks = a.attacks or [c for c in sorted(rows.index) if c != benign and rows[c] >= a.min_rows]

    for held in attacks:
        safe = held.replace("/", "_").replace(" ", "_")
        result_file = out / f"{safe}.json"
        if result_file.exists():
            print(held, "already done")
            continue
        start = time.time()
        tr, va = train[train[label] != held], val[val[label] != held]
        model = OpenSetDetector(benign, cfg).fit(tr[features], tr[label], va[features], va[label])
        train_seconds = time.time() - start

        start = time.time()
        s = model.scores(ev[features])
        latency = (time.time() - start) / len(ev) * 1000 * 1000
        y = ev[label].to_numpy()
        unknown, is_benign = y == held, y == benign
        methods = {}
        for m in METHODS:
            flag = s[m] > model.limits[m]
            methods[m] = {"auroc": float(roc_auc_score(unknown, s[m])),
                          "aupr": float(average_precision_score(unknown, s[m])),
                          "recall": float(flag[unknown].mean()),
                          "precision": float(unknown[flag].mean()) if flag.any() else 0.0,
                          "benign_fpr": float(flag[is_benign].mean())}
        d = decide(s["predicted"], s["confidence"], s["gmm"], s["autoencoder"],
                   model.policy_limits, benign)
        group = np.where(unknown, "unknown", np.where(is_benign, "benign", "known_attack"))
        matrix = {g: {k: int(((group == g) & (d == k)).sum()) for k in DECISIONS}
                  for g in ("benign", "known_attack", "unknown")}
        flagged = d == UNKNOWN
        result = {
            "withheld": held, "split": a.split, "seed": seed, "config": cfg,
            "train_classes": {str(k): int(v) for k, v in tr[label].value_counts().items()},
            "eval_rows": {str(k): int(v) for k, v in rows_of(y).items()},
            "methods": methods,
            "policy": {"unknown_recall": float(flagged[unknown].mean()),
                       "unknown_precision": float(unknown[flagged].mean()) if flagged.any() else 0.0,
                       "benign_flagged_unknown": float(flagged[is_benign].mean()),
                       "unknown_passed_as_benign": float((d[unknown] == BENIGN).mean()),
                       "confusion": matrix},
            "known_macro_f1": float(f1_score(y[~unknown], s["predicted"][~unknown],
                                             labels=model.classes, average="macro",
                                             zero_division=0)),
            "limits": model.limits, "policy_limits": model.policy_limits,
            "shap_features": [features[i] for i in model.keep],
            "gmm": {"components": int(model.gmm.n_components), "covariance": model.gmm.covariance_type},
            "mean_uncertainty": {k: float(np.mean(s[k])) for k in ("epistemic", "aleatoric")},
            "train_seconds": train_seconds, "ms_per_1000_rows": latency,
        }
        np.savez_compressed(out / f"{safe}_scores.npz", y_true=y.astype(str), decision=d.astype(str),
                            predicted=s["predicted"].astype(str),
                            **{m: s[m].astype("float32") for m in METHODS})
        model.save(out / f"{safe}.joblib")
        result_file.write_text(json.dumps(result, indent=2))
        print(f"{held}: GMM AUROC {methods['gmm']['auroc']:.3f} | unknown recall "
              f"{result['policy']['unknown_recall']:.3f} | {time.time() - start:.0f}s", flush=True)
    summarise(out, a.dataset, a.split)


def rows_of(y):
    names, counts = np.unique(y, return_counts=True)
    return dict(zip(names, counts))


def summarise(out, dataset, split):
    results = [json.loads(f.read_text()) for f in sorted(out.glob("*.json"))]
    table = pd.DataFrame([{"withheld": r["withheld"], "method": m, **v}
                          for r in results for m, v in r["methods"].items()])
    table.to_csv(out / "per_experiment.csv", index=False)
    means = table.groupby("method")[["auroc", "aupr", "recall", "precision", "benign_fpr"]].mean()
    means.to_csv(out / "aggregate.csv")
    lines = [f"# Phase 4 results: {dataset} ({split} data)",
             f"\n{len(results)} leave-one-attack-out experiments.",
             "\n## Mean over experiments",
             "| Method | AUROC | AUPR | Recall | Precision | Benign FPR |", "|---|---|---|---|---|---|"]
    for m, v in means.iterrows():
        lines.append(f"| {m} | " + " | ".join(f"{x:.3f}" for x in v) + " |")
    lines += ["\n## Four-way policy per withheld class",
              "| Withheld | Unknown recall | Unknown precision | Passed as benign | "
              "Benign flagged unknown | Known macro F1 |", "|---|---|---|---|---|---|"]
    for r in results:
        q = r["policy"]
        lines.append(f"| {r['withheld']} | {q['unknown_recall']:.3f} | {q['unknown_precision']:.3f} | "
                     f"{q['unknown_passed_as_benign']:.3f} | {q['benign_flagged_unknown']:.3f} | "
                     f"{r['known_macro_f1']:.3f} |")
    lines += ["\n## Thresholds and protocol",
              "- The withheld class is removed from training and validation data.",
              "- One validation half fits the GMM; the other half sets all thresholds.",
              "- Percentiles are in configs/open_set.yaml; settings are fixed, not tuned per class.",
              "- Rows are capped per class, so precision and AUPR depend on this class mix.",
              "- Uncertainty comes from a small XGBoost ensemble and is only an approximation.",
              "- These results show detection of classes withheld within one dataset.",
              "  They do not prove detection of real zero-day attacks."]
    (out / "summary.md").write_text("\n".join(lines) + "\n")
    print(means.round(3).to_string())


if __name__ == "__main__":
    main()
