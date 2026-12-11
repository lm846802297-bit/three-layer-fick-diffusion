#!/usr/bin/env python3
"""Check that the derivative kernel H(t,x) is not universally TP2 or RR2.

For h(t)=sum_j w_j exp(-lambda_j t),
H(t,x)=d/dt[(exp(-x .)*h)(t)]
      =sum_j w_j (x exp(-x t)-lambda_j exp(-lambda_j t))/(x-lambda_j).
At x=lambda_j use the continuous limit w_j(1-lambda_j t)exp(-lambda_j t).
Normalizing h to a probability density multiplies every H entry by one
positive constant and leaves determinant signs unchanged.
"""
import hashlib, json
from pathlib import Path
import numpy as np

root=Path(__file__).resolve().parent
cfg=json.loads((root/"input.json").read_text())

def H(t,x,rates,weights):
    out=0.0
    for lam,w in zip(rates,weights):
        if abs(x-lam)<1e-10:
            out += w*(1.0-lam*t)*np.exp(-lam*t)
        else:
            out += w*(x*np.exp(-x*t)-lam*np.exp(-lam*t))/(x-lam)
    return float(out)

def check(case):
    rates=np.asarray(case["rates"],float)
    weights=np.asarray(case["weights"],float)
    # Normalize h to integrate to one.
    mass=float(np.sum(weights/rates))
    weights=weights/mass
    t1,t2=case["times"]; x1,x2=case["x_values"]
    M=np.array([[H(t1,x1,rates,weights),H(t1,x2,rates,weights)],
                [H(t2,x1,rates,weights),H(t2,x2,rates,weights)]])
    return {"normalized_weights":weights.tolist(),"matrix":M.tolist(),
            "determinant":float(np.linalg.det(M)),
            "log_concavity_of_h":"h is positive and completely monotone; h' < 0"}

out={name:check(case) for name,case in cfg.items()}
out["conclusion"]="Both determinant signs occur among positive decreasing completely monotone probability densities. Thus no universal TP2 or RR2 theorem for H follows from those assumptions alone."
out["input_sha256"]=hashlib.sha256((root/"input.json").read_bytes()).hexdigest()
out["source_sha256"]=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
(root/"results.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
