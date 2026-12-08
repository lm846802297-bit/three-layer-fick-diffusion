#!/usr/bin/env python3
"""Create the SHA-256 manifest for files committed in this GitHub archive."""
import hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parent
names=[
 'README.md','CERTIFIED_FIRST_FACTOR_ONE_CROSSING_2026-12-09.md',
 'mode_input.json','certify_modes.py','mode_intervals_100_compact.csv',
 'make_coefficients.py','coefficients_provenance.json',
 'verify_grid_interval.cpp','grid_cdf_bounds.txt',
 'independent_check.py','independent_check.json',
 'final_bounds.py','cdf_100_interval_results.json',
 'run_all.sh','run_metadata.json','runtime.txt','make_manifest.py','archive_manifest.py'
]
lines=[f'{hashlib.sha256((ROOT/n).read_bytes()).hexdigest()}  {n}' for n in names]
(ROOT/'SHA256SUMS_ARCHIVE.txt').write_text('\n'.join(lines)+'\n')
print('\n'.join(lines))
