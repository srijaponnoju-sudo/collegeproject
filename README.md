# Adaptive AI for Detecting Known and Unknown Cyberattacks Across Networks

Academic research prototype. **Status: Phase 1 (foundation).** No dataset has been
processed and no model trained, so there are no results yet.

## Planned architecture
Network flows -> validation and feature schema -> known-attack classifier
(Random Forest, XGBoost) and benign-only autoencoder (Isolation Forest baseline)
-> calibration and rejection rule -> SHAP, alert history, drift monitor, dashboard.

## Planned features
Unknown-attack detection (leave-one-attack-out), uncertainty and abstention,
cross-network evaluation, drift monitoring, analyst feedback with rollback,
authorised live flow monitoring.

## Setup (Windows, Python 3.14)
    powershell -ExecutionPolicy Bypass -File .\scripts\setup.ps1

## Run again later
    .\.venv\Scripts\python.exe scripts\healthcheck.py
    .\.venv\Scripts\python.exe -m pytest -v

## Layout
Code is in `src/acd/`, settings in `configs/`, tests in `tests/`.
The installed lock file is `requirements.lock.txt`.

## Ethics
Monitor only networks you are authorised to monitor.
