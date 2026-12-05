"""Polynomial-projection lower bound for the theta=1 first-edge score variance.

Run from any directory:
    python robin_first_edge_polynomial_variance_projection.py 400

The archived theta=1 finite-mode calculation supplies the spectral data and
point quadrature. This file freezes a degree-eight test polynomial and uses
the exact Cauchy-Schwarz projection identity to lower-bound the full
conditional variance from its restriction to the compact interval.
"""
from pathlib import Path
import runpy
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
BASE = HERE / "robin_first_edge_theta1_variance_reduction.py"
N = int(sys.argv[1]) if len(sys.argv) > 1 else 400
sys.argv = [str(BASE), str(N)]
ns = runpy.run_path(str(BASE), run_name="__main__")

U = ns["U"]
dens = ns["dens"]
qx = ns["qx"]
half = ns["half"]
weights = ns["weights"]
Gamma = float(ns["Gamma"])
ix_compact = float(ns["ix_compact"])
ix_left = float(ns["ix_left"])
ix_right = float(ns["ix_right"])
left_tail = float(ns["left_tail_envelope"])
right_tail = float(ns["right_tail_envelope"])

# Frozen coefficients in x=(u-0.0108)/0.005. The polynomial is deterministic;
# its coefficients are not recomputed from the conditional measure.
COEFFICIENTS = np.array([
    2.6609162840824561,
    -93.842698969499367,
    28.372972601044857,
    20.705339968338670,
    247.51625531479780,
    -181.55598578108706,
    -251.21947752755295,
    71.425173803176563,
    112.73417753099214,
], dtype=float)

x = (U - 0.0108) / 0.005
P = np.polynomial.polynomial.polyval(x, COEFFICIENTS)
W = dens * half[:, None] * weights[None, :]

m0 = float(np.sum(W))
mP = float(np.sum(W * P))
mP2 = float(np.sum(W * P * P))
mq = float(np.sum(W * qx))
mqP = float(np.sum(W * qx * P))

moment_numerator = m0 * mqP - mq * mP
moment_denominator = m0 * mP2 - mP * mP
assert moment_denominator > 0.0
assert moment_numerator != 0.0

variance_lower = moment_numerator**2 / moment_denominator
ix_total_upper = ix_compact + ix_left + ix_right + left_tail + right_tail
margin = variance_lower - (ix_total_upper - Gamma)

print("POLYNOMIAL_VARIANCE_PROJECTION_EXPLORATION")
print("finite_modes", N)
print("compact_mass", format(m0, ".17g"))
print("moment_numerator", format(moment_numerator, ".17g"))
print("moment_denominator", format(moment_denominator, ".17g"))
print("variance_lower_bound", format(variance_lower, ".17g"))
print("IX_compact", format(ix_compact, ".17g"))
print("IX_endpoint_strips", format(ix_left + ix_right, ".17g"))
print("IX_optical_tail_envelopes", format(left_tail + right_tail, ".17g"))
print("IX_total_exploratory_upper", format(ix_total_upper, ".17g"))
print("Gamma", format(Gamma, ".17g"))
print("final_exploratory_margin", format(margin, ".17g"))
print("STATUS", "POSITIVE_DIAGNOSTIC" if margin > 0.0 else "NOT_POSITIVE")
