# Known-Attack Evaluation: cicddos2019

All values are computed from saved predictions.

Rows: {'train': 280315, 'validation': 60068, 'tuning': 207379}

Features (78): Protocol, Flow Duration, Total Fwd Packets, Total Backward Packets, Total Length of Fwd Packets, Total Length of Bwd Packets, Fwd Packet Length Max, Fwd Packet Length Min, Fwd Packet Length Mean, Fwd Packet Length Std, Bwd Packet Length Max, Bwd Packet Length Min, Bwd Packet Length Mean, Bwd Packet Length Std, Flow Bytes/s, Flow Packets/s, Flow IAT Mean, Flow IAT Std, Flow IAT Max, Flow IAT Min, Fwd IAT Total, Fwd IAT Mean, Fwd IAT Std, Fwd IAT Max, Fwd IAT Min, Bwd IAT Total, Bwd IAT Mean, Bwd IAT Std, Bwd IAT Max, Bwd IAT Min, Fwd PSH Flags, Bwd PSH Flags, Fwd URG Flags, Bwd URG Flags, Fwd Header Length, Bwd Header Length, Fwd Packets/s, Bwd Packets/s, Min Packet Length, Max Packet Length, Packet Length Mean, Packet Length Std, Packet Length Variance, FIN Flag Count, SYN Flag Count, RST Flag Count, PSH Flag Count, ACK Flag Count, URG Flag Count, CWE Flag Count, ECE Flag Count, Down/Up Ratio, Average Packet Size, Avg Fwd Segment Size, Avg Bwd Segment Size, Fwd Header Length.1, Fwd Avg Bytes/Bulk, Fwd Avg Packets/Bulk, Fwd Avg Bulk Rate, Bwd Avg Bytes/Bulk, Bwd Avg Packets/Bulk, Bwd Avg Bulk Rate, Subflow Fwd Packets, Subflow Fwd Bytes, Subflow Bwd Packets, Subflow Bwd Bytes, Init_Win_bytes_forward, Init_Win_bytes_backward, act_data_pkt_fwd, min_seg_size_forward, Active Mean, Active Std, Active Max, Active Min, Idle Mean, Idle Std, Idle Max, Idle Min

| Model | Split | Accuracy | Precision | Recall | Macro F1 | Weighted F1 | ROC-AUC | PR-AUC | Train s | ms per 1000 rows | MB | Regenerated |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| random_forest | test | 0.8759 | 0.7880 | 0.7867 | 0.7855 | 0.8746 | 0.9876 | 0.8171 | 80 | 19.1 | 43.3 | yes |
| random_forest | validation | 0.8777 | 0.7927 | 0.7898 | 0.7895 | 0.8762 | 0.9873 | 0.8186 | 80 | 22.2 | 43.3 | yes |
| xgboost | test | 0.8784 | 0.7843 | 0.8228 | 0.7991 | 0.8764 | 0.9910 | 0.8294 | 258 | 73.9 | 2.6 | yes |
| xgboost | validation | 0.8797 | 0.7899 | 0.8239 | 0.8032 | 0.8777 | 0.9910 | 0.8281 | 258 | 62.8 | 2.6 | yes |

## random_forest (test)
Parameters: {'max_depth': 20, 'weighting': 'sqrt'}, trees setting 100, seed 42

![confusion matrix](../reports/graphs/cicddos2019_random_forest_test_confusion.png)

| Class | Precision | Recall | F1 | ROC-AUC | PR-AUC | Rows |
|---|---|---|---|---|---|---|
| BENIGN | 0.998 | 0.999 | 0.999 | 1.000 | 1.000 | 12695 |
| DNS | 0.743 | 0.614 | 0.672 | 0.991 | 0.757 | 1326 |
| LDAP | 0.534 | 0.514 | 0.524 | 0.985 | 0.533 | 471 |
| MSSQL | 0.907 | 0.962 | 0.934 | 0.998 | 0.976 | 3181 |
| NTP | 0.997 | 0.998 | 0.997 | 1.000 | 1.000 | 14083 |
| NetBIOS | 0.788 | 0.758 | 0.773 | 0.992 | 0.807 | 186 |
| Portmap | 0.641 | 0.660 | 0.650 | 0.973 | 0.706 | 100 |
| SNMP | 0.778 | 0.876 | 0.824 | 0.996 | 0.882 | 1118 |
| SSDP | 0.592 | 0.716 | 0.648 | 0.953 | 0.627 | 7201 |
| Syn | 0.973 | 0.958 | 0.965 | 0.999 | 0.995 | 2236 |
| TFTP | 0.999 | 0.997 | 0.998 | 1.000 | 1.000 | 7105 |
| UDP | 0.602 | 0.485 | 0.537 | 0.948 | 0.618 | 6688 |
| UDPLag | 0.871 | 0.806 | 0.837 | 0.991 | 0.925 | 3620 |
| WebDDoS | 0.609 | 0.672 | 0.639 | 1.000 | 0.614 | 58 |

## random_forest (validation)
Parameters: {'max_depth': 20, 'weighting': 'sqrt'}, trees setting 100, seed 42

![confusion matrix](../reports/graphs/cicddos2019_random_forest_validation_confusion.png)

| Class | Precision | Recall | F1 | ROC-AUC | PR-AUC | Rows |
|---|---|---|---|---|---|---|
| BENIGN | 0.998 | 0.999 | 0.999 | 1.000 | 1.000 | 12694 |
| DNS | 0.751 | 0.624 | 0.682 | 0.992 | 0.776 | 1326 |
| LDAP | 0.596 | 0.574 | 0.585 | 0.988 | 0.608 | 470 |
| MSSQL | 0.896 | 0.969 | 0.931 | 0.999 | 0.975 | 3181 |
| NTP | 0.997 | 0.997 | 0.997 | 1.000 | 1.000 | 14084 |
| NetBIOS | 0.785 | 0.726 | 0.754 | 0.985 | 0.781 | 186 |
| Portmap | 0.578 | 0.584 | 0.581 | 0.988 | 0.657 | 101 |
| SNMP | 0.830 | 0.902 | 0.864 | 0.998 | 0.914 | 1117 |
| SSDP | 0.596 | 0.712 | 0.649 | 0.953 | 0.631 | 7201 |
| Syn | 0.971 | 0.961 | 0.966 | 1.000 | 0.996 | 2236 |
| TFTP | 0.999 | 0.997 | 0.998 | 1.000 | 0.999 | 7106 |
| UDP | 0.604 | 0.488 | 0.540 | 0.948 | 0.617 | 6688 |
| UDPLag | 0.866 | 0.815 | 0.840 | 0.990 | 0.926 | 3620 |
| WebDDoS | 0.631 | 0.707 | 0.667 | 0.982 | 0.581 | 58 |

## xgboost (test)
Parameters: {'max_depth': 6, 'weighting': 'sqrt'}, trees setting 100, seed 42

![confusion matrix](../reports/graphs/cicddos2019_xgboost_test_confusion.png)

| Class | Precision | Recall | F1 | ROC-AUC | PR-AUC | Rows |
|---|---|---|---|---|---|---|
| BENIGN | 0.999 | 1.000 | 0.999 | 1.000 | 1.000 | 12695 |
| DNS | 0.731 | 0.632 | 0.678 | 0.992 | 0.770 | 1326 |
| LDAP | 0.555 | 0.624 | 0.587 | 0.995 | 0.602 | 471 |
| MSSQL | 0.919 | 0.941 | 0.930 | 0.999 | 0.976 | 3181 |
| NTP | 0.998 | 0.996 | 0.997 | 1.000 | 1.000 | 14083 |
| NetBIOS | 0.739 | 0.747 | 0.743 | 0.998 | 0.796 | 186 |
| Portmap | 0.603 | 0.760 | 0.673 | 0.998 | 0.760 | 100 |
| SNMP | 0.779 | 0.894 | 0.833 | 0.998 | 0.889 | 1118 |
| SSDP | 0.606 | 0.726 | 0.661 | 0.955 | 0.640 | 7201 |
| Syn | 0.977 | 0.958 | 0.967 | 1.000 | 0.996 | 2236 |
| TFTP | 0.999 | 0.998 | 0.999 | 1.000 | 1.000 | 7105 |
| UDP | 0.623 | 0.470 | 0.536 | 0.949 | 0.629 | 6688 |
| UDPLag | 0.817 | 0.843 | 0.829 | 0.992 | 0.928 | 3620 |
| WebDDoS | 0.635 | 0.931 | 0.755 | 1.000 | 0.626 | 58 |

## xgboost (validation)
Parameters: {'max_depth': 6, 'weighting': 'sqrt'}, trees setting 100, seed 42

![confusion matrix](../reports/graphs/cicddos2019_xgboost_validation_confusion.png)

| Class | Precision | Recall | F1 | ROC-AUC | PR-AUC | Rows |
|---|---|---|---|---|---|---|
| BENIGN | 0.999 | 0.999 | 0.999 | 1.000 | 1.000 | 12694 |
| DNS | 0.739 | 0.655 | 0.694 | 0.993 | 0.794 | 1326 |
| LDAP | 0.599 | 0.655 | 0.626 | 0.996 | 0.676 | 470 |
| MSSQL | 0.911 | 0.941 | 0.926 | 0.999 | 0.976 | 3181 |
| NTP | 0.999 | 0.996 | 0.997 | 1.000 | 1.000 | 14084 |
| NetBIOS | 0.746 | 0.742 | 0.744 | 0.995 | 0.737 | 186 |
| Portmap | 0.590 | 0.713 | 0.646 | 0.997 | 0.651 | 101 |
| SNMP | 0.805 | 0.913 | 0.856 | 0.998 | 0.903 | 1117 |
| SSDP | 0.606 | 0.720 | 0.658 | 0.954 | 0.645 | 7201 |
| Syn | 0.974 | 0.965 | 0.969 | 1.000 | 0.997 | 2236 |
| TFTP | 0.999 | 0.998 | 0.999 | 1.000 | 1.000 | 7106 |
| UDP | 0.624 | 0.475 | 0.539 | 0.950 | 0.625 | 6688 |
| UDPLag | 0.820 | 0.849 | 0.834 | 0.992 | 0.931 | 3620 |
| WebDDoS | 0.646 | 0.914 | 0.757 | 1.000 | 0.659 | 58 |

## Known limitations
- Random split, not time based.
- Only attack classes seen in training can be predicted.
- Rare classes have few validation rows, so their scores are uncertain.
- Data is a Kaggle copy of the dataset.
- MLP was not tried: it is optional and the tree models were enough for a first baseline.
