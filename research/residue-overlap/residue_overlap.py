import json, hashlib, platform, sys
from pathlib import Path
import numpy as np, mpmath as mp, scipy
from scipy.optimize import brentq
ROOT=Path(__file__).resolve().parent
cfg=json.loads((ROOT/"input.json").read_text())
profile=[tuple(map(float,z)) for z in cfg["profile"]]; y=cfg["source"]; a,b=cfg["Robin"]; N=cfg["modes"]
def prop(lam,x0,x1,state):
 u=np.full_like(lam,float(state[0]));v=np.full_like(lam,float(state[1]))
 for l0,r0,m in profile:
  lo=max(l0,x0);hi=min(r0,x1)
  if hi>lo+1e-14:
   k=np.sqrt(lam*m);z=k*(hi-lo);c=np.cos(z);s=np.sin(z);u,v=c*u+s/k*v,-k*s*u+c*v
 return u,v
def cL(lam):return prop(lam,0,y,(1,a))[0]
def cR(lam):
 u,v=prop(lam,y,profile[-1][1],(0,1));return v+b*u
def roots(fun):
 grid=np.linspace(1e-8,cfg["lambda_max"],cfg["grid_points"]);v=fun(grid);ix=np.flatnonzero(v[:-1]*v[1:]<0)
 if len(ix)<N:raise RuntimeError("insufficient spectral roots")
 return np.array([brentq(lambda z:float(fun(np.array([z]))[0]),grid[j],grid[j+1],xtol=1e-12,rtol=1e-13) for j in ix[:N]])
ell=roots(cL);rr=roots(cR);mu=np.minimum(ell,rr);nu=np.maximum(ell,rr);delta=np.sign(ell-rr).astype(int)
mp.mp.dps=cfg["mp_dps"];M=[mp.mpf(str(z)) for z in mu];V=[mp.mpf(str(z)) for z in nu]
alphaR=[V[j] if delta[j]>0 else M[j] for j in range(N)]
alphaL=[V[j] if delta[j]<0 else M[j] for j in range(N)]
coeff=[];overlap=[]
for k in range(N):
 if delta[k]>0: alpha=alphaR;d=sum(alpha[j]>M[k] for j in range(k));pref=mp.mpf(str(cfg["P_R"]))
 else: alpha=alphaL;d=sum(alpha[j]>M[k] for j in range(k));pref=-mp.mpf(str(cfg["P_L"]))
 c=pref*M[k]*(1-M[k]/V[k])
 for j in range(N):
  if j!=k:c *= (1-M[k]/alpha[j])/(1-M[k]/M[j])
 coeff.append(c);overlap.append(int(d))
def f(t):return mp.fsum(coeff[k]*mp.e**(-M[k]*t) for k in range(N))
ts=np.geomspace(cfg["t_min"],cfg["t_max"],cfg["time_grid_points"]);vals=np.array([float(f(float(t))) for t in ts]);ix=np.flatnonzero(vals[:-1]*vals[1:]<0);brackets=[];zeros=[]
for j in ix:
 lo,hi=float(ts[j]),float(ts[j+1]);z=brentq(lambda q:float(f(q)),lo,hi,xtol=5e-15,rtol=1e-14);brackets.append([lo,hi]);zeros.append(z)
res={"status":"finite-N exact partial-fraction calculation using double-precision transfer-matrix eigenvalues and 80-digit residue arithmetic; not an infinite-spectrum certificate",
"environment":{"python":sys.version,"platform":platform.platform(),"cpu":next((q.split(":",1)[1].strip() for q in Path("/proc/cpuinfo").read_text().splitlines() if q.startswith("model name")),platform.processor()),"logical_cpus":__import__("os").cpu_count(),"numpy":np.__version__,"scipy":scipy.__version__,"mpmath":mp.__version__,"mp_dps":mp.mp.dps},
"modes":N,"ell":ell.tolist(),"r":rr.tolist(),"diagonal_spectral_signs":delta.tolist(),"diagonal_sign_changes":int(np.sum(delta[1:]!=delta[:-1])),"overlap_counts":overlap,"residue_signs":[int(mp.sign(z)) for z in coeff],"residue_sign_changes":int(sum(mp.sign(coeff[j])!=mp.sign(coeff[j-1]) for j in range(1,N))),"residue_coefficients":[float(z) for z in coeff],"density_zero_brackets":brackets,"density_zeros":zeros,"density_sign_samples":{str(t):float(f(t)) for t in cfg["sample_times"]},
"qualification":"The partial-fraction density is exact for the N-mode rational truncation. Eigenvalues are double-precision roots. The time scan detects sign-changing zeros and does not certify tangential zeros or the N-to-infinity limit."}
res["input_sha256"]=hashlib.sha256((ROOT/"input.json").read_bytes()).hexdigest();res["source_sha256"]=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
(ROOT/"results.json").write_text(json.dumps(res,indent=2)+"\n")
print(json.dumps({k:res[k] for k in ["diagonal_sign_changes","overlap_counts","residue_signs","residue_sign_changes","density_zero_brackets","density_zeros","input_sha256","source_sha256"]},indent=2))
