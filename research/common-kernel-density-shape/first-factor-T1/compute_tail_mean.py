import json, math, hashlib, platform, sys, os, time
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
ROOT=Path(__file__).resolve().parent
cfg=json.loads((ROOT/'input.json').read_text())
profile=[(float(z['left']),float(z['right']),float(z['m'])) for z in cfg['speed_density']]
y=float(cfg['source']); alpha=float(cfg['robin_left']); beta=float(cfg['robin_right'])
def propagate(lam,x0,x1,state):
    u=np.full_like(lam,float(state[0]),dtype=float); q=np.full_like(lam,float(state[1]),dtype=float)
    for left,right,m in profile:
        lo,hi=max(left,x0),min(right,x1)
        if hi<=lo+1e-14: continue
        k=np.sqrt(lam*m); h=hi-lo; c=np.cos(k*h); s=np.sin(k*h)
        u,q=c*u+(s/k)*q,-k*s*u+c*q
    return u,q
def char(kind,lam):
    if kind=='left':
        u,_=propagate(lam,0.0,y,(1.0,alpha)); return u
    u,q=propagate(lam,y,profile[-1][1],(0.0,1.0)); return q+beta*u
def roots(kind,N,lammax):
    qmax=math.sqrt(lammax); qgrid=np.arange(1e-5,qmax,0.05)
    vals=char(kind,qgrid*qgrid); ix=np.flatnonzero(vals[:-1]*vals[1:]<0)
    if len(ix)<N: raise RuntimeError((kind,len(ix),N))
    out=np.empty(N)
    for k,j in enumerate(ix[:N]):
        qr=brentq(lambda z:float(char(kind,np.array([z*z]))[0]),qgrid[j],qgrid[j+1],xtol=1e-13,rtol=1e-13)
        out[k]=qr*qr
    return out
Nmax=10000; N0=int(cfg['spectral_mode_count']); Lopt=7/22
lammax=max((math.pi*Nmax/Lopt)**2,(2*math.pi*(Nmax+0.5))**2)*1.02+1000
start=time.time(); ell=roots('left',Nmax,lammax); r=roots('right',Nmax,lammax); runtime=time.time()-start
n=np.arange(N0+1,Nmax+1)
means=(1/r[N0:]-1/ell[N0:])
partial=float(means.sum())
c=18/(121*math.pi**2)
rem_leading=c/(Nmax+0.5)
var_bound=1/(48*math.pi**4*(N0+0.5)**3)
result={'Nmax':Nmax,'N0':N0,'runtime_seconds':runtime,'ell_Nmax':float(ell[-1]),'r_Nmax':float(r[-1]),'ratio_ell_r_last':float(ell[-1]/r[-1]),'mean_tail_3201_to_10000':partial,'Weyl_remainder_after_10000':rem_leading,'tail_mean_estimate_after_3200':partial+rem_leading,'tail_variance_upper_bound_after_3200':var_bound,'tail_sd_upper_bound_after_3200':math.sqrt(var_bound),'asymptotic_coefficient':c,'input_sha256':hashlib.sha256((ROOT/'input.json').read_bytes()).hexdigest(),'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'environment':{'python':sys.version,'platform':platform.platform(),'numpy':np.__version__,'scipy':__import__('scipy').__version__}}
(ROOT/'tail_mean_results.json').write_text(json.dumps(result,indent=2)+'\n')
np.savez_compressed(ROOT/'tail_spectra_10000.npz',ell=ell,r=r)
print(json.dumps(result,indent=2))
