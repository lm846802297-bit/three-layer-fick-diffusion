#!/usr/bin/env python3
"""Outward-interval verification of first-factor exponential-moment bounds."""
import hashlib,json,platform,sys,os
from pathlib import Path
import mpmath as mp

ROOT=Path(__file__).resolve().parent
cfg=json.loads((ROOT/"interval_bounds_input.json").read_text())
mp.iv.dps=int(cfg["provenance"]["interval_precision_decimal_digits"])
mp.mp.dps=100
iv=mp.iv

def bounds(x):
    return mp.mpf(x._mpi_[0]),mp.mpf(x._mpi_[1])

def sign(x):
    lo,hi=bounds(x)
    if lo>0:return 1
    if hi<0:return -1
    return 0

segments=[(mp.mpf(str(cfg["speed_density"][j]["m"])),
           mp.mpf(z[0])/mp.mpf(z[1]))
          for j,z in enumerate(cfg["exact_layer_widths"])]
lamlo_s,lamhi_s=cfg["lambda1_interval"]
lam=iv.mpf([lamlo_s,lamhi_s])

def full_characteristic(L):
    u=iv.mpf([1,1]);v=iv.mpf([4,4])
    for m,h in segments:
        k=iv.sqrt(L*m);z=k*h;c=iv.cos(z);s=iv.sin(z)
        u,v=c*u+(s/k)*v,-k*s*u+c*v
    return v+4*u

def phase_zero_count(u,v,k,h):
    phi=iv.atan2(u,v/k); plo,phi_hi=bounds(phi)
    if phi_hi<0: phi=phi+iv.pi
    elif plo<0<phi_hi: raise RuntimeError("Pruefer phase branch ambiguous")
    total=phi+k*h;tlo,thi=bounds(total);pilo,pihi=bounds(iv.pi)
    nlo=int(mp.floor(tlo/pihi));nhi=int(mp.floor(thi/pilo))
    if nlo!=nhi: raise RuntimeError("Pruefer zero count ambiguous")
    return nlo

def full_zero_count(Lpoint):
    L=iv.mpf([Lpoint,Lpoint]);u=iv.mpf([1,1]);v=iv.mpf([4,4]);count=0
    for m,h in segments:
        k=iv.sqrt(L*m);count+=phase_zero_count(u,v,k,h)
        z=k*h;c=iv.cos(z);s=iv.sin(z)
        u,v=c*u+(s/k)*v,-k*s*u+c*v
    return count

f_lo=full_characteristic(iv.mpf([lamlo_s,lamlo_s]))
f_hi=full_characteristic(iv.mpf([lamhi_s,lamhi_s]))
if sign(f_lo)!=1 or sign(f_hi)!=-1:
    raise RuntimeError("lambda1 endpoint characteristic signs failed")
zero_counts=[full_zero_count(lamlo_s),full_zero_count(lamhi_s)]
if zero_counts != [0,0]:
    raise RuntimeError(f"lambda1 first-mode zero counts failed: {zero_counts}")

ell=[iv.mpf(z) for z in cfg["conditional_spectrum_intervals"]["ell"]]
r=[iv.mpf(z) for z in cfg["conditional_spectrum_intervals"]["r"]]
for j in range(1,7):
    if bounds(r[j])[1]>=bounds(ell[j])[0]:
        raise RuntimeError(f"conditional spectral ordering failed at mode {j+1}")

r8=4*iv.pi**2*iv.mpf("7.5")**2
sumtail=(1/iv.mpf("7.5")**2+1/iv.mpf("6.5"))/(4*iv.pi**2)
ML=(1-lam/r[0])/(1-lam/ell[0])
logfirst=iv.mpf([0,0])
for j in range(1,7):
    logfirst+=iv.log((1-lam/ell[j])/(1-lam/r[j]))
logtail=lam/(1-lam/r8)*sumtail
MR=iv.exp(logfirst+logtail)
MLlo,_=bounds(ML);_,MRhi=bounds(MR);lamlo,lamhi=bounds(lam)
Dlo=(MLlo-MRhi)/lamhi

p=iv.mpf(str(cfg["mgf_parameter"]))
logfirstp=iv.mpf([0,0])
for j in range(1,7):
    logfirstp+=iv.log((1-p/ell[j])/(1-p/r[j]))
logtailp=p/(1-p/r8)*sumtail
MRp=iv.exp(logfirstp+logtailp)
_,MRphi_hi=bounds(MRp)
t08=mp.mpf(str(cfg["times"]["hazard_tail_time"]))
t025=mp.mpf(str(cfg["times"]["memory_upper_time"]))

ell1lo,ell1hi=bounds(ell[0]);r1lo,r1hi=bounds(r[0])
w=1-ell[0]/r[0];wlo,whi=bounds(w)
gaplo=ell1lo-lamhi;gaphi=ell1hi-lamlo
tail025=whi/gaplo*mp.e**(-gaplo*t025)
I025=-Dlo+tail025
y025=lamhi*mp.e**(-lamlo*t025)*I025
tail08=whi/gaplo*mp.e**(-gaplo*t08)
I08=-Dlo+tail08
SR08=MRphi_hi*mp.e**(-mp.mpf(str(cfg["mgf_parameter"]))*t08)
SL08=wlo*mp.e**(-ell1hi*t08)
u08=SL08-SR08
threshold=lamlo/gaphi
ratio=y025/u08
checks={
 "lambda1_endpoint_signs":[sign(f_lo),sign(f_hi)],
 "lambda1_endpoint_zero_counts":zero_counts,
 "ML_gt_MR_lambda":MLlo>MRhi,
 "I_0p08_negative":I08<0,
 "u_0p08_positive":u08>0,
 "memory_ratio_below_threshold":ratio<threshold
}
if not all(checks.values()): raise RuntimeError(checks)

result={
 "status":"outward-interval moment and Chernoff bounds passed",
 "environment":{"python":sys.version,"platform":platform.platform(),
  "processor":next((z.split(":",1)[1].strip() for z in Path("/proc/cpuinfo").read_text().splitlines() if z.startswith("model name")),platform.processor()),
  "logical_cpu_count":os.cpu_count(),"mpmath":mp.__version__,"interval_dps":iv.dps},
 "input_sha256":hashlib.sha256((ROOT/"interval_bounds_input.json").read_bytes()).hexdigest(),
 "source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 "lambda1":{"interval":cfg["lambda1_interval"],"endpoint_signs":[sign(f_lo),sign(f_hi)],"endpoint_zero_counts":zero_counts},
 "tail":{"r8_lower":str(r8),"sum_1_over_r_n_n_ge_8_upper":str(sumtail)},
 "moments":{"ML_interval":str(ML),"MR_lambda_upper":str(MR),"D_lower":str(Dlo),"MR_90_upper":str(MRp)},
 "late_bounds":{"tail_integral_0p025_upper":str(tail025),"I_0p025_upper":str(I025),"y_0p025_upper":str(y025),
  "tail_integral_0p08_upper":str(tail08),"I_0p08_upper":str(I08),"S_R_0p08_upper":str(SR08),
  "S_L_0p08_lower":str(SL08),"u_0p08_lower":str(u08)},
 "threshold":{"a_over_1_minus_a_lower":str(threshold),"y025_over_u08_upper":str(ratio)},
 "checks":checks
}
(ROOT/"interval_bounds_results.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
