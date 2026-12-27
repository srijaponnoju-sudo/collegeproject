# Phase 4 results: nf_ton_iot_v2 (val data)

9 leave-one-attack-out experiments.

## Mean over experiments
| Method | AUROC | AUPR | Recall | Precision | Benign FPR |
|---|---|---|---|---|---|
| autoencoder | 0.600 | 0.133 | 0.179 | 0.120 | 0.017 |
| epistemic | 0.762 | 0.286 | 0.369 | 0.266 | 0.068 |
| gmm | 0.683 | 0.209 | 0.299 | 0.221 | 0.067 |
| isolation_forest | 0.557 | 0.139 | 0.124 | 0.106 | 0.018 |
| low_confidence | 0.615 | 0.130 | 0.107 | 0.135 | 0.021 |
| shap_error | 0.716 | 0.260 | 0.336 | 0.259 | 0.078 |

## Four-way policy per withheld class
| Withheld | Unknown recall | Unknown precision | Passed as benign | Benign flagged unknown | Known macro F1 |
|---|---|---|---|---|---|
| backdoor | 0.810 | 0.011 | 0.048 | 0.014 | 0.781 |
| ddos | 0.525 | 0.697 | 0.003 | 0.015 | 0.770 |
| dos | 0.028 | 0.098 | 0.004 | 0.015 | 0.817 |
| injection | 0.164 | 0.409 | 0.002 | 0.014 | 0.815 |
| mitm | 0.058 | 0.047 | 0.134 | 0.014 | 0.825 |
| password | 0.150 | 0.381 | 0.004 | 0.016 | 0.785 |
| ransomware | 0.512 | 0.026 | 0.036 | 0.015 | 0.767 |
| scanning | 0.061 | 0.182 | 0.513 | 0.017 | 0.783 |
| xss | 0.027 | 0.095 | 0.002 | 0.014 | 0.797 |

## Thresholds and protocol
- The withheld class is removed from training and validation data.
- One validation half fits the GMM; the other half sets all thresholds.
- Percentiles are in configs/open_set.yaml; settings are fixed, not tuned per class.
- Rows are capped per class, so precision and AUPR depend on this class mix.
- Uncertainty comes from a small XGBoost ensemble and is only an approximation.
- These results show detection of classes withheld within one dataset.
  They do not prove detection of real zero-day attacks.
