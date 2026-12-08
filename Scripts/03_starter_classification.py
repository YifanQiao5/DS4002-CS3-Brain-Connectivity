"""
03_starter_classification.py
----------------------------
Starter code for the modeling part of the case study. The parts marked TODO
are yours to write. Read Rubric.pdf before you start.

Run from the repository root, after script 01:
    python Scripts/03_starter_classification.py

What you have
    X       : 60 x 19,900 matrix. Each row is one person. Each column is the
              (Fisher-z) correlation between one pair of the 200 brain regions.
    cohort  : table with diagnosis (ASD / TDC), age, sex, site, mean_fd (head motion).
    y       : 1 = ASD, 0 = TDC.

Things to keep in mind
    * There are far more columns (19,900) than people (60). A model without
      regularization will memorize the training data.
    * Anything that "learns" from the data (scaling, feature selection) must be
      fit on the training folds only. Putting it inside a sklearn Pipeline does
      this for you.
    * Three sites contributed the data. A model that only works on sites it has
      already seen is much less useful than it looks.
"""

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import RepeatedStratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

import utils

utils.ensure_output_dirs()
X, cohort = utils.load_features()
y = cohort["diagnosis"].map(utils.LABEL_MAP).values
sites = cohort["site"].values
print(f"X: {X.shape}, ASD: {y.sum()}, TDC: {(1 - y).sum()}, sites: {sorted(set(sites))}")


def make_model():
    """A reasonable first model: standardize every column, then fit an
    L2-regularized logistic regression. You may change or compare models."""
    return Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", LogisticRegression(C=1.0, solver="liblinear", max_iter=1000)),
    ])


# ---------------------------------------------------------------------------
# Part A. Repeated stratified 5-fold cross-validation
# ---------------------------------------------------------------------------
# Hint: stratify on site AND diagnosis together so every fold keeps the same mix,
#       e.g. strata = cohort["site"] + "_" + cohort["diagnosis"]
rskf = RepeatedStratifiedKFold(n_splits=5, n_repeats=10, random_state=utils.RANDOM_STATE)
strata = (cohort["site"] + "_" + cohort["diagnosis"]).values

rows = []
for i, (train_idx, test_idx) in enumerate(rskf.split(X, strata)):
    # TODO: fit make_model() on the training rows, predict probabilities for the
    #       test rows, turn them into labels (>= 0.5 -> ASD), and append
    #       utils.binary_metrics(...) together with the repeat and fold number.
    pass

cv_results = pd.DataFrame(rows)
# TODO: average the 5 folds inside each repeat, then report the mean and SD of
#       the 10 repeat averages. Save the table to utils.TAB_DIR.

# ---------------------------------------------------------------------------
# Part B. Leave-one-site-out testing
# ---------------------------------------------------------------------------
for test_site in sorted(set(sites)):
    train_mask, test_mask = sites != test_site, sites == test_site
    # TODO: train on the other two sites, test on this one, store the metrics.
    pass

# ---------------------------------------------------------------------------
# Part C. Head-motion check
# ---------------------------------------------------------------------------
keep = cohort["mean_fd"].values <= utils.FD_THRESHOLD_MM
print(f"Participants above {utils.FD_THRESHOLD_MM} mm mean FD: {(~keep).sum()}")
# TODO: repeat Parts A and B using only X[keep], y[keep] and compare.

# ---------------------------------------------------------------------------
# Part D. Figures
# ---------------------------------------------------------------------------
# TODO: at minimum, one figure showing balanced accuracy per CV repeat against
#       the 0.5 chance line, and one showing the leave-one-site-out results.
#       Save them to utils.FIG_DIR.
