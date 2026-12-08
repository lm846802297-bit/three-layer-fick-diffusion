#!/usr/bin/env python3
"""Mode-indexed interval Sturm-Pruefer certificate for 100 conditional roots."""
import json, hashlib, platform, sys, os
from pathlib import Path
import mpmath as mp
import numpy as np
from scipy.optimize import brentq

ROOT=Path(__file__).resolve().parent
cfg=json.loads((ROOT/'mode_input.json').read_text())
mp.mp.dps=int(cfg['mp_dps']);mp.iv.dps=int(cfg['interval_dps'])
N=int(cfg['mode_count']);lam_max=float(cfg['lambda_max'])
alpha=float(cfg['robin_left']);beta=float(cfg['robin_right'])
def as_float(x):
 return float(mp.mpf(x.split('/')[0])/mp.mpf(x.split('/')[1])) if '/' in x else float(x)
profile=[(as_float(z['left']),as_float(z['right']),as_float(z['m'])) for z in cfg['profile']]
left_segments=[(mp.mpf(z['m'].split('/')[0])/mp.mpf(z['m'].split('/')[1]) if '/' in z['m'] else mp.mpf(z['m']),
                mp.mpf(z['length'].split('/')[0])/mp.mpf(z['length'].split('/')[1]) if '/' in z['length'] else mp.mpf(z['length'])) for z in cfg['left_segments']]
right_seg=cfg['right_reversed_segment']
right_m=mp.mpf(right_seg['m']);right_h=mp.mpf(right_seg['length'].split('/')[0])/mp.mpf(right_seg['length'].split('/')[1]) if '/' in right_seg['length'] else mp.mpf(right_seg['length'])

def propagate_float(L,x0,x1,state):
 u=np.full_like(L,float(state[0]),dtype=float);v=np.full_like(L,float(state[1]),dtype=float)
 for lo0,hi0,m in profile:
  lo=max(lo0,x0);hi=min(hi0,x1)
  if hi>lo+1e-14:
   k=np.sqrt(L*m);z=k*(hi-lo);c=np.cos(z);s=np.sin(z)
   u,v=c*u+s/k*v,-k*s*u+c*v
 return u,v

def char_left_float(L): return propagate_float(L,0.0,0.5,(1.0,alpha))[0]
def char_right_float(L):
 u,v=propagate_float(L,0.5,1.0,(0.0,1.0));return v+beta*u

grid=np.linspace(1e-8,lam_max,int(cfg['root_scan_points']))
def candidate_roots(fun):
 vals=fun(grid);idx=np.flatnonzero(vals[:-1]*vals[1:]<0)
 if len(idx)<N:raise RuntimeError(f'only {len(idx)} candidates')
 out=[]
 for j in idx[:N]:out.append(brentq(lambda z:float(fun(np.array([z]))[0]),grid[j],grid[j+1],xtol=1e-12,rtol=1e-13))
 return out
ell_approx=candidate_roots(char_left_float);r_approx=candidate_roots(char_right_float)

def char_left_k(k):
 m1,h1=left_segments[0];m2,h2=left_segments[1]
 q1=k*mp.sqrt(m1);z1=q1*h1
 u1=mp.cos(z1)+alpha*mp.sin(z1)/q1
 v1=-q1*mp.sin(z1)+alpha*mp.cos(z1)
 q2=k*mp.sqrt(m2);z2=q2*h2
 return mp.cos(z2)*u1+mp.sin(z2)/q2*v1

def char_right_k(k):
 q=k*mp.sqrt(right_m);z=q*right_h
 return mp.cos(z)+beta*mp.sin(z)/q

def bisect_k(fun,k0):
 half=mp.mpf(cfg['root_bracket_halfwidth_k']);lo=mp.sqrt(mp.mpf(str(k0)))-half;hi=mp.sqrt(mp.mpf(str(k0)))+half
 flo=fun(lo);fhi=fun(hi)
 if flo*fhi>0:raise RuntimeError('candidate bracket does not straddle')
 for _ in range(int(cfg['root_bisections'])):
  mid=(lo+hi)/2;fm=fun(mid)
  if flo*fm<=0:hi=mid;fhi=fm
  else:lo=mid;flo=fm
 return lo,hi
bl=[bisect_k(char_left_k,z) for z in ell_approx];br=[bisect_k(char_right_k,z) for z in r_approx]

def ivbounds(x):return mp.mpf(x._mpi_[0]),mp.mpf(x._mpi_[1])
def ivsign(x):
 lo,hi=ivbounds(x)
 if lo>0:return 1
 if hi<0:return -1
 return 0

def iv_char_left(k):
 u=mp.iv.mpf([1,1]);v=mp.iv.mpf([alpha,alpha])
 for m,h in left_segments:
  q=mp.iv.sqrt(k*k*m);z=q*h;c=mp.iv.cos(z);s=mp.iv.sin(z)
  u,v=c*u+s/q*v,-q*s*u+c*v
 return u

def iv_char_right(k):
 q=mp.iv.sqrt(k*k*right_m);z=q*right_h
 return mp.iv.cos(z)+beta*mp.iv.sin(z)/q

def phase_count(u,v,k,h):
 phi=mp.iv.atan2(u,v/k);lo,hi=ivbounds(phi)
 if hi<0:phi=phi+mp.iv.pi
 elif lo<0<hi:raise RuntimeError('Pruefer phase branch ambiguous')
 total=phi+k*h;tlo,thi=ivbounds(total);pilo,pihi=ivbounds(mp.iv.pi)
 nlo=int(mp.floor(tlo/pihi));nhi=int(mp.floor(thi/pilo))
 if nlo!=nhi:raise RuntimeError('Pruefer zero count ambiguous')
 return nlo

def count_left(kpoint):
 L=mp.iv.mpf([str(kpoint),str(kpoint)])**2;u=mp.iv.mpf([1,1]);v=mp.iv.mpf([alpha,alpha]);total=0
 for m,h in left_segments:
  q=mp.iv.sqrt(L*m);total+=phase_count(u,v,q,h);z=q*h;c=mp.iv.cos(z);s=mp.iv.sin(z)
  u,v=c*u+s/q*v,-q*s*u+c*v
  lo,hi=ivbounds(u)
  if lo<=0<=hi:raise RuntimeError('interface value interval contains zero')
 return total

def count_right(kpoint):
 L=mp.iv.mpf([str(kpoint),str(kpoint)])**2;q=mp.iv.sqrt(L*right_m);u=mp.iv.mpf([1,1]);v=mp.iv.mpf([beta,beta])
 return phase_count(u,v,q,right_h)

rows=[]
for n,(left,right) in enumerate(zip(bl,br),1):
 sl=[ivsign(iv_char_left(mp.iv.mpf([str(z),str(z)]))) for z in left]
 sr=[ivsign(iv_char_right(mp.iv.mpf([str(z),str(z)]))) for z in right]
 lc=[count_left(z) for z in left];rc=[count_right(z) for z in right]
 if 0 in sl+sr or sl[0]==sl[1] or sr[0]==sr[1] or lc != [n-1,n] or rc != [n-1,n]:
  raise RuntimeError((n,sl,sr,lc,rc))
 llo,lhi=left[0]**2,left[1]**2;rlo,rhi=right[0]**2,right[1]**2
 rows.append({'n':n,'ell_lambda':[mp.nstr(llo,75),mp.nstr(lhi,75)],'r_lambda':[mp.nstr(rlo,75),mp.nstr(rhi,75)],'ell_k':[mp.nstr(left[0],75),mp.nstr(left[1],75)],'r_k':[mp.nstr(right[0],75),mp.nstr(right[1],75)],'ell_signs':sl,'r_signs':sr,'ell_sturm_counts':lc,'r_sturm_counts':rc})

for row in rows:
 ell_iv=mp.iv.mpf(row['ell_lambda']);r_iv=mp.iv.mpf(row['r_lambda'])
 elo,ehi=ivbounds(ell_iv);rlo,rhi=ivbounds(r_iv)
 if row['n']==1 and not ehi<rlo:raise RuntimeError('ell_1 < r_1 not certified')
 if row['n']>=2 and not rhi<elo:raise RuntimeError(f'r_n < ell_n not certified at n={row["n"]}')

input_sha=hashlib.sha256((ROOT/'mode_input.json').read_bytes()).hexdigest()
source_sha=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
out={'status':'100 conditional roots isolated with interval characteristic endpoint signs and interval Prüfer zero counts',
 'environment':{'python':sys.version,'platform':platform.platform(),'processor':next((z.split(':',1)[1].strip() for z in Path('/proc/cpuinfo').read_text().splitlines() if z.startswith('model name')),platform.processor()),'logical_cpu_count':os.cpu_count(),'numpy':np.__version__,'scipy':__import__('scipy').__version__,'mpmath':mp.__version__,'mp_dps':mp.mp.dps,'interval_dps':mp.iv.dps},
 'input_sha256':input_sha,'source_sha256':source_sha,'mode_count':N,'lambda_max':lam_max,'root_scan_points':int(cfg['root_scan_points']),
 'all_100_left_modes_indexed':True,'all_100_right_modes_indexed':True,'all_characteristic_endpoint_signs_certified':True,
 'ell1_less_r1_certified':True,'r_n_less_ell_n_n2_to100_certified':True,'rows':rows}
(ROOT/'mode_intervals_100.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'rows':len(rows),'input_sha256':input_sha,'source_sha256':source_sha,'first':rows[:2],'last':rows[-1]},indent=2))
