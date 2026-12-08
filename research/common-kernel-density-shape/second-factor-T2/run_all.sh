#!/bin/sh
set -eu
cd "$(dirname "$0")"
python certify_full_lambda_modes.py
python diagnose_T2_convergence.py
python check_T2_quadrature.py
python verify_T2_decay_bound.py
python make_manifest.py
