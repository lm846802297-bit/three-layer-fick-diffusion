#!/usr/bin/env python3
"""Interval/Sturm certificate for the first 3200 conditional Robin eigenvalues.

The dense k-grid only locates candidate roots. Every final bracket is refined
with 80-digit bisection, then independently checked by interval characteristic
endpoint signs and interval Prüfer/Sturm zero counts n-1 and n.
"""
import csv, gzip, hashlib, json, math, os, platform, sys, time
from pathlib import Path
import mpmath as mp
import numpy as np
import scipy
from scipy.optimize import brentq

ROOT=Path(__file__).resolve().parent
N=3200
MP_DPS=80
IV_DPS=60
mp.mp.dps=MP_DPS
mp.iv.dps=IV_DPS
HALF_WIDTH=mp.mpf('0.2')
BISECTIONS=45
K_STEP=0.05

def char_left_float(k):
    q1=5.0*k
    z1=q1/66.0
    u1=np.cos(z1)+4.0*np.sin(z1)/q1
    v1=-q1*np.sin(z1)+4.0*np.cos(z1)
    z2=8.0*k/33.0
    return np.cos(z2)*u1+2.0*np.sin(z2)/k*v1

def char_right_float(k):
    return np.cos(k/2.0)+4.0*np.sin(k/2.0)/k

def char_left_mp(k):
    q1=5*k; z1=q1/66
    u1=mp.cos(z1)+4*mp.sin(z1)/q1
    v1=-q1*mp.sin(z1)+4*mp.cos(z1)
    z2=8*k/33
    return mp.cos(z2)*u1+2*mp.sin(z2)/k*v1

def char_right_mp(k):
    return mp.cos(k/2)+4*mp.sin(k/2)/k

def char_left_iv(k):
    q1=5*k; z1=q1/66
    u1=mp.iv.cos(z1)+4*mp.iv.sin(z1)/q1
    v1=-q1*mp.iv.sin(z1)+4*mp.iv.cos(z1)
    z2=8*k/33
    return mp.iv.cos(z2)*u1+2*mp.iv.sin(z2)/k*v1

def char_right_iv(k):
    return mp.iv.cos(k/2)+4*mp.iv.sin(k/2)/k

def iv_bounds(x):
    return mp.mpf(x._mpi_[0]),mp.mpf(x._mpi_[1])

def iv_sign(x):
    lo,hi=iv_bounds(x)
    if lo>0: return 1
    if hi<0: return -1
    return 0

def segment_zero_count(u,v,k,h):
    phi=mp.iv.atan2(u,v/k)
    lo,hi=iv_bounds(phi)
    if hi<0:
        phi=phi+mp.iv.pi
    elif lo<0<hi:
        raise RuntimeError('Pruefer phase interval crosses modulo-pi branch')
    total=phi+k*h
    tlo,thi=iv_bounds(total)
    plo,phi_hi=iv_bounds(mp.iv.pi)
    nlo=int(mp.floor(tlo/phi_hi)); nhi=int(mp.floor(thi/plo))
    if nlo!=nhi:
        raise RuntimeError('interval phase does not determine a unique zero count')
    return nlo

def left_zero_count(kpoint):
    k=mp.iv.mpf([mp.nstr(kpoint,75),mp.nstr(kpoint,75)])
    u=mp.iv.mpf([1,1]);v=mp.iv.mpf([4,4]);total=0
    for m,h in ((mp.iv.mpf([25,25]),mp.iv.mpf(1)/66),
                (mp.iv.mpf([0.25,0.25]),mp.iv.mpf(32)/66)):
        ki=k*mp.iv.sqrt(m)
        total+=segment_zero_count(u,v,ki,h)
        c=mp.iv.cos(ki*h);s=mp.iv.sin(ki*h)
        u,v=c*u+s/ki*v,-ki*s*u+c*v
    return total

def right_zero_count(kpoint):
    k=mp.iv.mpf([mp.nstr(kpoint,75),mp.nstr(kpoint,75)])
    u=mp.iv.mpf([1,1]);v=mp.iv.mpf([4,4])
    return segment_zero_count(u,v,k,mp.iv.mpf('0.5'))

def isolate(fun,char_iv,zero_count,k0,n,side):
    lo=mp.mpf(str(k0))-HALF_WIDTH
    hi=mp.mpf(str(k0))+HALF_WIDTH
    flo=fun(lo); fhi=fun(hi)
    if flo*fhi>=0:
        raise RuntimeError(f'{side} candidate bracket failed to straddle mode {n}')
    for _ in range(BISECTIONS):
        mid=(lo+hi)/2
        fm=fun(mid)
        if flo*fm<=0:
            hi=mid; fhi=fm
        else:
            lo=mid; flo=fm
    lo_s=mp.nstr(lo,75); hi_s=mp.nstr(hi,75)
    slo=iv_sign(char_iv(mp.iv.mpf([lo_s,lo_s])))
    shi=iv_sign(char_iv(mp.iv.mpf([hi_s,hi_s])))
    if slo==0 or shi==0 or slo==shi:
        raise RuntimeError(f'{side} interval characteristic signs failed at mode {n}: {slo},{shi}')
    clo=zero_count(lo); chi=zero_count(hi)
    if (clo,chi)!=(n-1,n):
        raise RuntimeError(f'{side} Sturm index failed at mode {n}: {(clo,chi)}')
    lamlo=lo*lo; lamhi=hi*hi
    return {
      'n':n,'k_lo':lo_s,'k_hi':hi_s,
      'lambda_lo':mp.nstr(lamlo,65),'lambda_hi':mp.nstr(lamhi,65),
      'char_signs':[slo,shi],'sturm_counts':[clo,chi]
    }

L_left=mp.mpf(7)/22
kmax=float(max(mp.pi*(N+1)/L_left,mp.pi*(N+1)/mp.mpf('0.5'))*mp.mpf('1.02'))
kgrid=np.arange(1.0e-5,kmax,K_STEP,dtype=np.float64)
start=time.time()
left_vals=char_left_float(kgrid)
right_vals=char_right_float(kgrid)
left_idx=np.flatnonzero(left_vals[:-1]*left_vals[1:]<0.0)
right_idx=np.flatnonzero(right_vals[:-1]*right_vals[1:]<0.0)
if len(left_idx)<N or len(right_idx)<N:
    raise RuntimeError(f'candidate root count insufficient: {len(left_idx)}, {len(right_idx)}')
left_candidates=[];right_candidates=[]
for j in left_idx[:N]:
    left_candidates.append(brentq(lambda z:float(char_left_float(np.array([z]))[0]),kgrid[j],kgrid[j+1],xtol=1e-12,rtol=1e-13))
for j in right_idx[:N]:
    right_candidates.append(brentq(lambda z:float(char_right_float(np.array([z]))[0]),kgrid[j],kgrid[j+1],xtol=1e-12,rtol=1e-13))
scan_seconds=time.time()-start

rows=[];start=time.time()
for n,(kl,kr) in enumerate(zip(left_candidates,right_candidates),start=1):
    L=isolate(char_left_mp,char_left_iv,left_zero_count,kl,n,'left')
    R=isolate(char_right_mp,char_right_iv,right_zero_count,kr,n,'right')
    rows.append({'n':n,'ell':L,'r':R})
    if n%200==0:
        print(f'certified {n}/{N} modes; elapsed {time.time()-start:.1f}s',flush=True)
cert_seconds=time.time()-start

first_ell_hi=mp.mpf(rows[0]['ell']['lambda_hi'])
first_r_lo=mp.mpf(rows[0]['r']['lambda_lo'])
assert first_ell_hi<first_r_lo
ordering_gaps=[mp.mpf(row['ell']['lambda_lo'])-mp.mpf(row['r']['lambda_hi']) for row in rows[1:]]
assert all(gap>0 for gap in ordering_gaps)
min_ordering_gap=min(ordering_gaps)

eta=mp.mpf('0')
max_delta_rel_r=mp.mpf('0');max_delta_rel_ell=mp.mpf('0')
mid_ell=[];mid_r=[];rows_csv=[]
round_rel=mp.power(2,-62)
for row in rows:
    n=row['n']
    elo=mp.mpf(row['ell']['lambda_lo']);ehi=mp.mpf(row['ell']['lambda_hi'])
    rlo=mp.mpf(row['r']['lambda_lo']);rhi=mp.mpf(row['r']['lambda_hi'])
    emid=(elo+ehi)/2;rmid=(rlo+rhi)/2
    estr=mp.nstr(emid,30);rstr=mp.nstr(rmid,30)
    ewrite=mp.mpf(estr);rwrite=mp.mpf(rstr)
    de=max(abs(ewrite-elo),abs(ehi-ewrite))+round_rel*abs(ewrite)
    dr=max(abs(rwrite-rlo),abs(rhi-rwrite))+round_rel*abs(rwrite)
    max_delta_rel_ell=max(max_delta_rel_ell,de/elo)
    max_delta_rel_r=max(max_delta_rel_r,dr/rlo)
    if n>=2:
        dq=dr/elo+rhi*de/(elo*elo)
        eta+=dq+dr/(mp.e*rlo)
    mid_ell.append(estr);mid_r.append(rstr)
    rows_csv.append((n,row['ell']['lambda_lo'],row['ell']['lambda_hi'],row['r']['lambda_lo'],row['r']['lambda_hi'],
                     row['ell']['char_signs'][0],row['ell']['char_signs'][1],row['ell']['sturm_counts'][0],row['ell']['sturm_counts'][1],
                     row['r']['char_signs'][0],row['r']['char_signs'][1],row['r']['sturm_counts'][0],row['r']['sturm_counts'][1]))

csv_path=ROOT/'spectrum_intervals_3200.csv'
with csv_path.open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['n','ell_lambda_lo','ell_lambda_hi','r_lambda_lo','r_lambda_hi',
                'ell_char_sign_lo','ell_char_sign_hi','ell_sturm_lo','ell_sturm_hi',
                'r_char_sign_lo','r_char_sign_hi','r_sturm_lo','r_sturm_hi']);w.writerows(rows_csv)
with gzip.open(str(csv_path)+'.gz','wt',newline='') as f:
    w=csv.writer(f);w.writerow(['n','ell_lambda_lo','ell_lambda_hi','r_lambda_lo','r_lambda_hi',
                'ell_char_sign_lo','ell_char_sign_hi','ell_sturm_lo','ell_sturm_hi',
                'r_char_sign_lo','r_char_sign_hi','r_sturm_lo','r_sturm_hi']);w.writerows(rows_csv)
(ROOT/'ell_longdouble.txt').write_text('\n'.join(mid_ell)+'\n')
(ROOT/'r_longdouble.txt').write_text('\n'.join(mid_r)+'\n')

config={'mode_count':N,'mp_dps':MP_DPS,'interval_dps':IV_DPS,'root_bisections':BISECTIONS,
        'half_width_k':'0.2','k_step':K_STEP,
        'speed_density':[{'left':0.0,'right':1/66,'m':25.0},{'left':1/66,'right':0.5,'m':0.25},{'left':0.5,'right':1.0,'m':1.0}],
        'source':0.5,'robin_left':4.0,'robin_right':4.0,'geometry':'resistance-coordinate benchmark'}
config_path=ROOT/'spectrum_interval_config.json'
config_path.write_text(json.dumps(config,indent=2)+'\n')
source_sha=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
config_sha=hashlib.sha256(config_path.read_bytes()).hexdigest()
summary={
 'status':'all 3200 left and right conditional eigenvalues isolated with interval characteristic signs and Sturm-Pruefer zero counts',
 'mode_count':N,
 'candidate_scan':{'k_step':K_STEP,'k_max':kmax,'grid_points':int(len(kgrid)),
                   'left_candidates':int(len(left_idx)),'right_candidates':int(len(right_idx)),
                   'runtime_seconds':scan_seconds},
 'interval_certification':{'mp_dps':MP_DPS,'interval_dps':IV_DPS,'root_bisections':BISECTIONS,
                            'half_width_k':mp.nstr(HALF_WIDTH,30),'runtime_seconds':cert_seconds,
                            'all_left_mode_indices_verified':True,'all_right_mode_indices_verified':True,
                            'all_endpoint_signs_opposite':True,'all_sturm_counts_nminus1_n':True,
                            'ell1_less_r1_interval_verified':True,
                            'r_n_less_ell_n_for_n2_to_3200_interval_verified':True,
                            'minimum_r_to_ell_interval_gap_n2_to_3200':mp.nstr(min_ordering_gap,30)},
 'root_interval_sensitivity':{'total_variation_bound_finite_product':mp.nstr(eta,30),
                              'max_relative_ell_interval_radius':mp.nstr(max_delta_rel_ell,20),
                              'max_relative_r_interval_radius':mp.nstr(max_delta_rel_r,20),
                              'bound_formula':'TV(P_n,P_mid_n) <= |q-q_mid| + |r-r_mid|/(e*r_min), q=r/ell; total product-law TV <= sum_{n=2}^{3200} TV_n'},
 'source_sha256':source_sha,'configuration_sha256':config_sha,
 'outputs':{'interval_csv_sha256':hashlib.sha256(csv_path.read_bytes()).hexdigest(),
            'interval_csv_gz_sha256':hashlib.sha256(Path(str(csv_path)+'.gz').read_bytes()).hexdigest(),
            'ell_mid_sha256':hashlib.sha256((ROOT/'ell_longdouble.txt').read_bytes()).hexdigest(),
            'r_mid_sha256':hashlib.sha256((ROOT/'r_longdouble.txt').read_bytes()).hexdigest()},
 'environment':{'python':sys.version,'platform':platform.platform(),
                'cpu':next((z.split(':',1)[1].strip() for z in Path('/proc/cpuinfo').read_text().splitlines() if z.startswith('model name')),platform.processor()),
                'logical_cpus':os.cpu_count(),'numpy':np.__version__,'scipy':scipy.__version__,
                'mpmath':mp.__version__,'mp_dps':MP_DPS,'interval_dps':IV_DPS}}
(ROOT/'spectrum_intervals_3200_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
