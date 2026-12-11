#!/usr/bin/env python3
"""Generate SHA256SUMS.txt for the reproducible first-factor package."""
import hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parent
names=[
 "README.md","ONE_CROSSING_REDUCTION_2026-12-09.md","input.json",
 "first_factor_numerics.py","numerical_results_summary.json","convergence.csv",
 "cdf_coupling_bounds.json","interval_bounds_input.json","verify_interval_bounds.py",
 "interval_bounds_results.json","verify_grid_longdouble.cpp","run_metadata.json",
 "make_manifest.py"
]
rows=[]
for name in names:
 p=ROOT/name
 if p.exists():
  rows.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {name}")
(ROOT/"SHA256SUMS.txt").write_text("\n".join(rows)+"\n")
print("\n".join(rows))
