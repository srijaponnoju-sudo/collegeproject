"""Rebuild the sampled CIC-DDoS2019 split in Colab (same method and seed as Phase 2)."""
import glob

import kagglehub
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

p = kagglehub.dataset_download("rodrigorosasilva/cic-ddos2019-30gb-full-dataset-csv-files")
paths = sorted(glob.glob(p + "/**/*.csv", recursive=True))
drop = {"Unnamed: 0", "Flow ID", "Source IP", "Source Port", "Destination IP",
        "Destination Port", "Timestamp", "SimillarHTTP", "Inbound", "Fwd Header Length.1.1"}
url = ("https://raw.githubusercontent.com/srijaponnoju-sudo/collegeproject/main/"
       "reports/results/cicddos2019_unique.csv")
counts = pd.read_csv(url, index_col=0)["original"]
frac = (100_000 / counts).clip(upper=1.0)
rng = np.random.default_rng(42)

feats, sample = None, []
for n, fp in enumerate(paths, 1):
    for c in pd.read_csv(fp, usecols=lambda x: x.strip() not in drop,
                         chunksize=500_000, low_memory=False):
        c.columns = c.columns.str.strip()
        lab = (c.pop("Label").str.strip().str.replace("DrDoS_", "", regex=False)
               .replace({"UDP-lag": "UDPLag"}))
        x = c.apply(pd.to_numeric, errors="coerce").astype("float64")
        feats = feats or list(x.columns)
        x = x[feats]
        keep = rng.random(len(x)) < lab.map(frac).to_numpy()
        sample.append(x[keep].assign(label=lab[keep].to_numpy()))
    print("read", n, "of", len(paths), flush=True)

data = pd.concat(sample, ignore_index=True).drop_duplicates(subset=feats, ignore_index=True)
del sample
print("Sampled unique rows:", len(data), "(Phase 2 had 400451)")
train, rest = train_test_split(data, test_size=0.30, stratify=data["label"], random_state=42)
val, test = train_test_split(rest, test_size=0.50, stratify=rest["label"], random_state=42)
for name, part in {"train": train, "val": val, "test": test}.items():
    part.to_parquet(f"/content/ddos_{name}.parquet", index=False)
