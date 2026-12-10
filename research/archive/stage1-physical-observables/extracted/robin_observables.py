import numpy as np, math, json, hashlib, platform, os, sys, time
from pathlib import Path
np.set_printoptions(precision=14, suppress=False)
from scipy.optimize import brentq
import scipy
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

CONFIGS = {
 'equal_resistance_one_crossing': {
  'D':[25.0,0.25,1.0], 'w':[25/66,4/33,0.5], 'kL':4.0,'kR':4.0,
  'd_inf':0.0, 'AL_inf':0.5,'AR_inf':0.5,
  'times':[0.01,0.03,0.064111054441555,0.1,0.25,0.5,1.0,2.0],
  'crossings':[0.064111054441555]
 },
 'finite_three_crossings': {
  'D':[625.0,100/121,1.0], 'w':[0.0868,0.4132,0.5], 'kL':6.5,'kR':6.5,
  'd_inf':-9009/106259009, 'AL_inf':(1-9009/106259009)/2,'AR_inf':(1+9009/106259009)/2,
  'times':[0.01,0.013569415,0.03,0.06,0.0837375085,0.15,0.3,0.5967649475,0.8,1.0,2.0],
  'crossings':[0.013569415,0.0837375085,0.5967649475]
 },
 'late_triple_critical': {
  'D':[4.0,0.65833350277626294,1.0], 'w':[0.20448868701146224,0.5-0.20448868701146224,0.5], 'kL':7.617134583501276,'kR':7.617134583501276,
  'd_inf':0.0, 'AL_inf':0.5,'AR_inf':0.5,
  'times':[0.01,0.03,0.1,0.3,0.5,1.0,2.0],
  'crossings':[], 'critical_cancel_first_two':True
 }
}

def charfun(k,D,w,kL,kR):
    y,p=1.0,kL
    for Di,wi in zip(D,w):
        q=k/math.sqrt(Di)
        c=math.cos(q*wi); s=math.sin(q*wi)
        y,p=c*y+s*p/(Di*q),-Di*q*s*y+c*p
    return p+kR*y

def y_at(k,x,D,w,kL):
    y,p=1.0,kL
    left=x
    for Di,wi in zip(D,w):
        dx=min(max(left,0.0),wi)
        q=k/math.sqrt(Di)
        c=math.cos(q*dx); s=math.sin(q*dx)
        y,p=c*y+s*p/(Di*q),-Di*q*s*y+c*p
        left-=dx
        if left<=1e-14: return y
    return y

def mode_data(cfg,N=500):
    D=cfg['D']; w=cfg['w']; kL=cfg['kL']; kR=cfg['kR']
    optical=sum(wi/math.sqrt(Di) for Di,wi in zip(D,w))
    kmax=(N+8)*math.pi/optical
    # phase step chosen to avoid skipping adjacent roots even for high contrast
    step=min(0.04, math.pi/(80*optical))
    grid=np.arange(1e-7,kmax+step,step)
    vals=[]; roots=[]
    kp=grid[0]; fp=charfun(kp,D,w,kL,kR)
    for k in grid[1:]:
        f=charfun(k,D,w,kL,kR)
        if f*fp<0:
            root=brentq(charfun,kp,k,args=(D,w,kL,kR),xtol=5e-14,rtol=1e-14,maxiter=200)
            if not roots or root-roots[-1]>1e-7: roots.append(root)
            if len(roots)>=N: break
        kp,fp=k,f
    if len(roots)<N: raise RuntimeError(f"only {len(roots)} roots for N={N}")
    lam=[]; a=[]; b=[]
    for k in roots:
        y,p=1.0,kL; norm=0.0
        for Di,wi in zip(D,w):
            q=k/math.sqrt(Di)
            A=y; B=p/(Di*q)
            norm += (A*A+B*B)*wi/2 + (A*A-B*B)*math.sin(2*q*wi)/(4*q) + A*B*(math.sin(q*wi)**2)/q
            c=math.cos(q*wi); s=math.sin(q*wi)
            y,p=c*y+s*p/(Di*q),-Di*q*s*y+c*p
        ys=y_at(k,0.5,D,w,kL)
        eig=k*k
        lam.append(eig)
        a.append(kL*ys/(eig*norm))
        b.append(kR*ys*y/(eig*norm))
    return np.array(lam),np.array(a),np.array(b),np.array(roots)

def observables(lam,a,b,cfg,t):
    t=np.asarray(t,dtype=float)
    ea=np.exp(-np.outer(t,lam))
    AL=cfg['AL_inf']-ea@a
    AR=cfg['AR_inf']-ea@b
    jL=ea@(a*lam)
    jR=ea@(b*lam)
    C=1.0-ea@(a+b)
    c=a-b
    if cfg.get('critical_cancel_first_two',False):
        c=c.copy(); c[:2]=0.0
    Delta=cfg['d_inf']-ea@c
    Phi=0.5+Delta/(2*C)
    return AL,AR,C,Phi,jL,jR,Delta

BASE_DIR=Path(__file__).resolve().parent
OUT_DIR=BASE_DIR/'generated'
OUT_DIR.mkdir(parents=True,exist_ok=True)
manifest={'python':sys.version,'platform':platform.platform(),'numpy':np.__version__,'scipy':scipy.__version__,'matplotlib':matplotlib.__version__,'mode_count':500, 'plot_time_min':0.01,'configs':{}}
all_data={}
for name,cfg in CONFIGS.items():
    lam,a,b,k=mode_data(cfg,500)
    if cfg.get('critical_cancel_first_two',False):
        a=a.copy(); b=b.copy()
        common=(a[0]+b[0])/2.0
        a[0]=common; b[0]=common
        a[1]=0.0; b[1]=0.0
    all_data[name]=(lam,a,b)
    # independent truncation convergence check at t >= 0.005 by compare first 400 vs 500 modes
    tcheck=np.array([0.01,0.02,0.05,0.1,0.5,1.0])
    obs500=observables(lam,a,b,cfg,tcheck)
    obs400=observables(lam[:400],a[:400],b[:400],cfg,tcheck)
    obs40=observables(lam[:40],a[:40],b[:40],cfg,tcheck)
    err=max(float(np.max(np.abs(x-y))) for x,y in zip(obs500,obs400))
    err40=max(float(np.max(np.abs(x-y))) for x,y in zip(obs500,obs40))
    tgrid=np.unique(np.r_[np.geomspace(0.01,2.0,1200),np.array(cfg['times']),np.array(cfg['crossings'])])
    obs=observables(lam,a,b,cfg,tgrid)
    out=np.column_stack([tgrid,*obs])
    cols='t,AL,AR,C,PhiL,jL,jR,Delta'
    np.savetxt(str(OUT_DIR/f'{name}.csv'),out,delimiter=',',header=cols,comments='',fmt='%.16e')
    # plots: four observables
    mask=tgrid>=0.01
    tp=tgrid[mask]
    op=[x[mask] for x in obs]
    fig,axs=plt.subplots(2,2,figsize=(12,8))
    axs[0,0].plot(tp,op[0],label='A_L');axs[0,0].plot(tp,op[1],label='A_R');axs[0,0].set_ylabel('cumulative capture');axs[0,0].legend();axs[0,0].grid(True,alpha=.25)
    axs[0,1].plot(tp,op[6]);axs[0,1].axhline(0,ls='--',lw=.8);axs[0,1].set_ylabel('Delta = A_L - A_R');axs[0,1].grid(True,alpha=.25)
    axs[1,0].plot(tp,op[2],label='C');axs[1,0].plot(tp,1-op[2],label='survival');axs[1,0].set_ylabel('total capture / survival');axs[1,0].legend();axs[1,0].grid(True,alpha=.25)
    axs[1,1].plot(tp,op[3]);axs[1,1].axhline(.5,ls='--',lw=.8);axs[1,1].set_ylabel('Phi_L');axs[1,1].set_xlabel('dimensionless time');axs[1,1].grid(True,alpha=.25)
    for ax in axs.flat: ax.set_xscale('log'); ax.set_xlabel('dimensionless time')
    fig.suptitle(name.replace('_',' ')+' (shown for t >= 0.01)')
    fig.tight_layout()
    fig.savefig(str(OUT_DIR/f'{name}.png'),dpi=180)
    fig.savefig(str(OUT_DIR/f'{name}.svg'))
    plt.close(fig)
    rows=[]
    for tt in cfg['times']:
        vals=observables(lam,a,b,cfg,np.array([tt]))
        rows.append({'t':tt,'AL':float(vals[0][0]),'AR':float(vals[1][0]),'C':float(vals[2][0]),'PhiL':float(vals[3][0]),'jL':float(vals[4][0]),'jR':float(vals[5][0]),'Delta':float(vals[6][0])})
    manifest['configs'][name]={'D':cfg['D'],'widths':cfg['w'],'kappa_L':cfg['kL'],'kappa_R':cfg['kR'],'lambda_first_5':lam[:5].tolist(),'alpha_left_first_5':a[:5].tolist(),'alpha_right_first_5':b[:5].tolist(),'d_inf':cfg['d_inf'],'static_AL':cfg['AL_inf'],'static_AR':cfg['AR_inf'],'truncation_difference_400_vs_500_max_abs_at_t_ge_0.005':err, 'truncation_difference_40_vs_500_max_abs_at_t_check':err40,'time_table':rows,'csv':f'{name}.csv','plot':f'{name}.png'}
    print('\n',name)
    print('lambda',lam[:5])
    print('alpha_L',a[:5])
    print('alpha_R',b[:5])
    print('dinf spec first 500',sum(a-b),'known',cfg['d_inf'])
    print('trunc err 400 vs 500',err)
    for row in rows: print(row)

with open(OUT_DIR/'manifest.json','w') as f: json.dump(manifest,f,indent=2)
