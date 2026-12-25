"""Rebuild metrics from saved predictions, draw confusion matrices and write the report."""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from acd.models.known import evaluate  # noqa: E402

dataset = sys.argv[1] if len(sys.argv) > 1 else "nf_ton_iot_v2"
folder = ROOT / "reports" / "results" / "phase3" / dataset
summary, details = [], []

for path in sorted(folder.glob("*_predictions.npz")):
    run, split = path.stem.replace("_predictions", "").rsplit("_", 1)
    report = json.loads((folder / f"{run}_report.json").read_text(encoding="utf-8-sig"))
    saved = np.load(path)
    r = evaluate(saved["y_true"], saved["proba"], saved["classes"])
    old = report["results"][split]
    match = abs(r["macro"]["f1-score"] - old["macro"]["f1-score"]) < 1e-6
    name = report["model"]

    cm = np.array(r["confusion_matrix"], dtype=float)
    share = cm / np.maximum(cm.sum(axis=1, keepdims=True), 1)
    plt.figure(figsize=(9, 8))
    plt.imshow(share, cmap="Blues", vmin=0, vmax=1)
    for i in range(len(cm)):
        for j in range(len(cm)):
            if share[i, j] >= 0.01:
                plt.text(j, i, f"{share[i, j]:.2f}", ha="center", va="center", fontsize=7,
                         color="white" if share[i, j] > 0.5 else "black")
    plt.xticks(range(len(cm)), r["classes"], rotation=45, ha="right")
    plt.yticks(range(len(cm)), r["classes"])
    plt.xlabel("Predicted")
    plt.ylabel("True")
    plt.title(f"{dataset} {name} ({split}), share of each true class")
    plt.colorbar()
    plt.tight_layout()
    graph = f"{dataset}_{name}_{split}_confusion.png"
    plt.savefig(ROOT / "reports" / "graphs" / graph, dpi=120)
    plt.close()

    summary.append(
        f"| {name} | {split} | {r['accuracy']:.4f} | {r['macro']['precision']:.4f} | "
        f"{r['macro']['recall']:.4f} | {r['macro']['f1-score']:.4f} | "
        f"{r['weighted']['f1-score']:.4f} | {r['macro_roc_auc']:.4f} | {r['macro_pr_auc']:.4f} | "
        f"{report['train_seconds']:.0f} | {old['ms_per_1000_rows']:.1f} | "
        f"{report['model_mb']:.1f} | {'yes' if match else 'NO'} |")
    details += [f"\n## {name} ({split})",
                f"Parameters: {report['params']}, trees setting {report['trees']}, "
                f"seed {report['seed']}",
                f"\n![confusion matrix](../reports/graphs/{graph})\n",
                "| Class | Precision | Recall | F1 | ROC-AUC | PR-AUC | Rows |",
                "|---|---|---|---|---|---|---|"]
    for c, v in r["per_class"].items():
        details.append(f"| {c} | {v['precision']:.3f} | {v['recall']:.3f} | {v['f1-score']:.3f} | "
                       f"{r['roc_auc'].get(c, float('nan')):.3f} | "
                       f"{r['pr_auc'].get(c, float('nan')):.3f} | {int(v['support'])} |")
    print(name, split, f"macro F1 {r['macro']['f1-score']:.4f}", "| matches saved:", match)

if not summary:
    sys.exit(f"No prediction files found in {folder}")

lines = [f"# Known-Attack Evaluation: {dataset}",
         "\nAll values are computed from saved predictions.",
         f"\nRows: {report['rows']}",
         f"\nFeatures ({len(report['features'])}): {', '.join(report['features'])}",
         "\n| Model | Split | Accuracy | Precision | Recall | Macro F1 | Weighted F1 | "
         "ROC-AUC | PR-AUC | Train s | ms per 1000 rows | MB | Regenerated |",
         "|" + "---|" * 13, *summary, *details,
         "\n## Known limitations",
         "- Random split, not time based.",
         "- Only attack classes seen in training can be predicted.",
         "- Rare classes have few validation rows, so their scores are uncertain.",
         "- Data is a Kaggle copy of the dataset.",
         "- MLP was not tried: it is optional and the tree models were enough for a first baseline."]
out = ROOT / "docs" / f"known_attack_evaluation_{dataset}.md"
out.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("Saved", out.name)
