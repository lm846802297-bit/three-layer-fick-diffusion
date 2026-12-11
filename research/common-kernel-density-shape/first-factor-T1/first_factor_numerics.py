#!/usr/bin/env python3
"""Local finite-mode first-factor calculation for the three-layer Robin benchmark."""
from __future__ import annotations
import hashlib,json,math,os,platform,sys,time
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.signal import lfilter

ROOT=Path(__file__).resolve().parent
cfg=json.loads((ROOT/"input.json").read_text())
profile=[(float(z["left"]),float(z["right"]),float(z["m"])) for z in cfg["speed_density"]]
ys=float(cfg["source"]); alpha=float(cfg["robin_left"]); beta=float(cfg["robin_right"])
lam=float(cfg["lambda1_full_robin_robin"])

def propagate(L,x0,x1,state):
    u=np.full_like(L,float(state[0]),dtype=float); v=np.full_like(L,float(state[1]),dtype=float)
    for left,right,m in profile:
        lo=max(left,x0); hi=min(right,x1)
        if hi<=lo+1e-14: continue
        k=np.sqrt(L*m); h=hi-lo; c=np.cos(k*h); s=np.sin(k*h)
        u,v=c*u+(s/k)*v,-k*s*u+c*v
    return u,v

def characteristic(side,L):
    if side=="left": return propagate(L,0.0,ys,(1.0,alpha))[0]
    u,v=propagate(L,ys,profile[-1][1],(0.0,1.0))
    return v+beta*u

def spectrum(side,N,lmax,qstep):
    q=np.arange(1e-5,math.sqrt(lmax),qstep)
    vals=characteristic(side,q*q)
    idx=np.flatnonzero(vals[:-1]*vals[1:]<0)
    if len(idx)<N: raise RuntimeError((side,len(idx),N))
    roots=[]
    for j in idx[:N]:
        z=brentq(lambda x:float(characteristic(side,np.array([x*x]))[0]),
                 q[j],q[j+1],xtol=1e-13,rtol=1e-13)
        roots.append(z*z)
    return np.asarray(roots)

def residual_cdf(ell,r,dt,tmax):
    M=int(round(tmax/dt)); mass=np.zeros(M); mass[0]=1.0
    for rate,other in zip(r[1:],ell[1:]):
        atom=rate/other; weight=1.0-atom; z=np.exp(-rate*dt)
        frac=(1.0/rate-dt/np.expm1(rate*dt))/dt
        frac=min(1.0,max(0.0,float(frac)))
        c=lfilter([1.0],[1.0,-z],mass)
        shifted=np.empty_like(c); shifted[0]=0.0; shifted[1:]=c[:-1]
        mass=atom*mass+weight*(1.0-z)*((1.0-frac)*c+frac*shifted)
    cdf=np.cumsum(mass); t=np.arange(M)*dt
    w=1.0-ell[0]/r[0]
    FL=1.0-w*np.exp(-ell[0]*t)
    G=FL-cdf
    fL=w*ell[0]*np.exp(-ell[0]*t); fR=mass/dt
    Gp=fL-fR
    zlam=np.exp(-lam*dt); A=1.0-zlam; B=1.0-A/(lam*dt)
    y=np.zeros(M)
    for j in range(M-1): y[j+1]=zlam*y[j]+(A-B)*G[j]+B*G[j+1]
    a=lam/ell[0]; q=a*G+(1.0-a)*y
    hazard=fR/np.maximum(1.0-cdf,1e-300)
    return t,G,Gp,q,y,hazard,cdf,mass

rows=[]; points=[]; final=None
for N,dt in cfg["mode_time_step_pairs"]:
    N=int(N); dt=float(dt); Lopt=7.0/22.0
    lmax=max((math.pi*N/Lopt)**2,(2.0*math.pi*(N+0.5))**2)*1.02+1000.0
    ts=time.time(); ell=spectrum("left",N,lmax,cfg["spectral_scan_step_sqrt_lambda"])
    r=spectrum("right",N,lmax,cfg["spectral_scan_step_sqrt_lambda"]); spec_time=time.time()-ts
    ts=time.time(); t,G,Gp,q,y,haz,cdf,mass=residual_cdf(ell,r,dt,cfg["time_max"]); conv_time=time.time()-ts
    roots=[]
    for j in np.flatnonzero(q[:-1]*q[1:]<0):
        tr=t[j]+dt*(-q[j])/(q[j+1]-q[j]); z=(tr-t[j])/dt
        gv=G[j]+z*(G[j+1]-G[j]); gpv=Gp[j]+z*(Gp[j+1]-Gp[j])
        roots.append({"t":float(tr),"G":float(gv),"Gprime":float(gpv),
                      "log_decay_rate":float(-gpv/gv),
                      "threshold_margin":float(ell[0]+gpv/gv)})
    ig=np.flatnonzero(G[:-1]*G[1:]<0)
    gc=float(t[ig[0]]+dt*(-G[ig[0]])/(G[ig[0]+1]-G[ig[0]])) if len(ig) else None
    mask=t>=gc
    rows.append({"N":N,"dt":dt,"ell1":float(ell[0]),"r1":float(r[0]),"r2":float(r[1]),
      "G_cross":gc,"T1G_roots":roots,
      "hazard_min_after_G_cross_to_tmax":float(haz[mask].min()),
      "hazard_min_time":float(t[mask][haz[mask].argmin()]),
      "memory_at_tmax":float(y[-1]),"T1G_at_tmax":float(q[-1]),
      "spectral_runtime_seconds":spec_time,"convolution_runtime_seconds":conv_time})
    if N in (800,1600,3200):
        points.append({"N":N,"dt":dt,"values":{
          str(x):{"G":float(np.interp(x,t,G)),"Gprime":float(np.interp(x,t,Gp)),
                  "T1G":float(np.interp(x,t,q)),"memory":float(np.interp(x,t,y)),
                  "F_R":float(np.interp(x,t,cdf)),"hazard_R":float(np.interp(x,t,haz))}
          for x in cfg["diagnostic_times"]}})
    if N==3200: final=(t,G,Gp,q,y,haz,cdf,mass,ell,r)

source_sha=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
input_sha=hashlib.sha256((ROOT/"input.json").read_bytes()).hexdigest()
result={"status":"finite-mode mean-preserving time-grid calculation; numerical diagnostics, not an infinite-spectrum interval certificate",
 "environment":{"python":sys.version,"platform":platform.platform(),
 "processor":next((z.split(":",1)[1].strip() for z in Path("/proc/cpuinfo").read_text().splitlines() if z.startswith("model name")),
                  platform.processor()),"logical_cpu_count":os.cpu_count(),
 "numpy":np.__version__,"scipy":__import__("scipy").__version__},
 "input_sha256":input_sha,"source_sha256":source_sha,"convergence":rows,
 "fixed_time_diagnostics":points,
 "method_note":"Each exponential factor is replaced by a two-point neighboring-grid distribution with exact mean. Sequential recurrence is used; no FFT wraparound."}
(ROOT/"numerical_results.json").write_text(json.dumps(result,indent=2)+"\n")
if final:
    t,G,Gp,q,y,haz,cdf,mass,ell,r=final
    np.savez_compressed(ROOT/"arrays_N3200.npz",t=t,G=G,Gprime=Gp,T1G=q,memory=y,hazard=haz,F_R=cdf,mass=mass,ell=ell,r=r)
    np.savetxt(ROOT/"ell.txt",ell,fmt="%.17g"); np.savetxt(ROOT/"r.txt",r,fmt="%.17g")
    with (ROOT/"spectra_N3200.csv").open("w") as f:
        f.write("n,ell_n,r_n\n")
        for i,(e,z) in enumerate(zip(ell,r),1): f.write(f"{i},{e:.17g},{z:.17g}\n")
print(json.dumps(result,indent=2))
