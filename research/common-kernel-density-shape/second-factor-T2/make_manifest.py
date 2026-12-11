#!/usr/bin/env python3
"""Generate a SHA-256 manifest for the T2 proof and diagnostic package."""
import hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parent
names=[
 "README.md","input.json","certify_full_lambda_modes.py","full_robin_modes_check.json",
 "diagnose_T2_convergence.py","results.json","check_T2_quadrature.py","independent_check.json",
 "decay_bound_input.json","verify_T2_decay_bound.py","decay_bound_results.json",
 "run_all.sh","run_metadata.json","make_manifest.py"
]
rows=[]
for name in names:
 p=ROOT/name
 if not p.exists():raise FileNotFoundError(name)
 rows.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {name}")
(ROOT/"SHA256SUMS.txt").write_text("\n".join(rows)+"\n")
print("\n".join(rows))
