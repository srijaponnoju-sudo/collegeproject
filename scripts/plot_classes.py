"""Draw class distribution graphs from the saved split metadata."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

for path in sorted((ROOT / "data" / "metadata").glob("*_split.json")):
    counts = pd.DataFrame(json.loads(path.read_text(encoding="utf-8-sig"))["counts"])
    total = counts.sum(axis=1).sort_values()
    name = path.stem.replace("_split", "")
    plt.figure(figsize=(9, max(4, 0.3 * len(total))))
    total.plot.barh(logx=True)
    plt.title(f"{name}: rows per class in the split (log scale)")
    plt.tight_layout()
    out = ROOT / "reports" / "graphs" / f"{name}_classes.png"
    plt.savefig(out, dpi=120)
    plt.close()
    print("Saved", out.name)
