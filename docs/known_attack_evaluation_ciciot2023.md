# Known-Attack Evaluation: ciciot2023

All values are computed from saved predictions.

Rows: {'train': 1667498, 'validation': 357321, 'tuning': 97404}

Features (46): flow_duration, Header_Length, Protocol Type, Duration, Rate, Srate, Drate, fin_flag_number, syn_flag_number, rst_flag_number, psh_flag_number, ack_flag_number, ece_flag_number, cwr_flag_number, ack_count, syn_count, fin_count, urg_count, rst_count, HTTP, HTTPS, DNS, Telnet, SMTP, SSH, IRC, TCP, UDP, DHCP, ARP, ICMP, IPv, LLC, Tot sum, Min, Max, AVG, Std, Tot size, IAT, Number, Magnitue, Radius, Covariance, Variance, Weight

| Model | Split | Accuracy | Precision | Recall | Macro F1 | Weighted F1 | ROC-AUC | PR-AUC | Train s | ms per 1000 rows | MB | Regenerated |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| random_forest | test | 0.9486 | 0.9294 | 0.8185 | 0.8471 | 0.9473 | 0.9956 | 0.8787 | 290 | 16.2 | 95.4 | yes |
| random_forest | validation | 0.9483 | 0.9312 | 0.8216 | 0.8507 | 0.9471 | 0.9958 | 0.8791 | 290 | 11.0 | 95.4 | yes |
| xgboost | test | 0.9489 | 0.8768 | 0.8186 | 0.8365 | 0.9478 | 0.9981 | 0.8641 | 1104 | 96.0 | 6.4 | yes |
| xgboost | validation | 0.9486 | 0.8753 | 0.8202 | 0.8378 | 0.9475 | 0.9981 | 0.8654 | 1104 | 111.2 | 6.4 | yes |

## random_forest (test)
Parameters: {'max_depth': 30, 'weighting': 'none'}, trees setting 30, seed 42

![confusion matrix](../reports/graphs/ciciot2023_random_forest_test_confusion.png)

| Class | Precision | Recall | F1 | ROC-AUC | PR-AUC | Rows |
|---|---|---|---|---|---|---|
| Backdoor_Malware | 0.887 | 0.376 | 0.528 | 0.986 | 0.549 | 482 |
| BenignTraffic | 0.800 | 0.878 | 0.837 | 0.995 | 0.920 | 14999 |
| BrowserHijacking | 0.952 | 0.407 | 0.571 | 0.986 | 0.642 | 879 |
| CommandInjection | 0.847 | 0.504 | 0.632 | 0.990 | 0.628 | 811 |
| DDoS-ACK_Fragmentation | 0.997 | 0.996 | 0.997 | 1.000 | 1.000 | 14999 |
| DDoS-HTTP_Flood | 0.994 | 0.992 | 0.993 | 1.000 | 0.999 | 4318 |
| DDoS-ICMP_Flood | 1.000 | 0.999 | 0.999 | 1.000 | 1.000 | 15001 |
| DDoS-ICMP_Fragmentation | 0.997 | 0.997 | 0.997 | 1.000 | 1.000 | 15000 |
| DDoS-PSHACK_Flood | 1.000 | 0.999 | 0.999 | 1.000 | 1.000 | 14999 |
| DDoS-RSTFINFlood | 1.000 | 0.999 | 1.000 | 1.000 | 1.000 | 15000 |
| DDoS-SYN_Flood | 0.999 | 0.998 | 0.999 | 1.000 | 1.000 | 15000 |
| DDoS-SlowLoris | 0.969 | 0.995 | 0.982 | 1.000 | 1.000 | 3514 |
| DDoS-SynonymousIP_Flood | 1.000 | 0.998 | 0.999 | 1.000 | 1.000 | 15001 |
| DDoS-TCP_Flood | 1.000 | 0.998 | 0.999 | 1.000 | 1.000 | 15001 |
| DDoS-UDP_Flood | 1.000 | 0.999 | 0.999 | 1.000 | 1.000 | 14999 |
| DDoS-UDP_Fragmentation | 0.996 | 0.997 | 0.996 | 1.000 | 1.000 | 15001 |
| DNS_Spoofing | 0.797 | 0.832 | 0.814 | 0.995 | 0.919 | 15001 |
| DictionaryBruteForce | 0.894 | 0.520 | 0.657 | 0.989 | 0.692 | 1959 |
| DoS-HTTP_Flood | 0.994 | 0.998 | 0.996 | 1.000 | 1.000 | 10779 |
| DoS-SYN_Flood | 0.999 | 0.998 | 0.998 | 1.000 | 1.000 | 15001 |
| DoS-TCP_Flood | 1.000 | 0.999 | 0.999 | 1.000 | 1.000 | 15000 |
| DoS-UDP_Flood | 0.999 | 0.998 | 0.999 | 1.000 | 1.000 | 15002 |
| MITM-ArpSpoofing | 0.879 | 0.850 | 0.864 | 0.995 | 0.936 | 15000 |
| Mirai-greeth_flood | 0.999 | 0.997 | 0.998 | 1.000 | 1.000 | 14999 |
| Mirai-greip_flood | 0.999 | 0.997 | 0.998 | 1.000 | 1.000 | 15000 |
| Mirai-udpplain | 0.999 | 0.999 | 0.999 | 1.000 | 1.000 | 14999 |
| Recon-HostDiscovery | 0.834 | 0.913 | 0.872 | 0.997 | 0.961 | 15000 |
| Recon-OSScan | 0.758 | 0.763 | 0.760 | 0.991 | 0.870 | 14739 |
| Recon-PingSweep | 0.828 | 0.212 | 0.338 | 0.980 | 0.479 | 339 |
| Recon-PortScan | 0.764 | 0.761 | 0.763 | 0.991 | 0.860 | 12342 |
| SqlInjection | 0.924 | 0.340 | 0.497 | 0.984 | 0.538 | 786 |
| Uploading_Attack | 0.774 | 0.128 | 0.219 | 0.983 | 0.398 | 188 |
| VulnerabilityScan | 0.983 | 0.996 | 0.989 | 1.000 | 0.999 | 5607 |
| XSS | 0.737 | 0.393 | 0.513 | 0.988 | 0.490 | 577 |

## random_forest (validation)
Parameters: {'max_depth': 30, 'weighting': 'none'}, trees setting 30, seed 42

![confusion matrix](../reports/graphs/ciciot2023_random_forest_validation_confusion.png)

| Class | Precision | Recall | F1 | ROC-AUC | PR-AUC | Rows |
|---|---|---|---|---|---|---|
| Backdoor_Malware | 0.902 | 0.400 | 0.554 | 0.989 | 0.566 | 483 |
| BenignTraffic | 0.796 | 0.875 | 0.834 | 0.995 | 0.918 | 14999 |
| BrowserHijacking | 0.951 | 0.398 | 0.561 | 0.986 | 0.646 | 879 |
| CommandInjection | 0.841 | 0.547 | 0.663 | 0.991 | 0.656 | 812 |
| DDoS-ACK_Fragmentation | 0.997 | 0.996 | 0.997 | 1.000 | 1.000 | 14999 |
| DDoS-HTTP_Flood | 0.994 | 0.989 | 0.992 | 1.000 | 0.999 | 4319 |
| DDoS-ICMP_Flood | 1.000 | 0.999 | 1.000 | 1.000 | 1.000 | 15000 |
| DDoS-ICMP_Fragmentation | 0.998 | 0.997 | 0.997 | 1.000 | 1.000 | 15000 |
| DDoS-PSHACK_Flood | 1.000 | 0.999 | 0.999 | 1.000 | 1.000 | 14999 |
| DDoS-RSTFINFlood | 1.000 | 0.999 | 1.000 | 1.000 | 1.000 | 14999 |
| DDoS-SYN_Flood | 0.999 | 0.998 | 0.998 | 1.000 | 1.000 | 14999 |
| DDoS-SlowLoris | 0.967 | 0.994 | 0.980 | 1.000 | 0.999 | 3514 |
| DDoS-SynonymousIP_Flood | 0.999 | 0.998 | 0.999 | 1.000 | 1.000 | 15000 |
| DDoS-TCP_Flood | 1.000 | 0.999 | 0.999 | 1.000 | 1.000 | 15000 |
| DDoS-UDP_Flood | 0.999 | 0.999 | 0.999 | 1.000 | 1.000 | 14999 |
| DDoS-UDP_Fragmentation | 0.995 | 0.996 | 0.996 | 1.000 | 1.000 | 15000 |
| DNS_Spoofing | 0.798 | 0.825 | 0.811 | 0.994 | 0.918 | 15000 |
| DictionaryBruteForce | 0.885 | 0.516 | 0.652 | 0.987 | 0.692 | 1960 |
| DoS-HTTP_Flood | 0.994 | 0.998 | 0.996 | 1.000 | 1.000 | 10780 |
| DoS-SYN_Flood | 0.999 | 0.998 | 0.998 | 1.000 | 1.000 | 15000 |
| DoS-TCP_Flood | 1.000 | 0.998 | 0.999 | 1.000 | 1.000 | 14999 |
| DoS-UDP_Flood | 1.000 | 0.998 | 0.999 | 1.000 | 1.000 | 15001 |
| MITM-ArpSpoofing | 0.868 | 0.849 | 0.858 | 0.994 | 0.934 | 15000 |
| Mirai-greeth_flood | 0.999 | 0.997 | 0.998 | 1.000 | 1.000 | 15000 |
| Mirai-greip_flood | 0.999 | 0.996 | 0.997 | 1.000 | 1.000 | 15000 |
| Mirai-udpplain | 0.999 | 0.998 | 0.999 | 1.000 | 1.000 | 14999 |
| Recon-HostDiscovery | 0.841 | 0.913 | 0.875 | 0.997 | 0.961 | 15000 |
| Recon-OSScan | 0.758 | 0.763 | 0.761 | 0.991 | 0.870 | 14739 |
| Recon-PingSweep | 0.847 | 0.212 | 0.339 | 0.980 | 0.401 | 340 |
| Recon-PortScan | 0.766 | 0.764 | 0.765 | 0.991 | 0.863 | 12342 |
| SqlInjection | 0.901 | 0.357 | 0.511 | 0.988 | 0.560 | 787 |
| Uploading_Attack | 0.816 | 0.165 | 0.274 | 0.985 | 0.394 | 188 |
| VulnerabilityScan | 0.981 | 0.997 | 0.989 | 1.000 | 0.999 | 5608 |
| XSS | 0.774 | 0.404 | 0.531 | 0.987 | 0.516 | 577 |

## xgboost (test)
Parameters: {'max_depth': 8, 'weighting': 'none'}, trees setting 50, seed 42

![confusion matrix](../reports/graphs/ciciot2023_xgboost_test_confusion.png)

| Class | Precision | Recall | F1 | ROC-AUC | PR-AUC | Rows |
|---|---|---|---|---|---|---|
| Backdoor_Malware | 0.461 | 0.245 | 0.320 | 0.995 | 0.356 | 482 |
| BenignTraffic | 0.795 | 0.878 | 0.835 | 0.996 | 0.934 | 14999 |
| BrowserHijacking | 0.869 | 0.602 | 0.711 | 0.996 | 0.714 | 879 |
| CommandInjection | 0.533 | 0.397 | 0.455 | 0.996 | 0.508 | 811 |
| DDoS-ACK_Fragmentation | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 14999 |
| DDoS-HTTP_Flood | 0.996 | 0.993 | 0.995 | 1.000 | 1.000 | 4318 |
| DDoS-ICMP_Flood | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 15001 |
| DDoS-ICMP_Fragmentation | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 15000 |
| DDoS-PSHACK_Flood | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 14999 |
| DDoS-RSTFINFlood | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 15000 |
| DDoS-SYN_Flood | 0.999 | 1.000 | 0.999 | 1.000 | 1.000 | 15000 |
| DDoS-SlowLoris | 0.995 | 0.997 | 0.996 | 1.000 | 1.000 | 3514 |
| DDoS-SynonymousIP_Flood | 1.000 | 0.999 | 0.999 | 1.000 | 1.000 | 15001 |
| DDoS-TCP_Flood | 0.999 | 1.000 | 0.999 | 1.000 | 1.000 | 15001 |
| DDoS-UDP_Flood | 1.000 | 0.999 | 1.000 | 1.000 | 1.000 | 14999 |
| DDoS-UDP_Fragmentation | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 15001 |
| DNS_Spoofing | 0.794 | 0.812 | 0.803 | 0.995 | 0.916 | 15001 |
| DictionaryBruteForce | 0.894 | 0.638 | 0.745 | 0.995 | 0.792 | 1959 |
| DoS-HTTP_Flood | 0.999 | 0.999 | 0.999 | 1.000 | 1.000 | 10779 |
| DoS-SYN_Flood | 0.999 | 0.999 | 0.999 | 1.000 | 1.000 | 15001 |
| DoS-TCP_Flood | 1.000 | 0.999 | 0.999 | 1.000 | 1.000 | 15000 |
| DoS-UDP_Flood | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 | 15002 |
| MITM-ArpSpoofing | 0.884 | 0.849 | 0.866 | 0.997 | 0.949 | 15000 |
| Mirai-greeth_flood | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 14999 |
| Mirai-greip_flood | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 15000 |
| Mirai-udpplain | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 14999 |
| Recon-HostDiscovery | 0.834 | 0.920 | 0.875 | 0.998 | 0.967 | 15000 |
| Recon-OSScan | 0.778 | 0.741 | 0.759 | 0.993 | 0.883 | 14739 |
| Recon-PingSweep | 0.594 | 0.298 | 0.397 | 0.996 | 0.448 | 339 |
| Recon-PortScan | 0.762 | 0.762 | 0.762 | 0.993 | 0.877 | 12342 |
| SqlInjection | 0.683 | 0.430 | 0.528 | 0.995 | 0.575 | 786 |
| Uploading_Attack | 0.600 | 0.096 | 0.165 | 0.995 | 0.205 | 188 |
| VulnerabilityScan | 0.997 | 0.998 | 0.997 | 1.000 | 1.000 | 5607 |
| XSS | 0.351 | 0.185 | 0.243 | 0.995 | 0.255 | 577 |

## xgboost (validation)
Parameters: {'max_depth': 8, 'weighting': 'none'}, trees setting 50, seed 42

![confusion matrix](../reports/graphs/ciciot2023_xgboost_validation_confusion.png)

| Class | Precision | Recall | F1 | ROC-AUC | PR-AUC | Rows |
|---|---|---|---|---|---|---|
| Backdoor_Malware | 0.481 | 0.265 | 0.342 | 0.996 | 0.377 | 483 |
| BenignTraffic | 0.791 | 0.872 | 0.829 | 0.996 | 0.932 | 14999 |
| BrowserHijacking | 0.883 | 0.600 | 0.714 | 0.996 | 0.711 | 879 |
| CommandInjection | 0.519 | 0.421 | 0.465 | 0.996 | 0.530 | 812 |
| DDoS-ACK_Fragmentation | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 14999 |
| DDoS-HTTP_Flood | 0.996 | 0.992 | 0.994 | 1.000 | 1.000 | 4319 |
| DDoS-ICMP_Flood | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 15000 |
| DDoS-ICMP_Fragmentation | 1.000 | 0.999 | 1.000 | 1.000 | 1.000 | 15000 |
| DDoS-PSHACK_Flood | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 14999 |
| DDoS-RSTFINFlood | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 14999 |
| DDoS-SYN_Flood | 0.999 | 0.999 | 0.999 | 1.000 | 1.000 | 14999 |
| DDoS-SlowLoris | 0.992 | 0.997 | 0.994 | 1.000 | 1.000 | 3514 |
| DDoS-SynonymousIP_Flood | 1.000 | 0.999 | 0.999 | 1.000 | 1.000 | 15000 |
| DDoS-TCP_Flood | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 15000 |
| DDoS-UDP_Flood | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 14999 |
| DDoS-UDP_Fragmentation | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 15000 |
| DNS_Spoofing | 0.796 | 0.806 | 0.801 | 0.994 | 0.915 | 15000 |
| DictionaryBruteForce | 0.897 | 0.654 | 0.756 | 0.996 | 0.803 | 1960 |
| DoS-HTTP_Flood | 0.999 | 0.999 | 0.999 | 1.000 | 1.000 | 10780 |
| DoS-SYN_Flood | 1.000 | 0.999 | 0.999 | 1.000 | 1.000 | 15000 |
| DoS-TCP_Flood | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 14999 |
| DoS-UDP_Flood | 1.000 | 0.999 | 1.000 | 1.000 | 1.000 | 15001 |
| MITM-ArpSpoofing | 0.881 | 0.849 | 0.865 | 0.996 | 0.949 | 15000 |
| Mirai-greeth_flood | 1.000 | 0.999 | 0.999 | 1.000 | 1.000 | 15000 |
| Mirai-greip_flood | 0.999 | 1.000 | 0.999 | 1.000 | 1.000 | 15000 |
| Mirai-udpplain | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 14999 |
| Recon-HostDiscovery | 0.836 | 0.917 | 0.875 | 0.998 | 0.967 | 15000 |
| Recon-OSScan | 0.774 | 0.740 | 0.757 | 0.993 | 0.883 | 14739 |
| Recon-PingSweep | 0.606 | 0.276 | 0.380 | 0.995 | 0.409 | 340 |
| Recon-PortScan | 0.763 | 0.766 | 0.764 | 0.993 | 0.877 | 12342 |
| SqlInjection | 0.695 | 0.457 | 0.552 | 0.995 | 0.590 | 787 |
| Uploading_Attack | 0.514 | 0.101 | 0.169 | 0.996 | 0.217 | 188 |
| VulnerabilityScan | 0.997 | 0.997 | 0.997 | 1.000 | 1.000 | 5608 |
| XSS | 0.345 | 0.182 | 0.238 | 0.995 | 0.266 | 577 |

## Known limitations
- Random split, not time based.
- Only attack classes seen in training can be predicted.
- Rare classes have few validation rows, so their scores are uncertain.
- Data is a Kaggle copy of the dataset.
- MLP was not tried: it is optional and the tree models were enough for a first baseline.
