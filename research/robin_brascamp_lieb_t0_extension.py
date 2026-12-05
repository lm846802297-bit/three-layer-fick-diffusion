"""Exact-rational extension of the Robin BL estimate from z_star to t0.

All spectral and interval-envelope inputs are frozen upstream certificate
outputs. This checker verifies the geometric localization and final rational
margin only; it performs no root isolation, residue evaluation, or time scan.
"""
from fractions import Fraction as F
from decimal import Decimal, getcontext
import json
from pathlib import Path
import platform, sys

getcontext().prec = 80
HERE = Path(__file__).resolve().parent
cfg = json.loads((HERE / "robin_brascamp_lieb_t0_extension_input.json").read_text())

t0 = F(cfg["time_cutoff"])
zlo = F(cfg["curvature_zero_lower"])
xlo, xhi = map(F, cfg["central_x_interval"])
AX = F(cfg["AX_lower"])
Cabs = F(cfg["negative_curvature_magnitude_upper"])
p = F(cfg["central_conditional_mass_lower"])
point = F(cfg["central_pointwise_H_over_A_lower"])

negative_x_upper = 1 - zlo / t0
assert t0 - zlo == F(1, 100000)
assert negative_x_upper < F(1, 1000)
assert negative_x_upper < xlo

smax = (1 - xlo) * t0
assert smax == F(57356, 10000000)
assert smax < zlo
assert xhi < 1

negative_H_abs = AX * Cabs / (AX - Cabs)
assert negative_H_abs == F(104174, 965)
assert negative_H_abs < 108

ratio_lower = p * point - (1 - p) * F(108, 1) / AX
margin_ratio = ratio_lower - 1
assert margin_ratio > 0
delta_lower = margin_ratio * AX
assert delta_lower > F(22, 1)

D = lambda q: Decimal(q.numerator) / Decimal(q.denominator)
print("ROBIN_BRASCAMP_LIEB_T0_EXTENSION: PASS")
print(f"negative-curvature support: x < {D(negative_x_upper)} < 0.001 < 0.48")
print(f"central Z argument upper: {D(smax)} < z_star_lower={D(zlo)}")
print(f"negative harmonic-curvature magnitude: {D(negative_H_abs)} < 108")
print(f"central pointwise factor: > {D(point)}")
print(f"central conditional mass: > {D(p)}")
print(f"E[H]/A_X(t) lower: {D(ratio_lower)} > 1")
print(f"Delta(t) lower: > {D(delta_lower)} > 22")
print("Conclusion: Delta(t)=h_X'(t)-h_T'(t)>0 for every 0<t<=0.01103.")
print("No roots, residues, spectral sums, or time scans were recomputed.")
print(f"Runtime: Python {sys.version.split()[0]}, {platform.platform()}")
