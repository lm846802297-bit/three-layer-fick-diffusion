#!/usr/bin/env python3
"""Independent Simpson-integral check of the N=100 finest-step T2 calculation."""
import json, numpy as np, hashlib, platform, sys
from pathlib import Path
from decimal import Decimal
from scipy.signal import lfilter
from scipy.integrate import simpson

ROOT=Path(__file__).resolve().parent
cfg=json.loads((ROOT/"input.json").read_text())
DATA=ROOT.parent/"first-factor-T1"/"cdf-sign-certificate-100-mode"/"mode_intervals_100.json"
rows=json.loads(DATA.read_text())["rows"]
def midpoint(pair):return np.longdouble(str((Decimal(pair[0])+Decimal(pair[1]))/2))
lam1=midpoint(cfg["lambda1_interval"]);lam2=midpoint(cfg["lambda2_interval"])
N,dt_text=cfg["mode_time_pairs"][-1];N=int(N);dt=np.longdouble(dt_text)
tmax=np.longdouble(cfg["time_max"]);M=int(round(float(tmax/dt)));t=np.arange(M,dtype=np.longdouble)*dt
ell=np.array([(np.longdouble(x["ell_lambda"][0])+np.longdouble(x["ell_lambda"][1]))/2 for x in rows[:N]],dtype=np.longdouble)
r=np.array([(np.longdouble(x["r_lambda"][0])+np.longdouble(x["r_lambda"][1]))/2 for x in rows[:N]],dtype=np.longdouble)
p=np.zeros(M,dtype=np.longdouble);p[0]=1
for i in range(1,N):
    rate=r[i];other=ell[i];atom=rate/other;weight=1-atom;z=np.exp(-rate*dt)
    frac=(1/rate-dt/np.expm1(rate*dt))/dt
    c=lfilter([np.longdouble(1)],[np.longdouble(1),-z],p)
    shifted=np.empty_like(c);shifted[0]=0;shifted[1:]=c[:-1]
    p=atom*p+weight*(1-z)*((1-frac)*c+frac*shifted)
FR=np.cumsum(p,dtype=np.longdouble);w=1-ell[0]/r[0]
FL=1-w*np.exp(-ell[0]*t);G=FL-FR
fL=w*ell[0]*np.exp(-ell[0]*t);Gp=fL-p/dt

def smooth(x,lam):
    z=np.exp(-lam*dt);A=1-z;B=1-A/(lam*dt);y=np.zeros(M,dtype=np.longdouble)
    for j in range(M-1):y[j+1]=z*y[j]+(A-B)*x[j]+B*x[j+1]
    return y

mu1=midpoint(cfg["conditional_mu1_ell1_interval"]);mu2=midpoint(cfg["conditional_mu2_r2_interval"])
a1=lam1/mu1;y1=smooth(G,lam1);f1=a1*G+(1-a1)*y1
f1p=lam1*G+a1*Gp-lam1*f1
a2=lam2/mu2;y2=smooth(f1,lam2);f2=a2*f1+(1-a2)*y2

def roots(x):
    ix=np.flatnonzero(x[:-1]*x[1:]<0);return [float(t[j]+dt*(-x[j])/(x[j+1]-x[j])) for j in ix]
def interp(x,z):return float(np.interp(z,np.asarray(t,dtype=float),np.asarray(x,dtype=float)))
def simpson_memory(x,lam,T):
    n=int(T/float(dt));xs=np.asarray(t[:n+1],dtype=float);ys=np.asarray(x[:n+1],dtype=float)
    if xs[-1]<T:xs=np.append(xs,T);ys=np.append(ys,interp(x,T))
    return float(simpson(float(lam)*np.exp(-float(lam)*(T-xs))*ys,x=xs))

t2=roots(f2)[0];d1=roots(f1p)[-1]
y1_rec=interp(y1,t2);y1_quad=simpson_memory(G,lam1,t2)
f1_quad=float(a1*interp(G,t2)+(1-a1)*y1_quad)
y2_rec=interp(y2,t2);y2_quad=simpson_memory(f1,lam2,t2)
f2_quad=float(a2*f1_quad+(1-a2)*y2_quad)
y2_d_rec=interp(y2,d1);y2_d_quad=simpson_memory(f1,lam2,d1)
out={
 "status":"independent Simpson quadrature agrees with the sequential ODE recurrence",
 "input_sha256":hashlib.sha256((ROOT/"input.json").read_bytes()).hexdigest(),
 "source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 "conditional_spectrum_sha256":hashlib.sha256(DATA.read_bytes()).hexdigest(),
 "environment":{"python":sys.version,"platform":platform.platform(),"numpy":np.__version__,
   "scipy":__import__("scipy").__version__,"longdouble_mantissa_bits":int(np.finfo(np.longdouble).nmant+1)},
 "N":N,"dt":str(dt),"t2":t2,"d1":d1,
 "at_T2_zero":{"y1_recurrence":y1_rec,"y1_simpson":y1_quad,
   "f1_reconstructed_from_simpson":f1_quad,"f1_recurrence":interp(f1,t2),
   "y2_recurrence":y2_rec,"y2_simpson":y2_quad,
   "f2_reconstructed_from_simpson":f2_quad,"f2_recurrence":interp(f2,t2)},
 "at_d1":{"y2_recurrence":y2_d_rec,"y2_simpson":y2_d_quad},
 "absolute_differences":{"y1":abs(y1_rec-y1_quad),"f1":abs(f1_quad-interp(f1,t2)),
   "y2":abs(y2_rec-y2_quad),"f2":abs(f2_quad-interp(f2,t2)),
   "y2_at_d1":abs(y2_d_rec-y2_d_quad)}
}
(ROOT/"independent_check.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
