# Phase 4 results: cicddos2019 (val data)

13 leave-one-attack-out experiments.

## Mean over experiments
| Method | AUROC | AUPR | Recall | Precision | Benign FPR |
|---|---|---|---|---|---|
| autoencoder | 0.501 | 0.098 | 0.070 | 0.093 | 0.008 |
| epistemic | 0.823 | 0.256 | 0.379 | 0.236 | 0.023 |
| gmm | 0.746 | 0.220 | 0.321 | 0.195 | 0.075 |
| isolation_forest | 0.536 | 0.109 | 0.098 | 0.070 | 0.045 |
| low_confidence | 0.681 | 0.126 | 0.113 | 0.089 | 0.001 |
| shap_error | 0.794 | 0.251 | 0.390 | 0.224 | 0.132 |

## Four-way policy per withheld class
| Withheld | Unknown recall | Unknown precision | Passed as benign | Benign flagged unknown | Known macro F1 |
|---|---|---|---|---|---|
| DNS | 0.220 | 0.167 | 0.000 | 0.017 | 0.840 |
| LDAP | 0.045 | 0.012 | 0.000 | 0.027 | 0.832 |
| MSSQL | 0.260 | 0.371 | 0.000 | 0.018 | 0.807 |
| NTP | 0.651 | 0.699 | 0.000 | 0.025 | 0.804 |
| NetBIOS | 0.360 | 0.037 | 0.000 | 0.031 | 0.826 |
| Portmap | 0.376 | 0.023 | 0.010 | 0.033 | 0.829 |
| SNMP | 0.094 | 0.060 | 0.000 | 0.025 | 0.812 |
| SSDP | 0.034 | 0.115 | 0.000 | 0.021 | 0.858 |
| Syn | 0.793 | 0.518 | 0.000 | 0.032 | 0.801 |
| TFTP | 0.231 | 0.448 | 0.000 | 0.028 | 0.793 |
| UDP | 0.057 | 0.158 | 0.000 | 0.023 | 0.856 |
| UDPLag | 0.057 | 0.127 | 0.000 | 0.022 | 0.813 |
| WebDDoS | 0.569 | 0.021 | 0.052 | 0.031 | 0.802 |

## Thresholds and protocol
- The withheld class is removed from training and validation data.
- One validation half fits the GMM; the other half sets all thresholds.
- Percentiles are in configs/open_set.yaml; settings are fixed, not tuned per class.
- Rows are capped per class, so precision and AUPR depend on this class mix.
- Uncertainty comes from a small XGBoost ensemble and is only an approximation.
- These results show detection of classes withheld within one dataset.
  They do not prove detection of real zero-day attacks.
