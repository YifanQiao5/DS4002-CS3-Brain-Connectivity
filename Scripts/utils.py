"""
utils.py
--------
Shared paths, settings and small helpers for the case study scripts.
This file is not run on its own; the numbered scripts import it.

You should not need to change anything here except, if you want to,
the settings in the "Analysis settings" block.
"""

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import balanced_accuracy_score, confusion_matrix, roc_auc_score

# ---------------------------------------------------------------------------
# Paths (relative to the repository root, one level above Scripts/)
# ---------------------------------------------------------------------------
REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = REPO_ROOT / "Data"
OUTPUT_DIR = REPO_ROOT / "Output"
FEATURE_DIR = OUTPUT_DIR / "features"
FIG_DIR = OUTPUT_DIR / "figures"
TAB_DIR = OUTPUT_DIR / "tables"

PARTICIPANTS_PATH = DATA_DIR / "participants.csv"
TIMESERIES_DIR = DATA_DIR / "timeseries"
FEATURES_PATH = FEATURE_DIR / "fc_features.npz"    # written by script 01
COHORT_PATH = FEATURE_DIR / "analysis_cohort.csv"   # written by script 01

# ---------------------------------------------------------------------------
# Analysis settings
# ---------------------------------------------------------------------------
N_ROIS = 200                   # CC200 atlas: 200 brain regions
RANDOM_STATE = 42              # seed for every random step
FD_THRESHOLD_MM = 0.15         # head-motion cut-off for the sensitivity check
LABEL_MAP = {"TDC": 0, "ASD": 1}   # ASD is the positive class


def ensure_output_dirs():
    """Create Output/features, Output/figures and Output/tables if missing."""
    for d in (FEATURE_DIR, FIG_DIR, TAB_DIR):
        d.mkdir(parents=True, exist_ok=True)


def load_features():
    """Load the connectivity features built by script 01.

    Returns
    -------
    X : array, shape (60, 19900)   one row per person, one column per pair of regions
    cohort : DataFrame             subject_id, diagnosis, age, sex, site, mean_fd
                                   (same row order as X)
    """
    if not FEATURES_PATH.exists():
        raise FileNotFoundError(
            f"{FEATURES_PATH} not found. Run Scripts/01_build_fc_features.py first.")
    npz = np.load(FEATURES_PATH, allow_pickle=False)
    cohort = pd.read_csv(COHORT_PATH, dtype={"subject_id": str})
    if not np.array_equal(npz["subject_id"].astype(str), cohort["subject_id"].values):
        raise ValueError("Row order of fc_features.npz and analysis_cohort.csv differs.")
    return npz["X"], cohort


def binary_metrics(y_true, y_pred, y_prob):
    """The four numbers the rubric asks for.

    balanced accuracy = average of sensitivity and specificity (chance = 0.5)
    ROC-AUC           = how well the predicted probabilities rank ASD above TDC
    sensitivity       = share of ASD participants the model calls ASD
    specificity       = share of TDC participants the model calls TDC
    """
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred, labels=[0, 1]).ravel()
    both = len(np.unique(y_true)) == 2
    return {
        "balanced_accuracy": balanced_accuracy_score(y_true, y_pred) if both else np.nan,
        "roc_auc": roc_auc_score(y_true, y_prob) if both else np.nan,
        "sensitivity": tp / (tp + fn) if (tp + fn) else np.nan,
        "specificity": tn / (tn + fp) if (tn + fp) else np.nan,
    }
