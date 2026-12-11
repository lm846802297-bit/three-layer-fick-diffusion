import math,json,time
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.signal import lfilter
ROOT=Path(__file__).resolve().parent
cfg=json.loads((ROOT/'input.json').read_text())
prof=[(z['left'],z['right'],z['m']) for z in cfg['speed_density']]
y0=cfg['source']; al=cfg['robin_left']; be=cfg['robin_right']; lam=float(cfg['lambda1_full_robin_robin'])
def prop(L,x0,x1,state):
 u=np.full_like(L,state[0],dtype=float); q=np.full_like(L,state[1],dtype=float)
 for left,right,m in prof:
  lo=max(left,x0); hi=min(right,x1)
  if hi<=lo+1e-14: continue
  k=np.sqrt(L*m); h=hi-lo; c=np.cos(k*h); s=np.sin(k*h)
  u,q=c*u+s/k*q,-k*s*u+c*q
 return u,q
def char(kind,L):
 if kind=='left': return prop(L,0,y0,(1.,al))[0]
 u,q=prop(L,y0,prof[-1][1],(0.,1.)); return q+be*u
def eig(kind,N,lmax):
 qg=np.arange(1e-5,math.sqrt(lmax),0.05); vals=char(kind,qg*qg); ix=np.flatnonzero(vals[:-1]*vals[1:]<0)
 if len(ix)<N: raise RuntimeError((kind,len(ix),N))
 out=[]
 for j in ix[:N]:
  qr=brentq(lambda q:float(char(kind,np.array([q*q]))[0]),qg[j],qg[j+1],xtol=1e-13,rtol=1e-13); out.append(qr*qr)
 return np.asarray(out)
def run(N,dt):
 tmax=float(cfg['time_max']); Lopt=7/22
 lm=max((math.pi*N/Lopt)**2,(2*math.pi*(N+.5))**2)*1.02+1000
 st=time.time(); ell=eig('left',N,lm); r=eig('right',N,lm); t_spec=time.time()-st
 M=int(round(tmax/dt)); p=np.zeros(M); p[0]=1
 for rate,other in zip(r[1:],ell[1:]):
  q=rate/other; w=1-q; z=np.exp(-rate*dt); fr=(1/rate-dt/np.expm1(rate*dt))/dt; fr=min(1,max(0,float(fr)))
  c=lfilter([1.],[1.,-z],p); sh=np.r_[0.,c[:-1]]; p=q*p+w*(1-z)*((1-fr)*c+fr*sh)
 t=np.arange(M)*dt; FR=np.cumsum(p); qL=ell[0]/r[0]; wL=1-qL; G=1-wL*np.exp(-ell[0]*t)-FR
 zlam=np.exp(-lam*dt); A=1-zlam; B=1-A/(lam*dt); y=np.zeros(M)
 for j in range(M-1): y[j+1]=zlam*y[j]+(A-B)*G[j]+B*G[j+1]
 a=lam/ell[0]; f=a*G+(1-a)*y; ix=np.flatnonzero(f[:-1]*f[1:]<0); roots=[]
 Gp=np.gradient(G,dt,edge_order=2)
 for j in ix:
  tr=t[j]+dt*(-f[j])/(f[j+1]-f[j]); frac=(tr-t[j])/dt; gv=G[j]+frac*(G[j+1]-G[j]); gp=Gp[j]+frac*(Gp[j+1]-Gp[j]); roots.append((tr,-gp/gv,ell[0]+gp/gv))
 gc=np.flatnonzero(G[:-1]*G[1:]<0); tc=t[gc[0]]+dt*(-G[gc[0]])/(G[gc[0]+1]-G[gc[0]])
 return {'N':N,'dt':dt,'ell1':ell[0],'r1':r[0],'G_cross':tc,'roots':roots,'T1G_at_0.08':f[-1],'y_at_0.08':y[-1],'runtime_spec':t_spec,'mass_tail':1-p.sum()}
rows=[]
for N,dt in [(100,2.5e-6),(200,2.5e-6),(400,2.5e-6),(400,1.25e-6),(800,1.25e-6),(800,6.25e-7)]:
 row=run(N,dt); rows.append(row); print(json.dumps(row))
(ROOT/'convergence_qgrid.json').write_text(json.dumps(rows,indent=2)+'\n')
