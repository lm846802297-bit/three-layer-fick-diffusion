#!/usr/bin/env python3
"""Exact corner enclosure for the Q1 static-imbalance normal chart.

All arithmetic is Fraction. The five tangential coordinates are relative
perturbations of size 1e-10 around (25, 1/4, 1, 25/66, 4), and the exact
normal coordinate nu=d_infinity lies in [-1e-10, 1e-10].
"""
from fractions import Fraction as F
from itertools import product
import json, platform, sys

EPS = F(1, 10**10)
BASE = (F(25), F(1,4), F(1), F(25,66), F(4))
NAMES = ("D1", "D2", "D3", "z", "kappa_L")
rows=[]
for signs in product((-1,1), repeat=6):
    D1,D2,D3,z,kL = (b*(1+s*EPS) for b,s in zip(BASE, signs[:5]))
    nu = signs[5]*EPS
    RL = 1/kL + z/D1 + (F(1,2)-z)/D2
    B = RL*(1+nu)/(1-nu) - 1/(2*D3)
    assert B > 0
    kR = 1/B
    rows.append((kR, signs, RL, B))
lo=min(rows, key=lambda x:x[0]); hi=max(rows,key=lambda x:x[0])
assert all(x>0 for x in (BASE[0]*(1-EPS), BASE[1]*(1-EPS), BASE[2]*(1-EPS), BASE[3]*(1-EPS), F(1,2)-BASE[3]*(1+EPS), BASE[4]*(1-EPS)))
assert lo[0] > F(4)-F(7,10**9)
assert hi[0] < F(4)+F(7,10**9)

out={
 "artifact":"Q1 exact static-imbalance normal-chart physical-box enclosure",
 "arithmetic":"fractions.Fraction exact rational arithmetic",
 "epsilon":"1/10000000000",
 "tangential_relative_coordinates":{n:"[-1e-10,1e-10]" for n in NAMES},
 "normal_coordinate":"nu=d_infinity in [-1e-10,1e-10]",
 "corner_count":len(rows),
 "corner_extrema_justification":"On Q1, partial_D1 R_L<0, partial_D2 R_L<0, partial_z R_L=1/D1-1/D2<0, partial_kappaL R_L<0; kappa_R is monotone in R_L, nu, and D3. Hence extrema occur at the 64 vertices.",
 "physical_intervals":{
  "D1":[str(BASE[0]*(1-EPS)),str(BASE[0]*(1+EPS))],
  "D2":[str(BASE[1]*(1-EPS)),str(BASE[1]*(1+EPS))],
  "D3":[str(BASE[2]*(1-EPS)),str(BASE[2]*(1+EPS))],
  "z":[str(BASE[3]*(1-EPS)),str(BASE[3]*(1+EPS))],
  "kappa_L":[str(BASE[4]*(1-EPS)),str(BASE[4]*(1+EPS))],
  "kappa_R_exact_corner_extrema":[str(lo[0]),str(hi[0])],
  "kappa_R_outward_decimal_enclosure":["3.9999999931","4.0000000069"]
 },
 "kappa_R_corner_extrema_decimal":[format(float(lo[0]),".16g"),format(float(hi[0]),".16g")],
 "all_64_corners_positive_denominator":True,
 "physical_admissibility":{
  "D1_positive":True,"D2_positive":True,"D3_positive":True,
  "z_strictly_between_0_and_1_2":True,
  "kappa_L_positive":True,"kappa_R_positive":True
 },
 "important_scope":"This certifies only the exact coordinate-map image and physical admissibility of Q1. It does not certify filtered-ratio curvature, response jets, crossing count throughout Q1, or a six-dimensional stability radius.",
 "runtime":{"python":sys.version.split()[0],"platform":platform.platform()}
}
print(json.dumps(out,indent=2)+"\n")
