#!/usr/bin/env python3
"""Finite-spectrum plus leading-Weyl-tail diagnostic for the tilted residual Levy kernel."""
import json, hashlib, platform, sys
from pathlib import Path
import numpy as np
import scipy
from scipy.optimize import brentq
from scipy.integrate import quad

ROOT=Path(__file__).resolve().parent
cfg=json.loads((ROOT/'input.json').read_text())
profile=[tuple(map(float,z)) for z in cfg['profile']]
y=float(cfg['source']); a=float(cfg['robin'][0]); b=float(cfg['robin'][1])

def prop(lam,x0,x1,state):
    u=np.full_like(lam,float(state[0])); v=np.full_like(lam,float(state[1]))
    for l0,r0,m in profile:
        lo=max(l0,x0); hi=min(r0,x1)
        if hi>lo+1e-14:
            k=np.sqrt(lam*m); z=k*(hi-lo); c=np.cos(z); s=np.sin(z)
            u,v=c*u+s/k*v,-k*s*u+c*v
    return u,v

def char_left(lam): return prop(lam,0.0,y,(1.0,a))[0]
def char_right(lam):
    u,v=prop(lam,y,profile[-1][1],(0.0,1.0))
    return v+b*u

def roots(fun,n,upper,grid_n):
    grid=np.linspace(1e-8,upper,grid_n); vals=fun(grid)
    ix=np.flatnonzero(vals[:-1]*vals[1:]<0.0)
    if len(ix)<n: raise RuntimeError(f'Only {len(ix)} roots found; need {n}')
    return np.array([brentq(lambda z:float(fun(np.array([z]))[0]),grid[j],grid[j+1],xtol=1e-12,rtol=1e-13) for j in ix[:n]])

Nmax=max(cfg['mode_counts'])
ell=roots(char_left,Nmax,cfg['lambda_max'],cfg['grid_points'])
rr=roots(char_right,Nmax,cfg['lambda_max'],cfg['grid_points'])
ell1=float(ell[0])
Lleft=float(cfg['optical_lengths'][0]); Lright=float(cfg['optical_lengths'][1])
cL=(np.pi/Lleft)**2; cR=(np.pi/Lright)**2

def finite_k_and_derivative(N,t):
    aa=rr[1:N]-ell1; bb=ell[1:N]-ell1
    k=float(np.sum(np.exp(-aa*t)-np.exp(-bb*t)))
    kp=float(np.sum(-aa*np.exp(-aa*t)+bb*np.exp(-bb*t)))
    return k,kp

def weyl_tail(t,N):
    # Leading Weyl continuum approximation for n>N; not an interval bound.
    def fR(x):
        z=cR*x*x-ell1
        return np.exp(-z*t)
    def fL(x):
        z=cL*x*x-ell1
        return np.exp(-z*t)
    def dR(x):
        z=cR*x*x-ell1
        return -z*np.exp(-z*t)
    def dL(x):
        z=cL*x*x-ell1
        return z*np.exp(-z*t)
    k=quad(lambda x:fR(x)-fL(x),N,np.inf,epsabs=1e-10,epsrel=1e-9,limit=300)[0]
    kp=quad(lambda x:dR(x)+dL(x),N,np.inf,epsabs=1e-8,epsrel=1e-9,limit=300)[0]
    return k,kp

rows=[]
for N in cfg['mode_counts']:
    for t in cfg['times']:
        kf,kpf=finite_k_and_derivative(N,float(t))
        kt,kpt=weyl_tail(float(t),N)
        rows.append({'N':int(N),'t':float(t),'k_finite':kf,'kprime_finite':kpf,
                     'k_tail_weyl':kt,'kprime_tail_weyl':kpt,
                     'kprime_combined_diagnostic':kpf+kpt})

finite_checks=[]
for N in cfg['mode_counts']:
    vals=[finite_k_and_derivative(int(N),float(t))[1] for t in cfg['finite_check_times']]
    finite_checks.append({'N':int(N),'kprime_values':vals,'all_negative':bool(max(vals)<0)})

finite_summary=[]
for row in finite_checks:
    finite_summary.append({'N':row['N'],'all_negative':row['all_negative'],
                           'first_values':row['kprime_values'][:4]})
max_rows=[z for z in rows if z['N']==Nmax]
selected_times=[1e-8,1e-7,1e-6,1e-5,1e-4,0.001,0.01,0.1,0.2]
selected=[min(max_rows,key=lambda z:abs(z['t']-tt)) for tt in selected_times]
combined=[z['kprime_combined_diagnostic'] for z in rows]
out={
 'status':'exploratory finite-spectrum plus leading-Weyl-tail diagnostic; not a rigorous all-time proof',
 'environment':{'python':sys.version.split()[0],'platform':platform.platform(),
   'cpu':next((q.split(':',1)[1].strip() for q in Path('/proc/cpuinfo').read_text().splitlines() if q.startswith('model name')),platform.processor()),
   'logical_cpus':__import__('os').cpu_count(),'numpy':np.__version__,'scipy':scipy.__version__},
 'input_sha256':hashlib.sha256((ROOT/'input.json').read_bytes()).hexdigest(),
 'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'ell1':ell1,
 'spectral_order_checks':{'ell1_lt_r1':bool(ell[0]<rr[0]),'r_n_lt_ell_n_first_N':bool(np.all(rr[1:Nmax]<ell[1:Nmax])),'r2_gt_ell1':bool(rr[1]>ell1)},
 'weyl_coefficients':{'cR':cR,'cL':cL,'optical_lengths':[Lleft,Lright]},
 'finite_truncation_checks':finite_summary,
 'weyl_completed_N100':{'t':[z['t'] for z in selected],
   'kprime':[z['kprime_combined_diagnostic'] for z in selected],
   'minimum_sampled_kprime':min(combined),'maximum_sampled_kprime':max(combined)},
 'qualification':'The leading Weyl continuum tail is asymptotic, not an interval remainder enclosure. The sampled negativity of kprime is exploratory evidence, not a proof of kprime(t)<=0 for all t.'
}
(ROOT/'results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'spectral_order_checks':out['spectral_order_checks'],'finite_checks':finite_checks,
 'combined_min_kprime':min(combined),
 'combined_max_kprime':max(combined),
 'source_sha256':out['source_sha256'],'input_sha256':out['input_sha256']},indent=2))
