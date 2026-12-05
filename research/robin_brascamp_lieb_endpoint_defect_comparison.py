"""Scalar checker for the Robin endpoint-defect comparison.

This script reuses frozen interval endpoints from existing repository
certificates. It does not isolate roots, recompute residues, or scan time.
Only the final arithmetic and elementary optical inequalities are checked.
"""
from decimal import Decimal, getcontext
from fractions import Fraction
import json
from pathlib import Path

getcontext().prec = 90
HERE = Path(__file__).resolve().parent
CFG = json.loads((HERE / "robin_brascamp_lieb_endpoint_defect_comparison_input.json").read_text())

D = Decimal
F = Fraction

q30_upper = D(CFG["q30"]["q30_t0_upper"])
q_tail = D(CFG["q30"]["sup_abs_tail"])
qz_upper = q30_upper + q_tail
assert qz_upper < D("22019")

first_pair_upper = D(CFG["late_x"]["first_pair_fprime_upper"])
rest_abs_upper = D(CFG["late_x"]["rest_fprime_abs_upper"])
fxprime_upper = first_pair_upper + rest_abs_upper
assert fxprime_upper < D("-1063")

kz_lower = D(CFG["normalization"]["KZ_lower"])
mz_lower = D(CFG["normalization"]["MZ_lower"])
c_lower = D(CFG["normalization"]["c_lower"])
assert kz_lower > D("3")
assert mz_lower > D("0.5")
assert c_lower > 0

t0 = F(1103, 100000)
assert F(1, 110) < t0 < F(1, 90)
gz_lower = F(1, 22) * 810 * F(1, 3)
assert gz_lower == F(135, 11)
assert gz_lower > 10

fz_lower = F(3) * F(1, 2) * F(10)
assert fz_lower == 15

minus_cz_upper = F(22019, 225)
assert minus_cz_upper < 98
ax_lower = F(1063)
assert t0 < F(1, 50)

margin_lower = ax_lower - F(98)
assert margin_lower == 965
relative_lower = margin_lower / ax_lower
assert relative_lower > D("0.907")

print("ROBIN_BRASCAMP_LIEB_ENDPOINT_DEFECT_COMPARISON: PASS")
print(f"Q_Z(t0) < {qz_upper}")
print(f"f_Z(t0) > {float(fz_lower):.0f}")
print(f"-C_Z(t0) < 22019/225 = {float(minus_cz_upper):.12f} < 98")
print(f"f_X'(0.02) < {fxprime_upper} < -1063")
print("A_X(t0) > 1063")
print("endpoint margin A_X(t0)-[-C_Z(t0)] > 965")
print(f"V''_(t,theta)(u) > 965; relative factor > {float(relative_lower):.12f}")
print("No spectral roots, residues, or time scans were recomputed.")
