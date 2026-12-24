# NF-ToN-IoT-v2 Quality Report

Source: Kaggle copy (shahidabbas76/nf-ton-iot-v2-full-dataset), not the official download.
Row count and all 10 class counts match the official UQ page.

- Rows: 16,940,496
- Missing or infinite values: none
- Negative values: none
- Constant or near-constant (99.9%) numeric features: none
- Exact duplicate rows: 0
- Duplicate rows without IP addresses and ports: 14,462,552 (85%)
- Unique rows left: 2,477,944
- Same features with different class: none
- Smallest classes after removing duplicates: backdoor 137, ransomware 559

Decision: remove IP addresses and ports, then remove duplicates before splitting.
