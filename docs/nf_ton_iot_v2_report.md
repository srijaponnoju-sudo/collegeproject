# NF-ToN-IoT-v2 Quality Report

Source: Kaggle copy (shahidabbas76/nf-ton-iot-v2-full-dataset), not the official download.
Row count and all 10 class counts match the official UQ page.

## Quality
- Rows: 16,940,496
- Missing or infinite values: none
- Negative values: none
- Constant or near-constant (99.9%) numeric features: none
- Exact duplicate rows: 0
- Duplicate rows without IP addresses and ports: 14,462,552 (85%)
- Unique rows left: 2,477,944
- Same features with different class: none
- Smallest classes: backdoor 137, ransomware 559

## Huge values
SRC_TO_DST_SECOND_BYTES and DST_TO_SRC_SECOND_BYTES contain values too large for float32.
They are capped at the 99.9th percentile of normal training values
(1.4e10 and 1.28e9 in the xss-hidden run).

## Split and leakage audit
- Stratified random 70/15/15 split, seed 42
- IP addresses and ports removed, duplicates removed before splitting
- Shared rows between train, validation and test: 0
- Label and Attack are not used as features
- Capping limits come from training data only
- Limitation: no timestamps, so no time-based split

## Baseline on validation data (xss hidden)
| Model | Macro F1 (known) | xss AUROC | xss detected | Known wrongly flagged |
|---|---|---|---|---|
| Random Forest | 0.775 | 0.882 | 24.6% | 5.0% |
| XGBoost | 0.774 | 0.876 | 33.5% | 5.0% |

Method: score = 1 - highest class probability. The test set is not used yet.
