"""Build the Phase 4 report and graphs from saved results. No training needed."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DECISIONS = ["BENIGN", "KNOWN_ATTACK", "UNKNOWN_SUSPICIOUS", "UNCERTAIN_REVIEW"]
GROUPS = ["benign", "known_attack", "unknown"]
BENIGN_NAMES = {"Benign", "BENIGN", "BenignTraffic"}

METHOD = """# Phase 4 Report: Unknown Attack and Open-Set Detection

## Method
- Leave one attack class out. It is removed from training and validation rows.
- Rows are capped per class: 5,000 train, 3,000 validation, 5,000 evaluation.
- Classifier: ensemble of 5 XGBoost models (60 rounds, depth 6, subsample 0.8).
- Benign autoencoder: layers 32-16-8-16-32, trained on benign training rows only,
  signed log scaling. Isolation Forest is trained on the same rows for comparison.

## SHAP reconstruction
- Inputs: SHAP values of the predicted class, averaged over the 5 models, bias term removed.
- Features covering 90% of mean absolute SHAP on training rows are kept.
- A second autoencoder learns these vectors from known training rows.
  Its mean squared error is the SHAP reconstruction error.

## Uncertainty
- Epistemic = entropy of the mean probability minus the mean entropy of the members.
- Aleatoric = mean entropy of the members.
- Limitation: 5 boosted models on subsamples only approximate Bayesian uncertainty.

## GMM
- Inputs: log SHAP error and log epistemic uncertainty, standardised.
- Fitted on one random half of known validation rows. 1 to 6 components, chosen by BIC.
- Score: negative log likelihood.

## Thresholds and decision policy
Thresholds use the other validation half only:
- unknown score (GMM) and each single method: 95th percentile of known rows
- anomaly (autoencoder): 95th percentile of benign rows
- confidence: 5th percentile of correctly classified rows

| Condition (checked in this order) | Decision |
|---|---|
| unknown score high, and predicted attack or anomalous | UNKNOWN_SUSPICIOUS |
| unknown score high, predicted benign, not anomalous | UNCERTAIN_REVIEW |
| low confidence, or predicted benign but anomalous | UNCERTAIN_REVIEW |
| predicted benign | BENIGN |
| otherwise | KNOWN_ATTACK with class |

The system abstains (UNCERTAIN_REVIEW) when the signals disagree or confidence is low.
Lower thresholds find more unknown attacks but raise false alarms on known traffic;
higher thresholds do the opposite. The percentiles are set in configs/open_set.yaml.
"""

END = """
## What these results establish
They measure detection of attack classes hidden from training, inside one dataset.
They do not show that real zero-day attacks will be detected. UNKNOWN_SUSPICIOUS means
"needs attention", not a confirmed attack.

## Not done
- CICIoT2023 leave-one-attack-out experiments (33 classes) were not run (Colab limits).
- Phase 4 model files were not saved from Colab. The code and seed can train them again.
- No cross-dataset test. Splits are random, not time based.
"""


def main():
    lines = [METHOD, "## Results"]
    for folder in sorted((ROOT / "reports" / "results" / "phase4").iterdir()):
        files = sorted(f for f in folder.glob("*.json"))
        if not files:
            continue
        results = [json.loads(f.read_text(encoding="utf-8-sig")) for f in files]
        table = pd.DataFrame([{"method": m, **v} for r in results for m, v in r["methods"].items()])
        means = table.groupby("method")[["auroc", "aupr", "recall", "precision", "benign_fpr"]].mean()
        matrix = pd.DataFrame(0, index=GROUPS, columns=DECISIONS)
        for r in results:
            for g in GROUPS:
                for d in DECISIONS:
                    matrix.loc[g, d] += r["policy"]["confusion"][g][d]
        share = matrix.div(matrix.sum(axis=1).clip(lower=1), axis=0)
        latency = np.mean([r["ms_per_1000_rows"] for r in results])
        seconds = np.mean([r["train_seconds"] for r in results])

        lines += [f"\n### {folder.name} ({len(results)} experiments)",
                  "\n| Method | AUROC | AUPR | Recall | Precision | Benign FPR |", "|---|---|---|---|---|---|"]
        lines += [f"| {m} | " + " | ".join(f"{x:.3f}" for x in v) + " |" for m, v in means.iterrows()]
        lines += ["\nOpen-set confusion matrix (share of each true group, all experiments added):",
                  "\n| True group | " + " | ".join(DECISIONS) + " |", "|" + "---|" * 5]
        lines += [f"| {g} | " + " | ".join(f"{x:.3f}" for x in share.loc[g]) + " |" for g in GROUPS]
        lines += ["\n| Withheld | Unknown recall | Unknown precision | Passed as benign | Known macro F1 |",
                  "|---|---|---|---|---|"]
        for r in results:
            q = r["policy"]
            lines.append(f"| {r['withheld']} | {q['unknown_recall']:.3f} | {q['unknown_precision']:.3f} | "
                         f"{q['unknown_passed_as_benign']:.3f} | {r['known_macro_f1']:.3f} |")
        lines.append(f"\nDetection time: {latency:.0f} ms per 1,000 rows. "
                     f"Training time: {seconds:.0f} s per experiment.")

        pooled = {m: {g: [] for g in GROUPS} for m in ("autoencoder", "shap_error")}
        for f, r in zip(files, results):
            saved = np.load(f.with_name(f.stem + "_scores.npz"))
            y = saved["y_true"]
            unknown = y == r["withheld"]
            benign = np.isin(y, list(BENIGN_NAMES))
            masks = {"benign": benign, "known_attack": ~benign & ~unknown, "unknown": unknown}
            for m in pooled:
                for g in GROUPS:
                    pooled[m][g].append(saved[m][masks[g]])
        fig, axes = plt.subplots(1, 2, figsize=(12, 4))
        for ax, m in zip(axes, pooled):
            for g in GROUPS:
                values = np.log10(np.concatenate(pooled[m][g]) + 1e-12)
                ax.hist(values, bins=60, density=True, histtype="step", label=g)
            ax.set_title(f"{m} reconstruction error")
            ax.set_xlabel("log10 error")
            ax.legend()
        fig.suptitle(folder.name + " (pooled over experiments)")
        fig.tight_layout()
        graph = f"phase4_{folder.name}_errors.png"
        fig.savefig(ROOT / "reports" / "graphs" / graph, dpi=120)
        plt.close(fig)
        lines.append(f"\n![error distributions](../reports/graphs/{graph})")
        print(folder.name, len(results), "experiments | mean AUROC:",
              {m: round(float(v), 3) for m, v in means["auroc"].items()})

    lines.append(END)
    (ROOT / "docs" / "phase4_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("Saved docs/phase4_report.md")


if __name__ == "__main__":
    main()
