"""Exact rational check of the two-sided elasticity constants and optical enclosure."""
from fractions import Fraction as F

p = F(29, 10)
q = F(16, 5)
margin = 2 - q / (p - 1)
s = F(1, 16)
q2 = F(22, 1000)
q3 = F(13, 1000)
e_lower = (6 - s * (1 + q3)) / 2
e_upper = 6 / (2 - s * (F(1, 2) + q2))
assert margin == F(6, 19)
assert e_lower == F(94987, 32000)
assert e_upper == F(48000, 15739)
assert p < e_lower and e_upper < q
print("TWO_SIDED_ELASTICITY_RATIONAL_CHECK: PASS")
print("p", p, "q", q, "margin", margin)
print("optical_e_lower", e_lower, float(e_lower))
print("optical_e_upper", e_upper, float(e_upper))
print("strict_bounds", p < e_lower, e_upper < q)
