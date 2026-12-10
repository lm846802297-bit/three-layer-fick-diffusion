import numpy as np, math
from scipy.optimize import brentq

def spectrum(params,N=120,dk=.12):
 D1,D2,D3,z,kL,kR=map(float,params); widths=np.array([z,.5-z,.5]); Ds=np.array([D1,D2,D3]); optical=float(np.sum(widths/np.sqrt(Ds)))
 def end(k,ret=False):
  y,p=1.,kL; source=None
  for i,(Di,wi) in enumerate(zip(Ds,widths)):
   q=k/math.sqrt(Di); x=q*wi; c=math.cos(x); s=math.sin(x)
   y,p=c*y+s*p/(Di*q),-Di*q*s*y+c*p
   if i==1: source=y
  val=p+kR*y
  return (val,source,y) if ret else val
 kmax=(N+8)*math.pi/optical; grid=np.arange(1e-7,kmax+dk,dk); vals=np.array([end(k) for k in grid]); idx=np.where(vals[:-1]*vals[1:]<0)[0]; roots=[]
 for i in idx:
  roots.append(brentq(end,grid[i],grid[i+1],xtol=2e-13,rtol=1e-14))
  if len(roots)>=N: break
 if len(roots)<N: raise RuntimeError(f'only {len(roots)} roots')
 lam=[]; aL=[]; aR=[]
 for k in roots:
  _,ys,y1=end(k,True); y,p=1.,kL; norm=0.
  for Di,wi in zip(Ds,widths):
   q=k/math.sqrt(Di); A=y; B=p/(Di*q)
   norm+=(A*A+B*B)*wi/2+(A*A-B*B)*math.sin(2*q*wi)/(4*q)+A*B*(math.sin(q*wi)**2)/q
   c=math.cos(q*wi); s=math.sin(q*wi); y,p=c*y+s*p/(Di*q),-Di*q*s*y+c*p
  l=k*k; lam.append(l); aL.append(kL*ys/(l*norm)); aR.append(kR*ys*y1/(l*norm))
 lam=np.array(lam); aL=np.array(aL); aR=np.array(aR)
 RL=1/kL+z/D1+(.5-z)/D2; RR=1/kR+.5/D3
 return lam,aL,aR,RR/(RL+RR),RL/(RL+RR)
def obs(spec,t):
 lam,aL,aR,ALinf,ARinf=spec; e=np.exp(-lam*t); AL=ALinf-np.dot(aL,e); AR=ARinf-np.dot(aR,e); C=AL+AR
 return dict(AL=float(AL),AR=float(AR),C=float(C),Phi=float(AL/C))
