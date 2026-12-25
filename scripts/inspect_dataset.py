"""Usage: python scripts/inspect_dataset.py FILE --label COLUMN [--max-rows N]"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from acd.data.inspection import load_table, quality_report  # noqa: E402


def main():
    p = argparse.ArgumentParser()
    p.add_argument("file")
    p.add_argument("--label", required=True)
    p.add_argument("--max-rows", type=int)
    p.add_argument("--out", default="reports/results/inspection")
    a = p.parse_args()

    df = load_table(a.file, a.max_rows)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    name = Path(a.file).stem
    report = quality_report(df, a.label)
    (out / f"{name}_quality.json").write_text(json.dumps(report, indent=2))
    df.describe().T.to_csv(out / f"{name}_statistics.csv")
    print(f"Rows: {report['rows']} | Duplicates: {report['duplicate_rows']} | "
          f"Imbalance: {report['imbalance_ratio']:.1f}")
    print(f"Saved to {out}")


if __name__ == "__main__":
    main()
