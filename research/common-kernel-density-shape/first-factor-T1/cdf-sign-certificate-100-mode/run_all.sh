#!/bin/sh
set -eu
cd "$(dirname "$0")"
python certify_modes.py
python make_coefficients.py
g++ -O3 -std=c++17 verify_grid_interval.cpp -o verify_grid_interval
./verify_grid_interval > grid_cdf_bounds.txt
python independent_check.py
python final_bounds.py
python make_manifest.py
