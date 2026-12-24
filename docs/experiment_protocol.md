# Experiment Protocol (planned, not yet run)

## Datasets
NF-ToN-IoT, CICIoT2023, CIC-DDoS2019. Exact versions are recorded before use.

## Order of work
1. Remove invalid rows and exact duplicates.
2. Hold out one attack class completely (leave-one-attack-out).
3. Split the other data: 70% train, 15% validation, 15% test.
4. Fit scaling, winsorizing and feature selection on training data only.
5. Train models on training data.
6. Choose settings and thresholds on validation data only.
7. Evaluate once on test data and the held-out attack.

## Leakage checks
- No identical row in two splits.
- Use time or device based splits where the dataset allows it.
- Remove IP addresses, timestamps and other identifiers from model features.
- Oversampling, if used, happens on training data only.

## Seeds and threshold
- Five seeds: 42, 43, 44, 45, 46.
- Starting threshold: 95th percentile of validation scores for known attacks.

## Metrics
AUROC, macro F1, precision, recall, false positive rate. Report mean and standard deviation.

## Rule
No final model training until the dataset report is approved.
