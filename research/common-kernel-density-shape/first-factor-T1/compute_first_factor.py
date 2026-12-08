import json, hashlib, platform, sys, os, time
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.signal import lfilter
from scipy.integrate import simpson, quad

ROOT=Path(__file__).resolve().parent
cfg=json.loads((ROOT/'input.json').read_text())
profile=[(float(z['left']),float(z['right']),float(z['m'])) for z in cfg['speed_density']]
y_source=float(cfg['source']); alpha=float(cfg['robin_left']); beta=float(cfg['robin_right'])
lambda1=float(cfg['lambda1_full_robin_robin'])

def propagate(lam,x0,x1,state):
    u=np.full_like(lam,float(state[0]),dtype=float); q=np.full_like(lam,float(state[1]),dtype=float)
    for left,right,m in profile:
        lo,hi=max(left,x0),min(right,x1)
        if hi<=lo+1e-14: continue
        k=np.sqrt(lam*m); h=hi-lo; c=np.cos(k*h); s=np.sin(k*h)
        u,q=c*u+(s/k)*q,-k*s*u+c*q
    return u,q

def characteristic(kind,lam):
    if kind=='left':
        u,_=propagate(lam,0.0,y_source,(1.0,alpha)); return u
    u,q=propagate(lam,y_source,profile[-1][1],(0.0,1.0)); return q+beta*u

def eigenvalues(kind,count,lam_max,qstep):
    qmax=np.sqrt(lam_max)
    qgrid=np.arange(1e-5,qmax,qstep)
    vals=characteristic(kind,qgrid*qgrid)
    idx=np.flatnonzero(vals[:-1]*vals[1:]<0)
    if len(idx)<count: raise RuntimeError((kind,len(idx),count,lam_max))
    roots=[]
    for j in idx[:count]:
        qroot=brentq(lambda z:float(characteristic(kind,np.array([z*z]))[0]),qgrid[j],qgrid[j+1],xtol=1e-13,rtol=1e-13)
        roots.append(qroot*qroot)
    return np.asarray(roots)

def residual_distribution(ell,r,dt,tmax):
    M=int(round(tmax/dt)); p=np.zeros(M); p[0]=1.0
    for rate,other in zip(r[1:],ell[1:]):
        q=rate/other; w=1-q; z=np.exp(-rate*dt)
        frac=(1.0/rate-dt/np.expm1(rate*dt))/dt
        frac=min(1.0,max(0.0,float(frac)))
        c=lfilter([1.0],[1.0,-z],p)
        shifted=np.empty_like(c); shifted[0]=0.0; shifted[1:]=c[:-1]
        p=q*p+w*(1-z)*((1-frac)*c+frac*shifted)
    cdf=np.cumsum(p)
    t=np.arange(M)*dt
    qL=ell[0]/r[0]; wL=1-qL
    FL=1-wL*np.exp(-ell[0]*t)
    G=FL-cdf
    Gp=np.gradient(G,dt,edge_order=2)
    fR=p/dt
    fL=wL*ell[0]*np.exp(-ell[0]*t)
    Gp_density=fL-fR
    zlam=np.exp(-lambda1*dt); A=1-zlam; B=1-A/(lambda1*dt)
    yy=np.zeros(M)
    for j in range(M-1):
        yy[j+1]=zlam*yy[j]+(A-B)*G[j]+B*G[j+1]
    a=lambda1/ell[0]
    f1=a*G+(1-a)*yy
    return t,G,Gp,Gp_density,f1,yy,p

N=int(cfg['spectral_mode_count']); dt=float(cfg['time_step']); tmax=float(cfg['time_max'])
qstep=float(cfg['spectral_scan_step_sqrt_lambda'])
Lopt=0.3181818181818182
ell_est=(np.pi*N/Lopt)**2*1.02+1000
r_est=(np.pi*(N+0.2)/0.5)**2*1.02+1000
lammax=max(ell_est,r_est)*1.01
start=time.time(); ell=eigenvalues('left',N,lammax,qstep); r=eigenvalues('right',N,lammax,qstep); spec_seconds=time.time()-start
start=time.time(); t,G,Gp,Gpd,f1,yy,p=residual_distribution(ell,r,dt,tmax); dist_seconds=time.time()-start
ix=np.flatnonzero(f1[:-1]*f1[1:]<0)
roots=[]
for j in ix:
    tr=t[j]+dt*(-f1[j])/(f1[j+1]-f1[j]); frac=(tr-t[j])/dt
    gv=G[j]+frac*(G[j+1]-G[j]); gpv=Gp[j]+frac*(Gp[j+1]-Gp[j]); gpd=Gpd[j]+frac*(Gpd[j+1]-Gpd[j])
    roots.append({'t':float(tr),'bracket':[float(t[j]),float(t[j+1])],'G':float(gv),'Gprime_fd':float(gpv),'Gprime_density':float(gpd),'r_u_fd':float(-gpv/gv),'r_u_density':float(-gpd/gv),'mu1_minus_ru_fd':float(ell[0]+gpv/gv),'mu1_minus_ru_density':float(ell[0]+gpd/gv),'T1G_slope':float((f1[j+1]-f1[j])/dt)})
ixG=np.flatnonzero(G[:-1]*G[1:]<0)
gcross=[float(t[j]+dt*(-G[j])/(G[j+1]-G[j])) for j in ixG]
cval=gcross[0]
FR=np.cumsum(p); survival=np.maximum(1-FR,1e-300); hazard=(p/dt)/survival
mask=t>=cval; hidx=np.where(mask)[0][np.argmin(hazard[mask])]
tstar=roots[0]['t']; jstar=int(tstar/dt)
s=t[:jstar+1]; gs=G[:jstar+1]
if s[-1]<tstar:
    s=np.append(s,tstar); gs=np.append(gs,G[jstar]+(tstar-t[jstar])*(G[jstar+1]-G[jstar])/dt)
integ=lambda x: lambda1*np.exp(-lambda1*(tstar-x))*np.interp(x,t,G)
y_quad=quad(integ,0,tstar,epsabs=1e-11,epsrel=1e-11,limit=1000)[0]
y_simpson=simpson(lambda1*np.exp(-lambda1*(tstar-s))*gs,x=s)
y_ode=float(np.interp(tstar,t,yy))
Gstar=float(np.interp(tstar,t,G)); Gpstar=float(np.interp(tstar,t,Gp))
a1=lambda1/ell[0]; q_quad=a1*Gstar+(1-a1)*y_quad; q_simpson=a1*Gstar+(1-a1)*y_simpson
qprime=lambda1*Gstar+a1*Gpstar
samples=[]
for tt in [0.012,0.013,0.0135,0.014,0.015,0.02,0.03,0.04,0.06,0.079]:
    j=min(int(round(tt/dt)),len(t)-1)
    samples.append({'t':float(t[j]),'G':float(G[j]),'Gprime':float(Gp[j]),'T1G':float(f1[j]),'y':float(yy[j]),'hazard_HR':float(hazard[j])})
result={
 'status':'finite-mode, mean-preserving discrete-convolution calculation; numerical verification, not yet an interval-arithmetic proof',
 'environment':{'python':sys.version,'platform':platform.platform(),'processor':next((line.split(':',1)[1].strip() for line in Path('/proc/cpuinfo').read_text().splitlines() if line.startswith('model name')),platform.processor()),'cpu_count':os.cpu_count(),'numpy':np.__version__,'scipy':__import__('scipy').__version__},
 'input_sha256':hashlib.sha256((ROOT/'input.json').read_bytes()).hexdigest(),
 'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'N':N,'dt':dt,'tmax':tmax,'spectral_scan_q_step':qstep,'spectral_max_lambda':lammax,
 'spectrum':{'ell1':float(ell[0]),'r1':float(r[0]),'r2':float(r[1]),'ell2':float(ell[1]),'ellN':float(ell[-1]),'rN':float(r[-1]),'lambda1_full':lambda1,'mu1':float(ell[0]),'a1':float(lambda1/ell[0]),'qL_atom':float(ell[0]/r[0]),'right_residual_finite_N_atom':float(np.prod(r[1:]/ell[1:]))},
 'runtime_seconds':{'spectrum':spec_seconds,'distribution_and_T1':dist_seconds},
 'G_crossings':gcross,'T1G_roots':roots,
 'independent_quadrature':{'y_ode':y_ode,'y_simpson':float(y_simpson),'y_quad':float(y_quad),'q_at_ode_root_using_quad':float(q_quad),'q_at_ode_root_using_simpson':float(q_simpson),'qprime_at_root':float(qprime)},
 'hazard_after_G_crossing':{'minimum_on_grid_to_tmax':float(hazard[hidx]),'minimum_time':float(t[hidx]),'at_G_crossing':float(np.interp(cval,t,hazard)),'at_tmax':float(hazard[-1]),'ell1_threshold':float(ell[0])},
 'endpoint_check':{'G_at_tmax':float(G[-1]),'y_at_tmax':float(yy[-1]),'T1G_at_tmax':float(f1[-1]),'residual_probability_beyond_tmax':float(1-FR[-1])},
 'samples':samples,
 'spectral_first10':{'ell':ell[:10].tolist(),'r':r[:10].tolist()}
}
(ROOT/'results_final.json').write_text(json.dumps(result,indent=2)+'\n')
np.savez_compressed(ROOT/'arrays_final.npz',t=t,G=G,Gp=Gp,Gpd=Gpd,f1=f1,y=yy,p=p,ell=ell,r=r)
print(json.dumps(result,indent=2))
