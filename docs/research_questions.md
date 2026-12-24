# Research Questions

These are our proposed questions. We do not have results yet.

## RQ1: Leakage-safe evaluation
How well does SHAP reconstruction error with uncertainty detect unseen attacks
when all fitting uses training and validation data only?
- Measures: AUROC, macro F1, false positive rate

## RQ2: End-to-end pipeline
How much does performance change when Stage 1 errors are included?
- Measures: change in zero-day recall and false positive rate

## RQ3: Cross-network
How much does performance drop when training on one dataset and testing on another?
- Measures: change in AUROC and macro F1
- Condition: enough compatible features and attack labels must exist
