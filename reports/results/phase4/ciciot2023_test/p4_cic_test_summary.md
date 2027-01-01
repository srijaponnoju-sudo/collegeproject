# Phase 4 results: ciciot2023 (test data)

1 leave-one-attack-out experiments.

## Mean over experiments
| Method | AUROC | AUPR | Recall | Precision | Benign FPR |
|---|---|---|---|---|---|
| autoencoder | 0.197 | 0.003 | 0.005 | 0.000 | 0.000 |
| epistemic | 0.947 | 0.077 | 0.464 | 0.041 | 0.101 |
| gmm | 0.776 | 0.017 | 0.156 | 0.013 | 0.163 |
| isolation_forest | 0.235 | 0.003 | 0.000 | 0.000 | 0.011 |
| low_confidence | 0.926 | 0.031 | 0.366 | 0.034 | 0.108 |
| shap_error | 0.827 | 0.014 | 0.120 | 0.011 | 0.015 |

## Four-way policy per withheld class
| Withheld | Unknown recall | Unknown precision | Passed as benign | Benign flagged unknown | Known macro F1 |
|---|---|---|---|---|---|
| XSS | 0.156 | 0.016 | 0.000 | 0.010 | 0.874 |

## Thresholds and protocol
- The withheld class is removed from training and validation data.
- One validation half fits the GMM; the other half sets all thresholds.
- Percentiles are in configs/open_set.yaml; settings are fixed, not tuned per class.
- Rows are capped per class, so precision and AUPR depend on this class mix.
- Uncertainty comes from a small XGBoost ensemble and is only an approximation.
- These results show detection of classes withheld within one dataset.
  They do not prove detection of real zero-day attacks.
