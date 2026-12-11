import mpmath as mp, numpy as np, json, hashlib, platform, sys
from scipy.optimize import brentq
from pathlib import Path
ROOT=Path(__file__).resolve().parent
cfg=json.loads((ROOT/'compact_kprime_input.json').read_text())
assert cfg['profile']==[[0.0,0.015151515151515152,25.0],[0.015151515151515152,0.5,0.25],[0.5,1.0,1.0]]
assert cfg['source']==0.5 and cfg['robin']==[4.0,4.0]
mp.mp.dps=cfg['mp_dps']; mp.iv.dps=cfg['iv_dps']
N=cfg['mode_count']; M=cfg['compact_subintervals']
profile=[(0.,1/66,25.),(1/66,.5,.25),(.5,1.,1.)]
def prop(lam,x0,x1,state):
 u=np.full_like(lam,float(state[0]));v=np.full_like(lam,float(state[1]))
 for l0,r0,m in profile:
  lo=max(l0,x0);hi=min(r0,x1)
  if hi>lo+1e-14:
   k=np.sqrt(lam*m);z=k*(hi-lo);c=np.cos(z);s=np.sin(z);u,v=c*u+s/k*v,-k*s*u+c*v
 return u,v
def cl(lam):return prop(lam,0,.5,(1,4))[0]
def cr(lam):
 u,v=prop(lam,.5,1,(0,1));return v+4*u
grid=np.linspace(1e-8,cfg['lambda_max'],cfg['root_grid_points'])
def roots(fun):
 vals=fun(grid);ix=np.flatnonzero(vals[:-1]*vals[1:]<0)
 return np.array([brentq(lambda z:float(fun(np.array([z]))[0]),grid[j],grid[j+1],xtol=1e-12,rtol=1e-13) for j in ix[:N]])
ell0=roots(cl);rr0=roots(cr)
def charL(k):
 q1=5*k;z1=q1/66;u1=mp.cos(z1)+4*mp.sin(z1)/q1;v1=-q1*mp.sin(z1)+4*mp.cos(z1);z2=8*k/33
 return mp.cos(z2)*u1+2*mp.sin(z2)/k*v1
def charR(k):return mp.cos(k/2)+4*mp.sin(k/2)/k
def bisect(fun,k0):
 k=mp.sqrt(mp.mpf(str(k0)));lo=k-mp.mpf('.2');hi=k+mp.mpf('.2');flo=fun(lo);fhi=fun(hi)
 if flo*fhi>0:raise RuntimeError('bad initial bracket')
 for _ in range(cfg['root_bisections']):
  mid=(lo+hi)/2;fm=fun(mid)
  if flo*fm<=0:hi=mid;fhi=fm
  else:lo=mid;flo=fm
 return lo,hi
L=[bisect(charL,z) for z in ell0];R=[bisect(charR,z) for z in rr0]
# Directed interval verification of root brackets using interval evaluation at endpoints.
def iv_charL(k):
 q1=5*k;z1=q1/66;u1=mp.iv.cos(z1)+4*mp.iv.sin(z1)/q1;v1=-q1*mp.iv.sin(z1)+4*mp.iv.cos(z1);z2=8*k/33
 return mp.iv.cos(z2)*u1+2*mp.iv.sin(z2)/k*v1
def iv_charR(k):return mp.iv.cos(k/2)+4*mp.iv.sin(k/2)/k
for roots_,fun in [(L,iv_charL),(R,iv_charR)]:
 for lo,hi in roots_:
  vlo=fun(mp.iv.mpf([str(lo),str(lo)]));vhi=fun(mp.iv.mpf([str(hi),str(hi)]))
  slo=-1 if float(vlo.b)<0 else (1 if float(vlo.a)>0 else 0)
  shi=-1 if float(vhi.b)<0 else (1 if float(vhi.a)>0 else 0)
  if slo==0 or shi==0 or slo==shi: raise RuntimeError('root endpoint signs not certified opposite')
# Eigenvalue interval arrays, squared root intervals.
Llam=[mp.iv.mpf([str(lo),str(hi)])**2 for lo,hi in L]
Rlam=[mp.iv.mpf([str(lo),str(hi)])**2 for lo,hi in R]
ell1=Llam[0]
a=[Rlam[j]-ell1 for j in range(1,N)];b=[Llam[j]-ell1 for j in range(1,N)]
# Verify ordering intervals are separated.
for aa,bb in zip(a,b):
 if float(aa.b)>=float(bb.a):raise RuntimeError('spectral ordering interval overlap')
# tau2 interval
A=a[0];B=b[0];tau2=mp.iv.log(B/A)/(B-A)
t0=mp.iv.mpf(str(cfg['short_time_cutoff'])); t1=tau2
# Uniform interval proof on [t0,tau2] using midpoint and Lipschitz bound.
width=(t1-t0)/M
max_upper=-mp.inf;worst=None
for j in range(M):
 lo=t0+j*width;hi=lo+width;mid=(lo+hi)/2
 val=mp.iv.mpf(0);lip=mp.iv.mpf(0)
 for aa,bb in zip(a,b):
  val += bb*mp.iv.exp(-bb*mid)-aa*mp.iv.exp(-aa*mid)
  lip += aa*aa*mp.iv.exp(-aa*lo)+bb*bb*mp.iv.exp(-bb*lo)
 upper=val.b+lip.b*width.b/2
 upper_hi=float(upper.b)
 if upper_hi>max_upper:
  max_upper=upper_hi;worst=(j,float(lo.a),float(hi.b),float(val.a),float(val.b),float(lip.b))
out={'N':N,'M':M,'precision_digits':mp.mp.dps,'interval_precision_digits':mp.iv.dps,'tau2_interval':[float(tau2.a),float(tau2.b)],'t0':float(t0.a),'max_upper_bound':float(max_upper),'worst_interval':worst,'all_root_endpoint_signs_certified_opposite':True,'all_spectral_order_intervals_separated':True,'tau100':float((mp.iv.log(b[-1]/a[-1])/(b[-1]-a[-1])).b),'tau_strictly_decreasing_first100':all((mp.iv.log(b[j+1]/a[j+1])/(b[j+1]-a[j+1])).b < (mp.iv.log(b[j]/a[j])/(b[j]-a[j])).a for j in range(len(a)-1)),'input_sha256':hashlib.sha256((ROOT/'compact_kprime_input.json').read_bytes()).hexdigest(),'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'qualification':'Interval arithmetic encloses the finite N=100 sum conditional on the 100 mode-indexed root brackets. Root brackets are high-precision bisection brackets with interval-verified endpoint signs; a formal global Sturm count / phase-index certificate is still required to certify that these are exactly the first 100 roots.'}
(ROOT/'compact_kprime_results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))