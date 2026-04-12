# evaluation.py

import numpy as np
from sklearn.metrics import (
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)


def evaluate_model(y_test, preds):
    """
    Returns full evaluation metrics
    """

    results = {}

    # -----------------------------------
    # BASIC METRICS
    # -----------------------------------
    results["accuracy"] = accuracy_score(y_test, preds)

    results["precision"] = precision_score(
        y_test, preds, average="weighted", zero_division=0
    )

    results["recall"] = recall_score(
        y_test, preds, average="weighted", zero_division=0
    )

    results["f1_score"] = f1_score(
        y_test, preds, average="weighted", zero_division=0
    )

    # -----------------------------------
    # CONFUSION MATRIX
    # -----------------------------------
    results["confusion_matrix"] = confusion_matrix(y_test, preds)

    # -----------------------------------
    # CLASSIFICATION REPORT (TEXT)
    # -----------------------------------
    results["report"] = classification_report(
        y_test, preds, zero_division=0
    )

    return results


# -----------------------------------
# OPTIONAL: NORMALIZED CONFUSION MATRIX
# -----------------------------------
def normalize_confusion_matrix(cm):
    """
    Convert confusion matrix to percentage form
    """
    cm = cm.astype("float")
    row_sums = cm.sum(axis=1)[:, np.newaxis]

    return np.round(cm / row_sums, 2)