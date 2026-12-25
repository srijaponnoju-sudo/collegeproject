# CIC-DDoS2019 Quality Report

Source: Kaggle copy (rodrigorosasilva/cic-ddos2019-30gb-full-dataset-csv-files), not the official download.
Licence: redistribution allowed with citation of the dataset and paper (UNB CIC).

- Files: 18 (two capture days)
- Rows: 70,427,637
- Features checked: 78 (IDs, IP addresses, ports, timestamp, Inbound removed)
- Duplicate rows: 60,252,813
- Unique feature and label rows: 10,174,824
- Entries with conflicting labels: 506,550
- Missing values: Flow Bytes/s
- Infinite values: Flow Bytes/s, Flow Packets/s
- Negative values: header length, initial window and segment size columns
- Constant features: 12, near-constant: 6
- Label mapping (our choice): DrDoS_X merged with X, UDP-lag merged with UDPLag

## Split
- Up to about 100,000 raw rows sampled per class, then duplicates removed
- 400,451 rows, stratified 70/15/15, seed 42, shared rows: 0
- Limitations: sampling before deduplication leaves some classes small;
  for conflicting rows in the sample, only the first label was kept
- Before training: handle infinite and missing values using training data only
