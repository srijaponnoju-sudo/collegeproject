# Literature Review (first version)

## 1. Base paper (full manuscript read)
Fawaz, Talpini, Savi, Giordano, Ayoub. "Detecting Zero-Day Attacks via Reconstruction of
Feature Influence and Model Uncertainty", IEEE TNSM, 2026. DOI: 10.1109/TNSM.2026.3731401
- Uses SHAP reconstruction error and model uncertainty to detect unseen attacks.
- Tested with leave-one-attack-out on NF-ToN-IoT, CICIoT2023 and CIC-DDoS2019.

## 2. Standard NetFlow features (summary read)
Sarhan, Layeghy, Portmann. "Towards a Standard Feature Set for Network Intrusion Detection
System Datasets". https://arxiv.org/abs/2101.11315
- Compares NetFlow feature sets with 12 and 43 features.
- Includes NetFlow versions of datasets such as ToN-IoT.

## 3. Generalisation and explainability (summary read)
Sarhan, Layeghy, Portmann. "Evaluating Standard Feature Sets Towards Increased
Generalisability and Explainability of ML-based Network Intrusion Detection".
https://arxiv.org/abs/2104.07183
- Compares NetFlow and CICFlowMeter features; reports better detection with NetFlow.
- Uses SHAP values to study feature influence.

## 4. CICIoT2023 dataset (summary read)
Neto et al. "CICIoT2023: A Real-Time Dataset and Benchmark for Large-Scale Attacks in
IoT Environment", Sensors 23(13):5941, 2023. DOI: 10.3390/s23135941
- 33 attacks in 7 categories, on a network of 105 IoT devices.

## Relevance to this project (our view)
- Feature sets differ between datasets, so cross-dataset testing needs careful mapping.
- Our proposed focus is leakage-safe zero-day evaluation.

## Still to read
- The original CIC-DDoS2019 dataset paper.
- More recent zero-day detection studies.
