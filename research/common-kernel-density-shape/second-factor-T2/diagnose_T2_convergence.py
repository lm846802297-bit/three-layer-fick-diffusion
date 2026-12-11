#!/usr/bin/env python3
"""Finite-mode T2 diagnostic using the certified conditional spectrum."""
import json, numpy as np, time, hashlib, platform, sys
from pathlib import Path
from decimal import Decimal
from scipy.signal import lfilter

ROOT=Path(__file__).resolve().parent
cfg=json.loads((ROOT/"input.json").read_text())
DATA=ROOT.parent/"first-factor-T1"/"cdf-sign-certificate-100-mode"/"mode_intervals_100.json"
rows=json.loads(DATA.read_text())["rows"]
def midpoint(pair):
    return np.longdouble(str((Decimal(pair[0])+Decimal(pair[1]))/2))
lam1=midpoint(cfg["lambda1_interval"])
lam2=midpoint(cfg["lambda2_interval"])
mu1=midpoint(cfg["conditional_mu1_ell1_interval"])
mu2=midpoint(cfg["conditional_mu2_r2_interval"])
results=[]

for N,dt_text in cfg["mode_time_pairs"]:
    N=int(N);dt=np.longdouble(dt_text);tmax=np.longdouble(cfg["time_max"])
    M=int(round(float(tmax/dt)));t=np.arange(M,dtype=np.longdouble)*dt
    ell=np.array([(np.longdouble(x["ell_lambda"][0])+np.longdouble(x["ell_lambda"][1]))/2 for x in rows[:N]],dtype=np.longdouble)
    r=np.array([(np.longdouble(x["r_lambda"][0])+np.longdouble(x["r_lambda"][1]))/2 for x in rows[:N]],dtype=np.longdouble)

    p=np.zeros(M,dtype=np.longdouble);p[0]=1
    start=time.time()
    for i in range(1,N):
        rate=r[i];other=ell[i];atom=rate/other;weight=1-atom;z=np.exp(-rate*dt)
        frac=(1/rate-dt/np.expm1(rate*dt))/dt
        c=lfilter([np.longdouble(1)],[np.longdouble(1),-z],p)
        shifted=np.empty_like(c);shifted[0]=0;shifted[1:]=c[:-1]
        p=atom*p+weight*(1-z)*((1-frac)*c+frac*shifted)

    FR=np.cumsum(p,dtype=np.longdouble)
    w=1-ell[0]/r[0]
    FL=1-w*np.exp(-ell[0]*t)
    G=FL-FR
    fL=w*ell[0]*np.exp(-ell[0]*t)
    Gp=fL-p/dt

    def smooth(inp,lam):
        z=np.exp(-lam*dt);A=1-z;B=1-A/(lam*dt)
        y=np.zeros(M,dtype=np.longdouble)
        for j in range(M-1):
            y[j+1]=z*y[j]+(A-B)*inp[j]+B*inp[j+1]
        return y

    a1=lam1/mu1;y1=smooth(G,lam1);f1=a1*G+(1-a1)*y1
    f1p=lam1*G+a1*Gp-lam1*f1
    a2=lam2/mu2;y2=smooth(f1,lam2);f2=a2*f1+(1-a2)*y2

    def roots(x):
        ix=np.flatnonzero(x[:-1]*x[1:]<0);out=[]
        for j in ix:out.append(float(t[j]+dt*(-x[j])/(x[j+1]-x[j])))
        return out
    def interp(x,z):
        return float(np.interp(z,np.asarray(t,dtype=float),np.asarray(x,dtype=float)))

    f1_roots=roots(f1);f1p_roots=roots(f1p);f2_roots=roots(f2)
    d=f1p_roots[-1] if len(f1p_roots)>=2 else None
    values={
        "f1_at_d":interp(f1,d) if d else None,
        "y2_at_d":interp(y2,d) if d else None,
        "f2_at_d":interp(f2,d) if d else None,
        "f1prime_at_c1":interp(f1p,f1_roots[0]) if f1_roots else None,
        "f1prime_after_d":interp(f1p,d+2*float(dt)) if d else None,
        "f1_at_f2_zero":interp(f1,f2_roots[0]) if f2_roots else None,
        "f1prime_at_f2_zero":interp(f1p,f2_roots[0]) if f2_roots else None,
        "input_log_decay_rate_at_f2_zero":(-interp(f1p,f2_roots[0])/interp(f1,f2_roots[0])) if f2_roots else None
    }
    results.append({"N":N,"dt":dt_text,"f1_roots":f1_roots,"f1prime_roots":f1p_roots,
        "f2_roots":f2_roots,"d1":d,"values":values,"runtime_seconds":time.time()-start})

out={
 "status":"finite-mode convergence diagnostics only; not an interval certificate",
 "input_sha256":hashlib.sha256((ROOT/"input.json").read_bytes()).hexdigest(),
 "source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 "conditional_spectrum_sha256":hashlib.sha256(DATA.read_bytes()).hexdigest(),
 "environment":{"python":sys.version,"platform":platform.platform(),
    "processor":next((x.split(":",1)[1].strip() for x in Path("/proc/cpuinfo").read_text().splitlines() if x.startswith("model name")),platform.processor()),
    "logical_cpu_count":__import__("os").cpu_count(),"numpy":np.__version__,
    "scipy":__import__("scipy").__version__,"longdouble_mantissa_bits":int(np.finfo(np.longdouble).nmant+1)},
 "parameters":{"lambda1":str(lam1),"mu1":str(mu1),"a1":str(lam1/mu1),
    "lambda2":str(lam2),"mu2":str(mu2),"a2":str(lam2/mu2)},
 "mode_time_convergence":results
}
(ROOT/"results.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
