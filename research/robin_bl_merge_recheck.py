"""Independent interval recheck of the archived Robin BL merge arithmetic.

This script consumes the certified alpha_X, gamma_Z, and central-mass
subcertificate bounds recorded in the matching input manifest. It verifies
only the deterministic convex-endpoint reduction and final expectation margin;
it does not recompute those upstream subcertificates.
"""
import json, platform, sys
from pathlib import Path
import mpmath as mp
from mpmath import iv
mp.mp.dps=100
iv.dps=80
I=iv.mpf
with open(Path(__file__).with_name('robin_bl_merge_recheck_input.json'),encoding='utf-8') as f:
    cfg=json.load(f)
xlo=I(cfg['central_x_interval'][0]); xhi=I(cfg['central_x_interval'][1])
coef=I(49)/16
point_lowers=[]
lines=[]
for name,slab in cfg['slabs'].items():
    at=I(slab['alpha_t_upper'])
    au=I(slab['alpha_u_lower'])
    gz=I(slab['gamma_z_lower'])
    def denom(x):
        return at*(x**3/au+coef*(1-x)**3/gz)
    dl,dr=denom(xlo),denom(xhi)
    dmax=max(dl.b,dr.b)
    lower=1/dmax
    point_lowers.append(lower)
    lines.append(f"{name}: H/A(xlo)>{mp.nstr(1/dl.b,22)}; H/A(xhi)>{mp.nstr(1/dr.b,22)}; uniform>{mp.nstr(lower,22)}")
    assert dl.a>0 and dr.a>0 and lower>0
pointwise=min(point_lowers)
p0=I(cfg['phase_mass_lower'])
ratio=I(cfg['oscillation_ratio_upper'])
central_mass=p0/(p0+ratio*(1-p0))
expectation=central_mass*pointwise
margin=expectation-1
assert pointwise>I(cfg['acceptance']['pointwise_minimum'])
assert central_mass>I(cfg['acceptance']['central_mass_minimum'])
assert expectation>I(cfg['acceptance']['expectation_minimum'])
assert margin>I(cfg['acceptance']['margin_minimum'])
lines += [
 f"global pointwise H/A lower: {mp.nstr(pointwise,24)}",
 f"conditional central mass lower: {mp.nstr(central_mass,24)}",
 f"conditional expectation lower: {mp.nstr(expectation,24)}",
 f"strict margin lower: {mp.nstr(margin,24)}",
 "PASS: E_pi[H_t(U)] > A_X(t), hence Delta(t)>0 for 0<t<=z*<0.01103",
 f"runtime: Python {sys.version.split()[0]}, mpmath {mp.__version__}, {platform.platform()}"
]
print('\n'.join(lines))
