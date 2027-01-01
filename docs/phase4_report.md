# Phase 4 Report: Unknown Attack and Open-Set Detection

## Method
- Leave one attack class out. It is removed from training and validation rows.
- Rows are capped per class: 5,000 train, 3,000 validation, 5,000 evaluation.
- Classifier: ensemble of 5 XGBoost models (60 rounds, depth 6, subsample 0.8).
- Benign autoencoder: layers 32-16-8-16-32, trained on benign training rows only,
  signed log scaling. Isolation Forest is trained on the same rows for comparison.

## SHAP reconstruction
- Inputs: SHAP values of the predicted class, averaged over the 5 models, bias term removed.
- Features covering 90% of mean absolute SHAP on training rows are kept.
- A second autoencoder learns these vectors from known training rows.
  Its mean squared error is the SHAP reconstruction error.

## Uncertainty
- Epistemic = entropy of the mean probability minus the mean entropy of the members.
- Aleatoric = mean entropy of the members.
- Limitation: 5 boosted models on subsamples only approximate Bayesian uncertainty.

## GMM
- Inputs: log SHAP error and log epistemic uncertainty, standardised.
- Fitted on one random half of known validation rows. 1 to 6 components, chosen by BIC.
- Score: negative log likelihood.

## Thresholds and decision policy
Thresholds use the other validation half only:
- unknown score (GMM) and each single method: 95th percentile of known rows
- anomaly (autoencoder): 95th percentile of benign rows
- confidence: 5th percentile of correctly classified rows

| Condition (checked in this order) | Decision |
|---|---|
| unknown score high, and predicted attack or anomalous | UNKNOWN_SUSPICIOUS |
| unknown score high, predicted benign, not anomalous | UNCERTAIN_REVIEW |
| low confidence, or predicted benign but anomalous | UNCERTAIN_REVIEW |
| predicted benign | BENIGN |
| otherwise | KNOWN_ATTACK with class |

The system abstains (UNCERTAIN_REVIEW) when the signals disagree or confidence is low.
Lower thresholds find more unknown attacks but raise false alarms on known traffic;
higher thresholds do the opposite. The percentiles are set in configs/open_set.yaml.

## Results

### cicddos2019_test (13 experiments)

| Method | AUROC | AUPR | Recall | Precision | Benign FPR |
|---|---|---|---|---|---|
| autoencoder | 0.500 | 0.098 | 0.067 | 0.092 | 0.007 |
| epistemic | 0.826 | 0.252 | 0.388 | 0.235 | 0.027 |
| gmm | 0.743 | 0.217 | 0.322 | 0.191 | 0.076 |
| isolation_forest | 0.535 | 0.109 | 0.093 | 0.069 | 0.044 |
| low_confidence | 0.685 | 0.126 | 0.117 | 0.090 | 0.001 |
| shap_error | 0.794 | 0.249 | 0.390 | 0.224 | 0.130 |

Open-set confusion matrix (share of each true group, all experiments added):

| True group | BENIGN | KNOWN_ATTACK | UNKNOWN_SUSPICIOUS | UNCERTAIN_REVIEW |
|---|---|---|---|---|
| benign | 0.897 | 0.000 | 0.027 | 0.075 |
| known_attack | 0.000 | 0.855 | 0.048 | 0.097 |
| unknown | 0.000 | 0.688 | 0.256 | 0.057 |

| Withheld | Unknown recall | Unknown precision | Passed as benign | Known macro F1 |
|---|---|---|---|---|
| DNS | 0.187 | 0.140 | 0.000 | 0.838 |
| LDAP | 0.055 | 0.015 | 0.000 | 0.829 |
| MSSQL | 0.257 | 0.364 | 0.000 | 0.800 |
| NetBIOS | 0.473 | 0.047 | 0.000 | 0.813 |
| NTP | 0.657 | 0.703 | 0.000 | 0.788 |
| Portmap | 0.310 | 0.019 | 0.020 | 0.818 |
| SNMP | 0.091 | 0.055 | 0.000 | 0.811 |
| SSDP | 0.030 | 0.101 | 0.000 | 0.851 |
| Syn | 0.793 | 0.523 | 0.000 | 0.796 |
| TFTP | 0.244 | 0.448 | 0.000 | 0.788 |
| UDP | 0.050 | 0.139 | 0.000 | 0.849 |
| UDPLag | 0.061 | 0.127 | 0.000 | 0.808 |
| WebDDoS | 0.655 | 0.024 | 0.034 | 0.797 |

Detection time: 10152 ms per 1,000 rows. Training time: 865 s per experiment.

![error distributions](../reports/graphs/phase4_cicddos2019_test_errors.png)

### cicddos2019_val (13 experiments)

| Method | AUROC | AUPR | Recall | Precision | Benign FPR |
|---|---|---|---|---|---|
| autoencoder | 0.501 | 0.098 | 0.070 | 0.093 | 0.008 |
| epistemic | 0.823 | 0.256 | 0.379 | 0.236 | 0.023 |
| gmm | 0.746 | 0.220 | 0.321 | 0.195 | 0.075 |
| isolation_forest | 0.536 | 0.109 | 0.098 | 0.070 | 0.045 |
| low_confidence | 0.681 | 0.126 | 0.113 | 0.089 | 0.001 |
| shap_error | 0.794 | 0.251 | 0.390 | 0.224 | 0.132 |

Open-set confusion matrix (share of each true group, all experiments added):

| True group | BENIGN | KNOWN_ATTACK | UNKNOWN_SUSPICIOUS | UNCERTAIN_REVIEW |
|---|---|---|---|---|
| benign | 0.897 | 0.001 | 0.026 | 0.077 |
| known_attack | 0.000 | 0.854 | 0.047 | 0.099 |
| unknown | 0.000 | 0.688 | 0.255 | 0.057 |

| Withheld | Unknown recall | Unknown precision | Passed as benign | Known macro F1 |
|---|---|---|---|---|
| DNS | 0.220 | 0.167 | 0.000 | 0.840 |
| LDAP | 0.045 | 0.012 | 0.000 | 0.832 |
| MSSQL | 0.260 | 0.371 | 0.000 | 0.807 |
| NetBIOS | 0.360 | 0.037 | 0.000 | 0.826 |
| NTP | 0.651 | 0.699 | 0.000 | 0.804 |
| Portmap | 0.376 | 0.023 | 0.010 | 0.829 |
| SNMP | 0.094 | 0.060 | 0.000 | 0.812 |
| SSDP | 0.034 | 0.115 | 0.000 | 0.858 |
| Syn | 0.793 | 0.518 | 0.000 | 0.801 |
| TFTP | 0.231 | 0.448 | 0.000 | 0.793 |
| UDP | 0.057 | 0.158 | 0.000 | 0.856 |
| UDPLag | 0.057 | 0.127 | 0.000 | 0.813 |
| WebDDoS | 0.569 | 0.021 | 0.052 | 0.802 |

Detection time: 10137 ms per 1,000 rows. Training time: 866 s per experiment.

![error distributions](../reports/graphs/phase4_cicddos2019_val_errors.png)

### nf_ton_iot_v2_test (9 experiments)

| Method | AUROC | AUPR | Recall | Precision | Benign FPR |
|---|---|---|---|---|---|
| autoencoder | 0.590 | 0.133 | 0.181 | 0.119 | 0.019 |
| epistemic | 0.769 | 0.279 | 0.367 | 0.271 | 0.061 |
| gmm | 0.678 | 0.206 | 0.296 | 0.224 | 0.062 |
| isolation_forest | 0.553 | 0.138 | 0.144 | 0.106 | 0.018 |
| low_confidence | 0.619 | 0.132 | 0.098 | 0.140 | 0.023 |
| shap_error | 0.712 | 0.259 | 0.328 | 0.263 | 0.073 |

Open-set confusion matrix (share of each true group, all experiments added):

| True group | BENIGN | KNOWN_ATTACK | UNKNOWN_SUSPICIOUS | UNCERTAIN_REVIEW |
|---|---|---|---|---|
| benign | 0.788 | 0.083 | 0.014 | 0.115 |
| known_attack | 0.002 | 0.858 | 0.046 | 0.094 |
| unknown | 0.072 | 0.639 | 0.160 | 0.128 |

| Withheld | Unknown recall | Unknown precision | Passed as benign | Known macro F1 |
|---|---|---|---|---|
| backdoor | 0.800 | 0.010 | 0.000 | 0.786 |
| ddos | 0.520 | 0.698 | 0.003 | 0.789 |
| dos | 0.027 | 0.095 | 0.003 | 0.837 |
| injection | 0.165 | 0.409 | 0.003 | 0.831 |
| mitm | 0.052 | 0.041 | 0.124 | 0.837 |
| password | 0.146 | 0.381 | 0.002 | 0.800 |
| ransomware | 0.560 | 0.027 | 0.048 | 0.780 |
| scanning | 0.069 | 0.202 | 0.487 | 0.801 |
| xss | 0.032 | 0.108 | 0.002 | 0.812 |

Detection time: 8251 ms per 1,000 rows. Training time: 515 s per experiment.

![error distributions](../reports/graphs/phase4_nf_ton_iot_v2_test_errors.png)

### nf_ton_iot_v2_val (9 experiments)

| Method | AUROC | AUPR | Recall | Precision | Benign FPR |
|---|---|---|---|---|---|
| autoencoder | 0.600 | 0.133 | 0.179 | 0.120 | 0.017 |
| epistemic | 0.762 | 0.286 | 0.369 | 0.266 | 0.068 |
| gmm | 0.683 | 0.209 | 0.299 | 0.221 | 0.067 |
| isolation_forest | 0.557 | 0.139 | 0.124 | 0.106 | 0.018 |
| low_confidence | 0.615 | 0.130 | 0.107 | 0.135 | 0.021 |
| shap_error | 0.716 | 0.260 | 0.336 | 0.259 | 0.078 |

Open-set confusion matrix (share of each true group, all experiments added):

| True group | BENIGN | KNOWN_ATTACK | UNKNOWN_SUSPICIOUS | UNCERTAIN_REVIEW |
|---|---|---|---|---|
| benign | 0.779 | 0.091 | 0.015 | 0.115 |
| known_attack | 0.002 | 0.859 | 0.045 | 0.093 |
| unknown | 0.077 | 0.639 | 0.160 | 0.125 |

| Withheld | Unknown recall | Unknown precision | Passed as benign | Known macro F1 |
|---|---|---|---|---|
| backdoor | 0.810 | 0.011 | 0.048 | 0.781 |
| ddos | 0.525 | 0.697 | 0.003 | 0.770 |
| dos | 0.028 | 0.098 | 0.004 | 0.817 |
| injection | 0.164 | 0.409 | 0.002 | 0.815 |
| mitm | 0.058 | 0.047 | 0.134 | 0.825 |
| password | 0.150 | 0.381 | 0.004 | 0.785 |
| ransomware | 0.512 | 0.026 | 0.036 | 0.767 |
| scanning | 0.061 | 0.182 | 0.513 | 0.783 |
| xss | 0.027 | 0.095 | 0.002 | 0.797 |

Detection time: 8155 ms per 1,000 rows. Training time: 510 s per experiment.

![error distributions](../reports/graphs/phase4_nf_ton_iot_v2_val_errors.png)

## What these results establish
They measure detection of attack classes hidden from training, inside one dataset.
They do not show that real zero-day attacks will be detected. UNKNOWN_SUSPICIOUS means
"needs attention", not a confirmed attack.

## Not done
- CICIoT2023 leave-one-attack-out experiments (33 classes) were not run (Colab limits).
- Phase 4 model files were not saved from Colab. The code and seed can train them again.
- No cross-dataset test. Splits are random, not time based.

