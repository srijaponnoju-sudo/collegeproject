# Known-Attack Evaluation: nf_ton_iot_v2

All values are computed from saved predictions.

Rows: {'train': 1734560, 'validation': 371692, 'tuning': 75839}

Features (39): PROTOCOL, L7_PROTO, IN_BYTES, IN_PKTS, OUT_BYTES, OUT_PKTS, TCP_FLAGS, CLIENT_TCP_FLAGS, SERVER_TCP_FLAGS, FLOW_DURATION_MILLISECONDS, DURATION_IN, DURATION_OUT, MIN_TTL, MAX_TTL, LONGEST_FLOW_PKT, SHORTEST_FLOW_PKT, MIN_IP_PKT_LEN, MAX_IP_PKT_LEN, SRC_TO_DST_SECOND_BYTES, DST_TO_SRC_SECOND_BYTES, RETRANSMITTED_IN_BYTES, RETRANSMITTED_IN_PKTS, RETRANSMITTED_OUT_BYTES, RETRANSMITTED_OUT_PKTS, SRC_TO_DST_AVG_THROUGHPUT, DST_TO_SRC_AVG_THROUGHPUT, NUM_PKTS_UP_TO_128_BYTES, NUM_PKTS_128_TO_256_BYTES, NUM_PKTS_256_TO_512_BYTES, NUM_PKTS_512_TO_1024_BYTES, NUM_PKTS_1024_TO_1514_BYTES, TCP_WIN_MAX_IN, TCP_WIN_MAX_OUT, ICMP_TYPE, ICMP_IPV4_TYPE, DNS_QUERY_ID, DNS_QUERY_TYPE, DNS_TTL_ANSWER, FTP_COMMAND_RET_CODE

| Model | Split | Accuracy | Precision | Recall | Macro F1 | Weighted F1 | ROC-AUC | PR-AUC | Train s | ms per 1000 rows | MB | Regenerated |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| random_forest | test | 0.8850 | 0.8502 | 0.7279 | 0.7702 | 0.8814 | 0.9793 | 0.8184 | 628 | 22.4 | 99.5 | yes |
| random_forest | validation | 0.8854 | 0.8471 | 0.7178 | 0.7627 | 0.8820 | 0.9814 | 0.8126 | 628 | 24.0 | 99.5 | yes |
| xgboost | test | 0.8815 | 0.8517 | 0.7267 | 0.7692 | 0.8781 | 0.9788 | 0.8227 | 679 | 60.2 | 6.1 | yes |
| xgboost | validation | 0.8820 | 0.8478 | 0.7315 | 0.7688 | 0.8788 | 0.9804 | 0.8171 | 679 | 63.9 | 6.1 | yes |

## random_forest (test)
Parameters: {'max_depth': 20, 'weighting': 'none'}, trees setting 100, seed 42

![confusion matrix](../reports/graphs/nf_ton_iot_v2_random_forest_test_confusion.png)

| Class | Precision | Recall | F1 | ROC-AUC | PR-AUC | Rows |
|---|---|---|---|---|---|---|
| Benign | 0.974 | 0.943 | 0.958 | 0.992 | 0.985 | 91977 |
| backdoor | 0.737 | 0.700 | 0.718 | 0.974 | 0.765 | 20 |
| ddos | 0.953 | 0.897 | 0.924 | 0.994 | 0.970 | 37757 |
| dos | 0.766 | 0.814 | 0.789 | 0.977 | 0.869 | 41726 |
| injection | 0.842 | 0.537 | 0.656 | 0.940 | 0.739 | 24435 |
| mitm | 0.933 | 0.364 | 0.524 | 0.970 | 0.444 | 1147 |
| password | 0.856 | 0.813 | 0.834 | 0.990 | 0.929 | 27396 |
| ransomware | 0.920 | 0.821 | 0.868 | 1.000 | 0.940 | 84 |
| scanning | 0.655 | 0.434 | 0.522 | 0.983 | 0.602 | 4078 |
| xss | 0.866 | 0.956 | 0.908 | 0.973 | 0.942 | 143072 |

## random_forest (validation)
Parameters: {'max_depth': 20, 'weighting': 'none'}, trees setting 100, seed 42

![confusion matrix](../reports/graphs/nf_ton_iot_v2_random_forest_validation_confusion.png)

| Class | Precision | Recall | F1 | ROC-AUC | PR-AUC | Rows |
|---|---|---|---|---|---|---|
| Benign | 0.975 | 0.943 | 0.958 | 0.992 | 0.986 | 91976 |
| backdoor | 0.812 | 0.619 | 0.703 | 1.000 | 0.744 | 21 |
| ddos | 0.952 | 0.898 | 0.925 | 0.994 | 0.970 | 37757 |
| dos | 0.767 | 0.815 | 0.790 | 0.977 | 0.869 | 41725 |
| injection | 0.839 | 0.539 | 0.656 | 0.939 | 0.738 | 24436 |
| mitm | 0.930 | 0.357 | 0.516 | 0.966 | 0.439 | 1147 |
| password | 0.854 | 0.815 | 0.834 | 0.990 | 0.929 | 27395 |
| ransomware | 0.815 | 0.786 | 0.800 | 1.000 | 0.905 | 84 |
| scanning | 0.661 | 0.451 | 0.536 | 0.983 | 0.605 | 4078 |
| xss | 0.867 | 0.955 | 0.909 | 0.973 | 0.942 | 143073 |

## xgboost (test)
Parameters: {'max_depth': 8, 'weighting': 'none'}, trees setting 100, seed 42

![confusion matrix](../reports/graphs/nf_ton_iot_v2_xgboost_test_confusion.png)

| Class | Precision | Recall | F1 | ROC-AUC | PR-AUC | Rows |
|---|---|---|---|---|---|---|
| Benign | 0.975 | 0.938 | 0.956 | 0.991 | 0.985 | 91977 |
| backdoor | 0.857 | 0.600 | 0.706 | 0.970 | 0.818 | 20 |
| ddos | 0.955 | 0.894 | 0.924 | 0.994 | 0.969 | 37757 |
| dos | 0.758 | 0.819 | 0.788 | 0.976 | 0.867 | 41726 |
| injection | 0.812 | 0.523 | 0.637 | 0.938 | 0.723 | 24435 |
| mitm | 0.933 | 0.354 | 0.513 | 0.971 | 0.439 | 1147 |
| password | 0.839 | 0.809 | 0.824 | 0.990 | 0.925 | 27396 |
| ransomware | 0.894 | 0.905 | 0.899 | 1.000 | 0.967 | 84 |
| scanning | 0.625 | 0.474 | 0.539 | 0.984 | 0.591 | 4078 |
| xss | 0.866 | 0.951 | 0.906 | 0.973 | 0.942 | 143072 |

## xgboost (validation)
Parameters: {'max_depth': 8, 'weighting': 'none'}, trees setting 100, seed 42

![confusion matrix](../reports/graphs/nf_ton_iot_v2_xgboost_validation_confusion.png)

| Class | Precision | Recall | F1 | ROC-AUC | PR-AUC | Rows |
|---|---|---|---|---|---|---|
| Benign | 0.976 | 0.938 | 0.957 | 0.991 | 0.985 | 91976 |
| backdoor | 0.867 | 0.619 | 0.722 | 0.989 | 0.771 | 21 |
| ddos | 0.955 | 0.896 | 0.924 | 0.994 | 0.969 | 37757 |
| dos | 0.759 | 0.820 | 0.789 | 0.976 | 0.868 | 41725 |
| injection | 0.810 | 0.524 | 0.636 | 0.937 | 0.722 | 24436 |
| mitm | 0.957 | 0.350 | 0.512 | 0.969 | 0.445 | 1147 |
| password | 0.838 | 0.811 | 0.824 | 0.990 | 0.924 | 27395 |
| ransomware | 0.819 | 0.917 | 0.865 | 1.000 | 0.954 | 84 |
| scanning | 0.631 | 0.490 | 0.552 | 0.983 | 0.591 | 4078 |
| xss | 0.868 | 0.951 | 0.907 | 0.973 | 0.941 | 143073 |

## Known limitations
- Random split, not time based.
- Only attack classes seen in training can be predicted.
- Rare classes have few validation rows, so their scores are uncertain.
- Data is a Kaggle copy of the dataset.
- MLP was not tried: it is optional and the tree models were enough for a first baseline.
