"""Rebuild the sampled CICIoT2023 split in Colab (same method and seed as Phase 2)."""
import glob

import kagglehub
import pandas as pd
from sklearn.model_selection import train_test_split

p = kagglehub.dataset_download("madhavmalhotra/unb-cic-iot-dataset")
csvs = sorted(glob.glob(p + "/**/*.csv", recursive=True))
url = ("https://raw.githubusercontent.com/srijaponnoju-sudo/collegeproject/main/"
       "reports/results/ciciot2023_classes.csv")
counts = pd.read_csv(url, index_col=0)["original"]
frac = (100_000 / counts).clip(upper=1.0)

parts = []
for i, fp in enumerate(csvs):
    c = pd.read_csv(fp)
    for label, g in c.groupby("label"):
        parts.append(g.sample(frac=frac[label], random_state=42 + i))
    if (i + 1) % 20 == 0:
        print("sampled", i + 1, "files", flush=True)

data = pd.concat(parts, ignore_index=True).drop_duplicates(ignore_index=True)
del parts
train, rest = train_test_split(data, test_size=0.30, stratify=data["label"], random_state=42)
val, test = train_test_split(rest, test_size=0.50, stratify=rest["label"], random_state=42)
for name, part in {"train": train, "val": val, "test": test}.items():
    part.to_parquet(f"/content/cic_{name}.parquet", index=False)
    print(name, len(part))
