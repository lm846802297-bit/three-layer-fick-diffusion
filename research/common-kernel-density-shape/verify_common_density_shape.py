#!/usr/bin/env python3
"""Finite-N shape diagnostic for the common-delay density kappa_N=K_N'."""
import json, hashlib
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parent
cfg=json.loads((ROOT/"input.json").read_text())
lam=np.asarray(cfg["lambda_full_RR_first_10"],float)
mu=np.asarray(cfg["mu_spectral_min_first_10"],float)
N=len(lam)
if not (np.all(np.diff(lam)>0) and np.all(np.diff(mu)>0) and np.all(lam<mu)):
    raise ValueError("expected increasing spectra and lambda_n < mu_n")
c=[]
for k,L in enumerate(lam):
    z=-(1.0/L)*(1.0-L/mu[k])
    for j,M in enumerate(mu):
        if j!=k: z *= (1.0-L/M)/(1.0-L/lam[j])
    c.append(z)
c=np.asarray(c)
a=-lam*c
def deriv(t,n):
    return float(np.sum(a*(-lam)**n*np.exp(-lam*t)))
def log_curvature(t):
    f=deriv(t,0); fp=deriv(t,1); fpp=deriv(t,2)
    return fpp/f-(fp/f)**2
rows=[]
for t in cfg["times"]:
    rows.append({"t":t,"kappa":deriv(t,0),"kappa_prime":deriv(t,1),
                 "log_kappa_second":log_curvature(t)})
lo,hi=.1,.2
for _ in range(80):
    mid=(lo+hi)/2
    if log_curvature(mid)>0: hi=mid
    else: lo=mid
out={"status":"finite 10-mode diagnostic; not an infinite-spectrum theorem",
     "input_sha256":hashlib.sha256((ROOT/"input.json").read_bytes()).hexdigest(),
     "source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     "lambda":lam.tolist(),"mu":mu.tolist(),
     "cdf_partial_fraction_coefficients":c.tolist(),
     "density_partial_fraction_coefficients":a.tolist(),
     "density_coefficient_signs":np.sign(a).astype(int).tolist(),
     "samples":rows,"log_curvature_zero_bracket":[lo,hi],
     "interpretation":"The finite common-delay density is decreasing on the sampled range, but its log curvature changes from negative to positive near t=0.1014619321. Thus the finite density is not globally log-concave and its translation kernel is not TP2. This rules out a direct PF2-density variation-diminishing proof at this truncation."}
(ROOT/"results.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps({"density_coefficients":out["density_partial_fraction_coefficients"],
 "log_curvature_zero_bracket":out["log_curvature_zero_bracket"],"samples":rows},indent=2))
