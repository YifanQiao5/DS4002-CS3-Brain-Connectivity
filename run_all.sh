#!/usr/bin/env bash
# Runs the provided scripts in order. Usage (from the repository root): bash run_all.sh
set -e
PY=python
command -v python >/dev/null 2>&1 || PY=python3
$PY Scripts/01_build_fc_features.py
$PY Scripts/02_explore_data.py
$PY Scripts/03_starter_classification.py
