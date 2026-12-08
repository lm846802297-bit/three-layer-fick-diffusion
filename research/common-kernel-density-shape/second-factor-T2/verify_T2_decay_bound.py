#!/usr/bin/env python3
"""Outward-interval global logarithmic-decay bound for the second factor."""
import json, hashlib, platform, sys
from pathlib import Path
import mpmath as mp
ROOT=Path(__file__).resolve().parent
cfg=json.loads((ROOT/"decay_bound_input.json").read_text())
mp.mp.dps=100;mp.iv.dps=80;iv=mp.iv

def I(pair): return iv.mpf([str(pair[0]),str(pair[1])])
def bounds(x): return mp.mpf(x._mpi_[0]),mp.mpf(x._mpi_[1])

lam=I(cfg["lambda1_interval"]);ell1=I(cfg["ell1_interval"]);r1=I(cfg["r1_interval"])
mu2=I(cfg["mu2_interval"]);lam2=I(cfg["lambda2_interval"])
a=lam/ell1;w=1-ell1/r1
u08=iv.mpf(cfg["u_0p08_lower"]);y025=iv.mpf(cfg["y1_0p025_upper"])
D0=-iv.mpf(cfg["I1_0p08_upper"])
G025=iv.mpf(cfg["G_0p025_upper"]);Ginc=iv.mpf(cfg["G_increment_0p025_to_0p03_upper"])

a_lo,_=bounds(a);a_lo_iv=iv.mpf([str(a_lo),str(a_lo)])
q1_025_upper=a_lo_iv*G025+(1-a_lo_iv)*y025
vstar=a*u08-(1-a)*y025
fL025=w*ell1*iv.exp(-ell1*iv.mpf(".025"))
compact=lam+a*fL025/vstar
tail=lam+(a/(1-a))*w*ell1/(lam*D0)*iv.exp(-(ell1-lam)*iv.mpf(".08"))
_,vstar_lo=bounds(vstar);_,fL025_hi=bounds(fL025)
_,q1_hi=bounds(q1_025_upper);_,compact_hi=bounds(compact);_,tail_hi=bounds(tail)
mu2_lo,_=bounds(mu2);lam2_lo,_=bounds(lam2);lam_hi=bounds(lam)[1]
checks={
 "q1_0p025_negative":q1_hi<0,
 "G_increment_negative":bounds(Ginc)[1]<0,
 "vstar_positive":vstar_lo>0,
 "compact_decay_rate_below_mu2":compact_hi<mu2_lo,
 "tail_decay_rate_below_mu2":tail_hi<mu2_lo,
 "lambda2_greater_than_lambda1":lam2_lo>lam_hi,
 "mu2_greater_than_lambda1":mu2_lo>lam_hi,
 "D0_positive":D0>0
}
if not all(checks.values()):raise RuntimeError(checks)
source_sha=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
input_sha=hashlib.sha256((ROOT/"decay_bound_input.json").read_bytes()).hexdigest()
out={
 "status":"outward-interval global bound on the logarithmic decay rate of -T1G; second-factor crossing criterion passed",
 "environment":{"python":sys.version,"platform":platform.platform(),
  "processor":next((x.split(":",1)[1].strip() for x in Path("/proc/cpuinfo").read_text().splitlines() if x.startswith("model name")),platform.processor()),
  "logical_cpu_count":__import__("os").cpu_count(),"mpmath":mp.__version__,"mp_dps":mp.mp.dps,"interval_dps":iv.dps},
 "source_sha256":source_sha,"input_sha256":input_sha,"source_refs":cfg["source_refs"],
 "certified_intermediate_bounds":{
  "a1_interval":str(a),"w1_interval":str(w),"u_0p08_lower":str(u08),
  "y1_0p025_upper":str(y025),"D0_lower":str(D0),
  "q1_0p025_upper":str(q1_025_upper),"vstar_lower":str(vstar_lo),
  "fL_0p025_upper":str(fL025_hi)},
 "decay_rate_bounds":{
  "compact_interval_upper_t_0p025_to_0p08":str(compact_hi),
  "late_interval_upper_t_ge_0p08":str(tail_hi),
  "mu2_lower":str(mu2_lo),"global_upper":str(max(compact_hi,tail_hi))},
 "checks":checks
}
(ROOT/"decay_bound_results.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
