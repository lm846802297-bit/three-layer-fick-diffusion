#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
import json, platform, sys
EPS=F(1,10**10)
BASE=(F(25),F(1,4),F(1),F(25,66),F(4))
NAMES=("D1","D2","D3","z","kappa_L")
rows=[]
for signs in product((-1,1),repeat=6):
    D1,D2,D3,z,kL=(b*(1+s*EPS) for b,s in zip(BASE,signs[:5]))
    nu=signs[5]*EPS
    RL=1/kL+z/D1+(F(1,2)-z)/D2
    B=RL*(1+nu)/(1-nu)-1/(2*D3)
    assert B>0
    rows.append((1/B,signs,RL,B))
lo=min(rows,key=lambda x:x[0]); hi=max(rows,key=lambda x:x[0])
assert all(x>0 for x in (BASE[0]*(1-EPS),BASE[1]*(1-EPS),BASE[2]*(1-EPS),BASE[3]*(1-EPS),F(1,2)-BASE[3]*(1+EPS),BASE[4]*(1-EPS)))
assert lo[0]>F(4)-F(7,10**9)
assert hi[0]<F(4)+F(7,10**9)
out={
 "artifact":"Q1 exact static-imbalance normal-chart physical-box enclosure",
 "arithmetic":"fractions.Fraction exact rational arithmetic",
 "epsilon":"1/10000000000",
 "tangential_relative_coordinates":{n:"[-1e-10,1e-10]" for n in NAMES},
 "normal_coordinate":"nu=d_infinity in [-1e-10,1e-10]",
 "corner_count":len(rows),
 "corner_extrema_justification":"Monotonicity of the exact inverse chart in each of the six coordinates on Q1 puts extrema at vertices.",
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
 "physical_admissibility":{"D1_positive":True,"D2_positive":True,"D3_positive":True,"z_strictly_between_0_and_1_2":True,"kappa_L_positive":True,"kappa_R_positive":True},
 "important_scope":"Physical admissibility of Q1 only; no filtered-curvature, response-jet, crossing-count, or six-dimensional stability certification.",
 "runtime":{"python":sys.version.split()[0],"platform":platform.platform()}
}
print(json.dumps(out,indent=2)+"\n")
