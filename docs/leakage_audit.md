# Leakage Audit

| Check | NF-ToN-IoT-v2 | CICIoT2023 | CIC-DDoS2019 |
|---|---|---|---|
| Shared rows between splits | 0 | 0 | 0 |
| IP addresses and ports as features | removed | not in file | removed |
| Duplicates removed before final split | yes | yes | yes |
| Time or device based split | no (no timestamps) | no | no (random across both days) |
| Oversampling | none | none | none |

## Notes and limitations
- All splits are random and stratified, so temporal and device leakage cannot be ruled out.
- The split ran before any model fitting. Scaling and feature selection are not applied yet.
- Label and Attack columns are not used as features.
- Baseline capping limits came from training values. Choosing which columns to cap also
  looked at validation values; fix this before the final experiment.
- The test sets have not been used.
