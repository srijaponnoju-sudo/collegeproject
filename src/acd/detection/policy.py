"""Turn scores into one of four decisions."""
import numpy as np

BENIGN, KNOWN, UNKNOWN, REVIEW = "BENIGN", "KNOWN_ATTACK", "UNKNOWN_SUSPICIOUS", "UNCERTAIN_REVIEW"


def decide(predicted, confidence, unknown_score, anomaly_error, limits, benign):
    predicted = np.asarray(predicted)
    says_benign = predicted == benign
    anomalous = np.asarray(anomaly_error) > limits["anomaly"]
    strange = np.asarray(unknown_score) > limits["unknown"]
    unsure = np.asarray(confidence) < limits["confidence"]
    out = np.where(says_benign, BENIGN, KNOWN).astype(object)
    out[unsure | (says_benign & anomalous)] = REVIEW
    out[strange & says_benign & ~anomalous] = REVIEW
    out[strange & (~says_benign | anomalous)] = UNKNOWN
    return out
