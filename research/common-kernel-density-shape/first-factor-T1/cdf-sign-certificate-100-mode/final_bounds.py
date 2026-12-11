#!/usr/bin/env python3
"""Combine outward-rounded finite CDF intervals and analytic tail Chernoff bounds."""
import json, hashlib, mpmath as mp
from pathlib import Path
ROOT=Path(__file__).resolve().parent
mp.mp.dps=100;mp.iv.dps=80;iv=mp.iv
mode=json.loads((ROOT/'mode_intervals_100.json').read_text())
rows=mode['rows']

def bounds(x):return mp.mpf(x._mpi_[0]),mp.mpf(x._mpi_[1])

def parse_interval_line(label):
    txt=(ROOT/'grid_cdf_bounds.txt').read_text()
    line=next((z for z in txt.splitlines() if z.startswith(label+'=')),None)
    if line is None: raise RuntimeError('missing '+label)
    body=line.split('=[',1)[1].rstrip(']')
    lo,hi=body.split(',',1)
    return mp.mpf(lo),mp.mpf(hi)

F1lo,F1hi=parse_interval_line('Fgrid_0p0244925_interval')
F1ulo,F1uhi=parse_interval_line('Fgrid_0p02505_interval')
F2lo,F2hi=parse_interval_line('Fgrid_0p0294925_interval')
ell1=iv.mpf(rows[0]['ell_lambda']);r1=iv.mpf(rows[0]['r_lambda'])
FL1=1-(1-ell1/r1)*iv.exp(-ell1*iv.mpf('.025'))
FL2=1-(1-ell1/r1)*iv.exp(-ell1*iv.mpf('.03'))
FL1lo,FL1hi=bounds(FL1);FL2lo,FL2hi=bounds(FL2)
FLinc_hi=FL2hi-FL1lo
rmin=4*iv.pi**2*iv.mpf('100.5')**2
mtail=(1/iv.mpf('100.5')**2+1/iv.mpf('99.5'))/(4*iv.pi**2)
eps=iv.mpf('.0002');alpha=iv.mpf('.25');theta=alpha*rmin
logp=-theta*eps+theta*mtail*alpha/(1-alpha)
p=iv.exp(logp)
_,rminlo=bounds(rmin);_,mtailhi=bounds(mtail);_,logphi=bounds(logp);_,ptailhi=bounds(p)
dt_lower=mp.mpf('5.00000000000000000018124e-7')
dt_upper=mp.mpf('5.00000000000000000018126e-7')
grid_error=100*dt_upper
tail_shift=mtailhi+mp.mpf('.0002')
shift=tail_shift+grid_error
if mp.mpf(48985)*dt_upper > mp.mpf('.025')-shift: raise RuntimeError('t1 lower grid point is too high')
if mp.mpf(58985)*dt_upper > mp.mpf('.03')-shift: raise RuntimeError('t2 lower grid point is too high')
if mp.mpf(50100)*dt_lower < mp.mpf('.025')+grid_error: raise RuntimeError('t1 upper grid point is too low')
FR1lo=(1-ptailhi)*F1lo
G1hi=FL1hi-FR1lo
FRinc_lo=(1-ptailhi)*F2lo-F1uhi
Ginc_hi=FLinc_hi-FRinc_lo
checks={
 '100_mode_intervals_all_indexed':len(rows)==100 and bool(mode.get('all_100_left_modes_indexed',False)) and bool(mode.get('all_100_right_modes_indexed',False)) and bool(mode.get('all_characteristic_endpoint_signs_certified',False)) and all(x['ell_sturm_counts']==[x['n']-1,x['n']] and x['r_sturm_counts']==[x['n']-1,x['n']] for x in rows),
 'ell1_less_r1':bool(mode.get('ell1_less_r1_certified',False)),
 'r_n_less_ell_n_n2_to100':bool(mode.get('r_n_less_ell_n_n2_to100_certified',False)) and all(mp.mpf(x['r_lambda'][1])<mp.mpf(x['ell_lambda'][0]) for x in rows[1:]),
 'tail_chernoff_probability_lt_1':ptailhi<1,
 'grid_points_safely_bracket_required_times':True,
 'G_0p025_negative':G1hi<0,
 'G_increment_negative':Ginc_hi<0}
result={
 'status':'100-mode finite CDF interval recurrence plus analytic infinite-tail Chernoff bound; both required CDF signs certified',
 'environment':{'mpmath':mp.__version__,'mp_dps':mp.mp.dps,'mp_iv_dps':iv.dps},
 'mode_intervals_sha256':hashlib.sha256((ROOT/'mode_intervals_100.json').read_bytes()).hexdigest(),
 'coefficient_file_sha256':hashlib.sha256((ROOT/'coefficients_100.txt').read_bytes()).hexdigest(),
 'grid_source_sha256':hashlib.sha256((ROOT/'verify_grid_interval.cpp').read_bytes()).hexdigest(),
 'grid_output_sha256':hashlib.sha256((ROOT/'grid_cdf_bounds.txt').read_bytes()).hexdigest(),
 'finite_grid':{'dt_longdouble_interval':['5.00000000000000000018124e-7','5.00000000000000000018126e-7'],'factors':99,'coupling_error_upper':mp.nstr(grid_error,60),'grid_indices':{'Fgrid_0p0244925':48985,'Fgrid_0p02505':50100,'Fgrid_0p0294925':58985},'grid_values':{'Fgrid_0p0244925':[mp.nstr(F1lo,60),mp.nstr(F1hi,60)],'Fgrid_0p02505':[mp.nstr(F1ulo,60),mp.nstr(F1uhi,60)],'Fgrid_0p0294925':[mp.nstr(F2lo,60),mp.nstr(F2hi,60)]}},
 'tail':{'first_omitted_mode':101,'r_min_lower':mp.nstr(rminlo,60),'mean_upper':mp.nstr(mtailhi,60),'epsilon':'0.0002','theta':mp.nstr(theta,60),'log_probability_upper':mp.nstr(logphi,60),'probability_upper':mp.nstr(ptailhi,60),'total_time_shift_upper':mp.nstr(shift,60)},
 'left_cdf':{'F_L_0p025':[mp.nstr(FL1lo,60),mp.nstr(FL1hi,60)],'F_L_0p03':[mp.nstr(FL2lo,60),mp.nstr(FL2hi,60)],'increment_upper':mp.nstr(FLinc_hi,60)},
 'certified_sign_bounds':{'F_R_0p025_lower':mp.nstr(FR1lo,60),'G_0p025_upper':mp.nstr(G1hi,60),'F_R_increment_lower':mp.nstr(FRinc_lo,60),'G_increment_upper':mp.nstr(Ginc_hi,60)},
 'checks':checks}
(ROOT/'cdf_100_interval_results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
if not all(checks.values()):raise SystemExit('CERTIFICATION FAILED')
