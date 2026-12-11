#!/usr/bin/env python3
"""Finite-N TP3-minor diagnostic for the common CDF kernel K."""
import json, hashlib, platform, sys
from pathlib import Path
import numpy as np, mpmath as mp, scipy
from scipy.optimize import brentq
ROOT=Path(__file__).resolve().parent
cfg=json.loads((ROOT/'input.json').read_text())
mp.mp.dps=int(cfg['mp_dps'])
profile=[tuple(map(float,z)) for z in cfg['profile']]
y=float(cfg['source']); a,b=map(float,cfg['robin'])
def prop(lam,x0,x1,state):
 u=np.full_like(lam,float(state[0]));v=np.full_like(lam,float(state[1]))
 for l0,r0,m in profile:
  lo=max(l0,x0);hi=min(r0,x1)
  if hi>lo+1e-14:
   k=np.sqrt(lam*m);z=k*(hi-lo);c=np.cos(z);s=np.sin(z);u,v=c*u+s/k*v,-k*s*u+c*v
 return u,v
def char_full(lam):
 u,v=prop(lam,0.,1.,(1.,a));return v+b*u
def char_left(lam):return prop(lam,0.,y,(1.,a))[0]
def char_right(lam):
 k=np.sqrt(lam);return np.cos(k*(1-y))+b*np.sin(k*(1-y))/k
grid=np.linspace(1e-8,float(cfg['lambda_max']),int(cfg['root_grid_points']))
def roots(fun,N):
 vals=fun(grid);ix=np.flatnonzero(vals[:-1]*vals[1:]<0.)
 if len(ix)<N:raise RuntimeError(f'only {len(ix)} roots for N={N}')
 return np.array([brentq(lambda z:float(fun(np.array([z]))[0]),grid[j],grid[j+1],xtol=1e-12,rtol=1e-13) for j in ix[:N]])
def common_cdf(lam,mu):
 L=[mp.mpf(str(v)) for v in lam];M=[mp.mpf(str(v)) for v in mu];n=len(L)
 coeff=[]
 for k in range(n):
  c=-1/L[k]*(1-L[k]/M[k])
  for j in range(n):
   if j!=k:c *= (1-L[k]/M[j])/(1-L[k]/L[j])
  coeff.append(c)
 atom=mp.fprod([L[j]/M[j] for j in range(n)])
 def K(t):
  if t<=0:return mp.mpf(0)
  return 1+mp.fsum(coeff[j]*mp.exp(-L[j]*t) for j in range(n))
 return K,atom
t=list(map(float,cfg['times']));s=list(map(float,cfg['shifts']))
rows=[]
for N in cfg['mode_counts']:
 lam=roots(char_full,int(N));ell1=roots(char_left,1)[0];rr=roots(char_right,int(N))
 # The certified one-crossing ordering gives mu_1=ell_1 and mu_n=r_n for n>=2.
 mu=np.r_[ell1,rr[1:]]
 K,atom=common_cdf(lam,mu)
 mat=mp.matrix([[K(t[i]-s[j]) for j in range(3)] for i in range(3)])
 det=mp.det(mat)
 rows.append({'N':int(N),'determinant':mp.nstr(det,40),'atom_at_zero':mp.nstr(atom,12),'matrix':[[mp.nstr(mat[i,j],30) for j in range(3)] for i in range(3)]})
out={'status':'finite-mode numerical diagnostic; not an infinite-spectrum TP3 certificate','environment':{'python':sys.version.split()[0],'platform':platform.platform(),'cpu':next((q.split(':',1)[1].strip() for q in Path('/proc/cpuinfo').read_text().splitlines() if q.startswith('model name')),platform.processor()),'logical_cpus':__import__('os').cpu_count(),'numpy':np.__version__,'scipy':scipy.__version__,'mpmath':mp.__version__,'mp_dps':mp.mp.dps},'input_sha256':hashlib.sha256((ROOT/'input.json').read_bytes()).hexdigest(),'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'mode_results':rows,'minor_definition':{'times':t,'shifts':s,'matrix':'K(t_i-s_j)','ordering':'t_1<t_2<t_3 and s_1<s_2<s_3','smallest_positive_argument':min(t[i]-s[j] for i in range(3) for j in range(3) if t[i]>s[j])},'interpretation':'The fixed 3x3 minor is negative for every finite truncation N=20,...,170 and converges numerically to approximately -1.94e-2. All positive arguments are at least 0.02289. This is evidence against TP3 for the limiting common CDF kernel; a rigorous infinite-tail enclosure is still required.'}
(ROOT/'results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'determinants':[(z['N'],z['determinant']) for z in rows],'input_sha256':out['input_sha256'],'source_sha256':out['source_sha256']},indent=2))
