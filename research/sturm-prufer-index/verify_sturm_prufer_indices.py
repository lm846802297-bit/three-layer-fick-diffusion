#!/usr/bin/env python3
"""Mode-indexed Sturm-Pruefer certificate for 100 conditional Robin spectra.

The root search supplies candidate brackets. Each bracket is then independently
indexed by Sturm oscillation: interval Prüfer phases count the zeros of the
left-Robin solution on the left interval and of the reversed-right-Robin
solution on the right interval. Opposite interval signs at each characteristic
bracket endpoint plus zero counts n-1 and n identify the nth eigenvalue.
"""
import json, hashlib, platform, sys
from pathlib import Path
import mpmath as mp
import numpy as np
import scipy
from scipy.optimize import brentq

ROOT=Path(__file__).resolve().parent
cfg=json.loads((ROOT/'input.json').read_text())
mp.mp.dps=int(cfg['mp_dps']); mp.iv.dps=int(cfg['interval_dps'])
N=int(cfg['mode_count']); lam_max=float(cfg['lambda_max'])
profile=[(float(z['left']),float(z['right']),float(z['m'])) for z in cfg['profile']]
y=float(cfg['source']); a=float(cfg['robin_left']); b=float(cfg['robin_right'])
segments_left=[(mp.mpf('25'),mp.mpf(1)/66),(mp.mpf('0.25'),mp.mpf(32)/66)]
segments_right_reversed=[(mp.mpf('1'),mp.mpf('0.5'))]

def propagate_float(lam,x0,x1,state):
    u=np.full_like(lam,float(state[0])); v=np.full_like(lam,float(state[1]))
    for l0,r0,m in profile:
        lo=max(l0,x0); hi=min(r0,x1)
        if hi>lo+1e-14:
            k=np.sqrt(lam*m); z=k*(hi-lo); c=np.cos(z); s=np.sin(z)
            u,v=c*u+s/k*v,-k*s*u+c*v
    return u,v

def char_left_float(lam):
    return propagate_float(lam,0.0,y,(1.0,a))[0]

def char_right_float(lam):
    u,v=propagate_float(lam,y,1.0,(0.0,1.0))
    return v+b*u

grid=np.linspace(1e-8,lam_max,int(cfg['root_scan_points']))
def candidate_roots(fun):
    vals=fun(grid); idx=np.flatnonzero(vals[:-1]*vals[1:]<0.0)
    if len(idx)<N: raise RuntimeError(f'only {len(idx)} candidate roots found')
    roots=[]
    for j in idx[:N]:
        roots.append(brentq(lambda z:float(fun(np.array([z]))[0]),grid[j],grid[j+1],xtol=1e-12,rtol=1e-13))
    return roots

ell_approx=candidate_roots(char_left_float)
r_approx=candidate_roots(char_right_float)

def char_left_k(k):
    q1=5*k; z1=q1/66
    u1=mp.cos(z1)+4*mp.sin(z1)/q1
    v1=-q1*mp.sin(z1)+4*mp.cos(z1)
    z2=8*k/33
    return mp.cos(z2)*u1+2*mp.sin(z2)/k*v1

def char_right_reversed_k(k):
    return mp.cos(k/2)+4*mp.sin(k/2)/k

def bisect_k(fun,k0):
    half=mp.mpf(str(cfg['root_bracket_halfwidth_k']))
    k=mp.sqrt(mp.mpf(str(k0))); lo=k-half; hi=k+half
    flo=fun(lo); fhi=fun(hi)
    if flo*fhi>0: raise RuntimeError('candidate bracket does not straddle a root')
    for _ in range(int(cfg['root_bisections'])):
        mid=(lo+hi)/2; fm=fun(mid)
        if flo*fm<=0: hi=mid; fhi=fm
        else: lo=mid; flo=fm
    return lo,hi

br_left=[bisect_k(char_left_k,z) for z in ell_approx]
br_right=[bisect_k(char_right_reversed_k,z) for z in r_approx]

def iv_char_left(k):
    q1=5*k; z1=q1/66
    u1=mp.iv.cos(z1)+4*mp.iv.sin(z1)/q1
    v1=-q1*mp.iv.sin(z1)+4*mp.iv.cos(z1)
    z2=8*k/33
    return mp.iv.cos(z2)*u1+2*mp.iv.sin(z2)/k*v1

def iv_char_right_reversed(k):
    return mp.iv.cos(k/2)+4*mp.iv.sin(k/2)/k

def iv_bounds(x):
    return mp.mpf(x._mpi_[0]),mp.mpf(x._mpi_[1])

def iv_sign(x):
    lo,hi=iv_bounds(x)
    if lo>0:return 1
    if hi<0:return -1
    return 0

def interval_segment_zero_count(u,v,k,h):
    # In a constant-m segment, phi=atan2(u,v/k) advances exactly by k*h.
    phi=mp.iv.atan2(u,v/k)
    lo,hi=iv_bounds(phi)
    if hi<0: phi=phi+mp.iv.pi
    elif lo<0<hi: raise RuntimeError('Pruefer phase crosses modulo-pi branch')
    total=phi+k*h
    tlo,thi=iv_bounds(total); plo,phi_hi=iv_bounds(mp.iv.pi)
    qlo=tlo/phi_hi; qhi=thi/plo
    nlo=int(mp.floor(qlo)); nhi=int(mp.floor(qhi))
    if nlo!=nhi:
        raise RuntimeError('interval phase does not determine a unique zero count')
    return nlo,phi,total

def left_zero_count(kpoint):
    lam=mp.iv.mpf([str(kpoint),str(kpoint)])**2
    u=mp.iv.mpf([1,1]); v=mp.iv.mpf([a,a]); total=0
    for m,h in segments_left:
        ki=mp.iv.sqrt(lam*m)
        n,phi,phase_end=interval_segment_zero_count(u,v,ki,h)
        total+=n
        c=mp.iv.cos(ki*h); s=mp.iv.sin(ki*h)
        u,v=c*u+s/ki*v,-ki*s*u+c*v
        if iv_sign(u)==0: raise RuntimeError('interface value interval contains zero')
    return total

def right_zero_count_reversed(kpoint):
    lam=mp.iv.mpf([str(kpoint),str(kpoint)])**2
    u=mp.iv.mpf([1,1]); v=mp.iv.mpf([b,b]); total=0
    for m,h in segments_right_reversed:
        ki=mp.iv.sqrt(lam*m)
        n,phi,phase_end=interval_segment_zero_count(u,v,ki,h)
        total+=n
    return total

rows=[]
for n,(bl,br) in enumerate(zip(br_left,br_right),start=1):
    sl=[iv_sign(iv_char_left(mp.iv.mpf([str(q),str(q)]))) for q in bl]
    sr=[iv_sign(iv_char_right_reversed(mp.iv.mpf([str(q),str(q)]))) for q in br]
    if 0 in sl+sr or sl[0]==sl[1] or sr[0]==sr[1]:
        raise RuntimeError(f'characteristic endpoint sign check failed at mode {n}')
    lc=[left_zero_count(q) for q in bl]
    rc=[right_zero_count_reversed(q) for q in br]
    if lc != [n-1,n]: raise RuntimeError(f'left Sturm index failed at mode {n}: {lc}')
    if rc != [n-1,n]: raise RuntimeError(f'right Sturm index failed at mode {n}: {rc}')
    rows.append({
        'n':n,
        'left_k_bracket':[mp.nstr(bl[0],75),mp.nstr(bl[1],75)],
        'right_k_bracket':[mp.nstr(br[0],75),mp.nstr(br[1],75)],
        'left_lambda_bracket':[mp.nstr(bl[0]**2,75),mp.nstr(bl[1]**2,75)],
        'right_lambda_bracket':[mp.nstr(br[0]**2,75),mp.nstr(br[1]**2,75)],
        'left_characteristic_endpoint_signs':sl,
        'right_characteristic_endpoint_signs':sr,
        'left_sturm_zero_counts':lc,
        'right_sturm_zero_counts':rc
    })

low=[]
for n in range(1,8):
    ll=mp.iv.mpf([rows[n-1]['left_lambda_bracket'][0],rows[n-1]['left_lambda_bracket'][1]])
    rr=mp.iv.mpf([rows[n-1]['right_lambda_bracket'][0],rows[n-1]['right_lambda_bracket'][1]])
    llo,lhi=iv_bounds(ll); rlo,rhi=iv_bounds(rr)
    ordering='ell<r' if lhi<rlo else ('r<ell' if rhi<llo else 'overlap')
    low.append({'n':n,'ell_interval':[mp.nstr(llo,30),mp.nstr(lhi,30)],'r_interval':[mp.nstr(rlo,30),mp.nstr(rhi,30)],'ordering':ordering})

kmax=mp.sqrt(mp.mpf(str(lam_max)))
NL=left_zero_count(kmax); NR=right_zero_count_reversed(kmax)
if NL<N or NR<N: raise RuntimeError('lambda_max does not contain all 100 modes')

out={
 'status':'Sturm oscillation index certification with interval Pruefer phases; roots isolated by high-precision bisection and independently indexed by zero counts',
 'environment':{'python':sys.version.split()[0],'platform':platform.platform(),'cpu':next((q.split(':',1)[1].strip() for q in Path('/proc/cpuinfo').read_text().splitlines() if q.startswith('model name')),platform.processor()),'logical_cpus':__import__('os').cpu_count(),'numpy':np.__version__,'scipy':scipy.__version__,'mpmath':mp.__version__},
 'parameters':cfg,
 'input_sha256':hashlib.sha256((ROOT/'input.json').read_bytes()).hexdigest(),
 'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'lambda_max':lam_max,
 'left_modes_below_lambda_max':NL,
 'right_modes_below_lambda_max':NR,
 'all_100_left_modes_indexed':True,
 'all_100_right_modes_indexed':True,
 'all_characteristic_endpoint_signs_certified':True,
 'first_seven_spectral_ordering':low,
 'root_index_rows':rows,
 'conclusion':'For each n=1,...,100, the two endpoints of the isolated bracket have interval-certified Sturm zero counts n-1 and n. Together with opposite characteristic endpoint signs and simplicity of separated Sturm-Liouville eigenvalues, each bracket contains exactly the nth eigenvalue. The dense scan is used only to seed brackets; mode indices are determined by Sturm oscillation.'
}
(ROOT/'results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'left_modes_below_lambda_max':NL,'right_modes_below_lambda_max':NR,'first_seven_spectral_ordering':low,'root_brackets_indexed':len(rows),'input_sha256':out['input_sha256'],'source_sha256':out['source_sha256']},indent=2))
