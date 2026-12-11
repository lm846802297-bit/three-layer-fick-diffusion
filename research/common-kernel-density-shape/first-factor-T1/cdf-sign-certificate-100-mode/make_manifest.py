#!/usr/bin/env python3
"""Create SHA-256 manifest for the first-factor CDF certification package."""
import hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parent
files=[
 'mode_input.json','certify_modes.py','mode_intervals_100.json',
 'make_coefficients.py','coefficients_100.txt','coefficients_provenance.json',
 'verify_grid_interval.cpp','grid_cdf_bounds.txt','independent_check.py','independent_check.json',
 'final_bounds.py','cdf_100_interval_results.json','run_all.sh','run_metadata.json','runtime.txt','make_manifest.py'
]
rows=[]
for name in files:
 p=ROOT/name
 if not p.exists():raise FileNotFoundError(name)
 rows.append(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {name}')
(ROOT/'SHA256SUMS.txt').write_text('\n'.join(rows)+'\n')
print('\n'.join(rows))
