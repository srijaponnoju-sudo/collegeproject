
# Base Paper Analysis

## Paper
- Title: Detecting Zero-Day Attacks via Reconstruction of Feature Influence and Model Uncertainty
- Authors: Hussein Fawaz, Jacopo Talpini, Marco Savi, Silvia Giordano, Omran Ayoub
- Journal: IEEE Transactions on Network and Service Management, 2026
- DOI: 10.1109/TNSM.2026.3731401
- Manuscript read: author accepted version (University of Milano-Bicocca repository)
- Code: https://github.com/hussein-fawaz/ZDA-SHAP-UQ (not yet inspected)
- Still to check on IEEE Xplore: volume 23, pages 8003-8017, date 7 September 2026

## What the paper reports

### Goal
Find zero-day attacks that a multiclass classifier would wrongly label as a known attack.

### Method
1. Stage 1: anomaly detector trained on benign traffic. The experiments assume this stage
&#x20;  has already separated attacks from benign traffic.
2. Stage 2: Random Forest or XGBoost classifies known attacks.
3. SHAP values are taken for the predicted class. Features covering 90% of total
&#x20;  absolute SHAP value are kept.
4. Epistemic uncertainty is computed from sub-ensembles of the trees.
5. An autoencoder trained on SHAP vectors of known attacks gives a reconstruction error.
6. A Gaussian Mixture Model uses (reconstruction error, epistemic uncertainty).
&#x20;  Components and covariance type are chosen by lowest BIC on validation data.
7. A flow is zero-day if its score is above the 95th percentile of validation scores.

### Autoencoder
Layers 256-128-64-32-16 (mirrored decoder), batch normalization, ReLU, 10% dropout,
tanh output, Adam, MSE, batch size 512, 80/20 split, early stopping, maximum 10 epochs.

### Datasets
| Dataset | Flows | Features | Attacks |
|---|---|---|---|
| NF-ToN-IoT | about 16.9 million | 44 | 9 types |
| CICIoT2023 | about 46 million | 47 | 33 attacks in 7 categories |
| CIC-DDoS2019 | over 11 million | 88 | DDoS variants |

### Preprocessing
Drop missing and infinite rows, remove exact duplicates and zero-variance features,
winsorize skewed features, remove highly correlated features, standardize.

### Protocol and metrics
Leave-one-attack-out, five runs with different seeds. Accuracy, precision, recall and F1
for the classifier. AUROC and F1 for zero-day detection.

### Average zero-day results of the proposed method
| Dataset | Model | Macro F1 | AUROC |
|---|---|---|---|
| NF-ToN-IoT | XGB | 0.806 | 0.970 |
| NF-ToN-IoT | RF | 0.823 | 0.989 |
| CICIoT2023 | XGB | 0.703 | 0.964 |
| CICIoT2023 | RF | 0.659 | 0.900 |
| CIC-DDoS2019 | XGB | 0.671 | 0.929 |
| CIC-DDoS2019 | RF | 0.704 | 0.940 |

With Random Forest, uncertainty alone had a higher average F1 than the proposed method.

### Limitations and future work stated by the authors
- Errors from the Stage 1 detector were not evaluated.
- SHAP values may be noisy or unstable with many features.
- Results depend on the quality of the classifier's uncertainty.
- Only tree-based classifiers were tested.
- Changes over time and across datasets were not tested.

## Our observations (not claimed by the authors)
- The paper does not clearly say whether preprocessing was fitted on training data only.
- The paper does not clearly state the exact dataset versions.
