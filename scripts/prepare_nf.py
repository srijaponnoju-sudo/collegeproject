"""Rebuild the NF-ToN-IoT-v2 split in Colab (same method and seed as Phase 2)."""
import kagglehub
import pandas as pd
from sklearn.model_selection import train_test_split

f = kagglehub.dataset_download("shahidabbas76/nf-ton-iot-v2-full-dataset") + "/NF-ToN-IoT-v2.csv"
ids = ["IPV4_SRC_ADDR", "IPV4_DST_ADDR", "L4_SRC_PORT", "L4_DST_PORT"]
cols = [c for c in pd.read_csv(f, nrows=0).columns if c not in ids]
types = {c: ("str" if c == "Attack" else "float64") for c in cols}

parts = [c.drop_duplicates() for c in pd.read_csv(f, usecols=cols, dtype=types, chunksize=500_000)]
data = pd.concat(parts, ignore_index=True).drop_duplicates(ignore_index=True)
del parts
train, rest = train_test_split(data, test_size=0.30, stratify=data["Attack"], random_state=42)
val, test = train_test_split(rest, test_size=0.50, stratify=rest["Attack"], random_state=42)
for name, part in {"train": train, "val": val, "test": test}.items():
    part.to_parquet(f"/content/{name}.parquet", index=False)
    print(name, len(part))
