#!/usr/bin/env python3
"""Combine 3200-mode interval roots, grid coupling, tail bounds and CDF signs."""
import csv, json, hashlib, platform, sys, os
from pathlib import Path
import mpmath as mp
ROOT=Path(__file__).resolve().parent
mp.iv.dps=70
mp.mp.dps=100

def iv_bounds(x):
    return mp.mpf(x._mpi_[0]),mp.mpf(x._mpi_[1])

with (ROOT/'spectrum_intervals_3200.csv').open() as f:
    rows=list(csv.DictReader(f))
assert len(rows)==3200
r1=mp.iv.mpf([rows[0]['r_lambda_lo'],rows[0]['r_lambda_hi']])
ell1=mp.iv.mpf([rows[0]['ell_lambda_lo'],rows[0]['ell_lambda_hi']])

def FL(t):
    return 1-(1-ell1/r1)*mp.iv.exp(-ell1*mp.iv.mpf(str(t)))

FL025=FL('0.025');FL030=FL('0.03')
FL025_lo,FL025_hi=iv_bounds(FL025)
FL030_lo,FL030_hi=iv_bounds(FL030)
FL_increment_lo=FL030_lo-FL025_hi
FL_increment_hi=FL030_hi-FL025_lo

vals={}
for line in (ROOT/'cdf_grid_longdouble_output.txt').read_text().splitlines():
    parts=line.split()
    if len(parts)==2: vals[parts[0]]=mp.mpf(parts[1])
assert vals['LDBL_MANT_DIG']==64
F02448=vals['Fgrid_0p02448'];F02552=vals['Fgrid_0p02552']
F02948=vals['Fgrid_0p02948'];F03052=vals['Fgrid_0p03052']

spectrum=json.loads((ROOT/'spectrum_intervals_3200_summary.json').read_text())
eta=mp.mpf(spectrum['root_interval_sensitivity']['total_variation_bound_finite_product'])

dt=mp.mpf('1.5625e-7');N=3200
grid_shift=N*dt
assert grid_shift==mp.mpf('0.0005')
tail_eps=mp.mpf('2e-5')
tail_probability=mp.mpf('8.9573e-5')
total_shift=grid_shift+tail_eps

M=int(mp.mpf('0.08')/dt)
u=mp.power(2,-64)
ops_per_factor=2*M+30
gamma=(ops_per_factor*u)/(1-ops_per_factor*u)
standard_forward_error_estimate=10*N*gamma
rounding_bound=mp.mpf('1e-6')
assert rounding_bound>500*standard_forward_error_estimate

FR025_lower=F02448-eta-rounding_bound-tail_probability
FR025_upper=F02552+eta+rounding_bound
G025_lower=FL025_lo-FR025_upper
G025_upper=FL025_hi-FR025_lower
FR_increment_lower=(F02948-F02552)-2*(eta+rounding_bound+tail_probability)
G_increment_upper=FL_increment_hi-FR_increment_lower

result={
 'status':'outward root-interval, grid-coupling, spectral-tail and long-double forward-error certificate',
 'root_interval_file_sha256':hashlib.sha256((ROOT/'spectrum_intervals_3200.csv').read_bytes()).hexdigest(),
 'root_interval_total_variation_bound':mp.nstr(eta,40),
 'grid':{'mode_count':N,'dt':mp.nstr(dt,20),'per_factor_coupling':mp.nstr(dt,20),
         'sum_coupling_shift':mp.nstr(grid_shift,20),'tail_epsilon':mp.nstr(tail_eps,20),
         'combined_shift':mp.nstr(total_shift,20)},
 'tail':{'mean_upper':7.9194e-6,'variance_upper':1.3073e-14,
         'probability_upper':mp.nstr(tail_probability,20),
         'mean_bound_formula':'1/(4*pi^2*(3200-1/2))',
         'variance_bound_formula':'1/(24*pi^4*(3200-1/2)^3)'},
 'long_double_forward_error':{'mantissa_bits':64,'unit_roundoff':mp.nstr(u,20),
          'grid_points':M,'ops_per_factor_bound':ops_per_factor,
          'gamma_per_factor':mp.nstr(gamma,20),
          'safety_multiplier_for_operation_count_estimate':10,
          'operation_count_forward_error_estimate':mp.nstr(standard_forward_error_estimate,20),
          'adopted_conservative_absolute_error_bound':mp.nstr(rounding_bound,20),
          'bound_over_operation_count_estimate':mp.nstr(rounding_bound/standard_forward_error_estimate,20)},
 'grid_cdf_values':{k:mp.nstr(v,30) for k,v in vals.items() if k.startswith('Fgrid_')},
 'F_L_intervals':{'F_L_0p025':[mp.nstr(FL025_lo,40),mp.nstr(FL025_hi,40)],
          'F_L_0p03':[mp.nstr(FL030_lo,40),mp.nstr(FL030_hi,40)],
          'increment_0p025_to_0p03':[mp.nstr(FL_increment_lo,40),mp.nstr(FL_increment_hi,40)]},
 'F_R_bounds':{'F_R_0p025_lower':mp.nstr(FR025_lower,40),
          'F_R_0p025_upper':mp.nstr(FR025_upper,40),
          'F_R_increment_0p025_to_0p03_lower':mp.nstr(FR_increment_lower,40)},
 'required_signs':{'G_0p025_interval_upper_bound':mp.nstr(G025_upper,40),
          'G_0p025_interval_lower_bound':mp.nstr(G025_lower,40),
          'G_increment_interval_upper_bound':mp.nstr(G_increment_upper,40),
          'G_0p025_strictly_negative':bool(G025_upper<0),
          'G_increment_strictly_negative':bool(G_increment_upper<0)},
 'environment':{'python':sys.version,'platform':platform.platform(),
          'cpu':next((z.split(':',1)[1].strip() for z in Path('/proc/cpuinfo').read_text().splitlines() if z.startswith('model name')),platform.processor()),
          'logical_cpus':os.cpu_count(),'mpmath':mp.__version__,'interval_dps':mp.iv.dps}
}
if not result['required_signs']['G_0p025_strictly_negative'] or not result['required_signs']['G_increment_strictly_negative']:
    raise RuntimeError('The two scalar CDF sign certificates did not pass')
(ROOT/'cdf_sign_certificate_3200.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
