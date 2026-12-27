# Phase 4 results: nf_ton_iot_v2 (test data)

9 leave-one-attack-out experiments.

## Mean over experiments
| Method | AUROC | AUPR | Recall | Precision | Benign FPR |
|---|---|---|---|---|---|
| autoencoder | 0.590 | 0.133 | 0.181 | 0.119 | 0.019 |
| epistemic | 0.769 | 0.279 | 0.367 | 0.271 | 0.061 |
| gmm | 0.678 | 0.206 | 0.296 | 0.224 | 0.062 |
| isolation_forest | 0.553 | 0.138 | 0.144 | 0.106 | 0.018 |
| low_confidence | 0.619 | 0.132 | 0.098 | 0.140 | 0.023 |
| shap_error | 0.712 | 0.259 | 0.328 | 0.263 | 0.073 |

## Four-way policy per withheld class
| Withheld | Unknown recall | Unknown precision | Passed as benign | Benign flagged unknown | Known macro F1 |
|---|---|---|---|---|---|
| backdoor | 0.800 | 0.010 | 0.000 | 0.012 | 0.786 |
| ddos | 0.520 | 0.698 | 0.003 | 0.015 | 0.789 |
| dos | 0.027 | 0.095 | 0.003 | 0.011 | 0.837 |
| injection | 0.165 | 0.409 | 0.003 | 0.015 | 0.831 |
| mitm | 0.052 | 0.041 | 0.124 | 0.014 | 0.837 |
| password | 0.146 | 0.381 | 0.002 | 0.017 | 0.800 |
| ransomware | 0.560 | 0.027 | 0.048 | 0.013 | 0.780 |
| scanning | 0.069 | 0.202 | 0.487 | 0.017 | 0.801 |
| xss | 0.032 | 0.108 | 0.002 | 0.013 | 0.812 |

## Thresholds and protocol
- The withheld class is removed from training and validation data.
- One validation half fits the GMM; the other half sets all thresholds.
- Percentiles are in configs/open_set.yaml; settings are fixed, not tuned per class.
- Rows are capped per class, so precision and AUPR depend on this class mix.
- Uncertainty comes from a small XGBoost ensemble and is only an approximation.
- These results show detection of classes withheld within one dataset.
  They do not prove detection of real zero-day attacks.
