# CICIoT2023 Quality Report

Source: Kaggle copy (madhavmalhotra/unb-cic-iot-dataset), not the official download.

- CSV files: 169
- Rows: 46,686,579
- Classes: 34 (33 attacks and benign)
- Feature columns: 46, plus label
- Missing or infinite values: none
- Values too large for float32: none
- Negative values: none
- Constant features: none
- Near-constant (99.9%): Drate, ece_flag_number, cwr_flag_number, DNS, Telnet, SMTP, SSH, IRC, DHCP, ARP, IPv, LLC
- Duplicate rows: 34
- Unique rows: 46,686,545
- Rows with conflicting labels: 0
- Class imbalance: largest 7,200,504 (DDoS-ICMP_Flood), smallest 1,252 (Uploading_Attack)

Split: not yet created.

## Split (update)
- Sampled up to about 100,000 rows per class, all rows for smaller classes
- Unique rows after sampling: 2,382,141, all 34 classes
- Stratified 70/15/15 split, seed 42
- Shared rows between train, validation and test: 0
- Limitation: large classes are sampled, so class proportions differ from the full dataset
