#!/usr/bin/env python3
"""Q1 optical-origin curvature enclosure on (0,t_upper], using the signed endpoint jet at the matching saddle lower limit.

Uses the full-path W-jet bounds, their exact logarithmic-jet consequences,
Q1 spectral intervals, and signed endpoint first-log-jet intervals.
"""
import json, hashlib, platform, sys
from fractions import Fraction as F
from pathlib import Path
import mpmath as mp

ROOT=Path(__file__).resolve().parent
CONST=json.loads((ROOT/'q1_optical_constants_output.json').read_text())
MAIN=json.loads((ROOT/'q1_optical_mainpath_output.json').read_text())
INPUT=json.loads((ROOT/'q1_optical_short_time_input.json').read_text())
iv=mp.iv; iv.dps=60; I=iv.mpf

def box(p): return I([mp.nstr(mp.mpf(F(p[0]).numerator)/F(p[0]).denominator,70),mp.nstr(mp.mpf(F(p[1]).numerator)/F(p[1]).denominator,70)])
def dec(x): return mp.nstr(mp.mpf(x),50)

def frac_pair(x): return [F(v) for v in x]

ellX=box(CONST['optical_path_lengths']['ell_X'])
ellT=box(CONST['optical_path_lengths']['ell_T'])
betaX=ellX**2/4; betaT=ellT**2/4
B=box(CONST['spectral_constants']['B_right_DR'])
L=box(CONST['spectral_constants']['L_left_DR'])
AT=box(MAIN['optical_endpoint_jet_bounds_t_le_0p0015']['T_theta_1']['A_interval'])
AX=box(MAIN['optical_endpoint_jet_bounds_t_le_0p0015']['X_theta_0']['A_interval'])
q2X=I(MAIN['optical_endpoint_jet_bounds_t_le_0p0015']['X_theta_0']['q2'])
q3X=I(MAIN['optical_endpoint_jet_bounds_t_le_0p0015']['X_theta_0']['q3'])
q2T=I(MAIN['optical_endpoint_jet_bounds_t_le_0p0015']['T_theta_1']['q2'])
q3T=I(MAIN['optical_endpoint_jet_bounds_t_le_0p0015']['T_theta_1']['q3'])
tmax=I(INPUT['t_upper'])
t=I(['0',INPUT['t_upper']])


def component_origin(beta,lam,A,q2i,q3i):
    # At the origin saddle u_min, q2 and q3 scale as (t/tmax)^2.
    b_radius=q2i*(t/tmax)**2
    c_radius=q3i*(t/tmax)**2
    b=I([-1,1])*b_radius
    c=I([-1,1])*c_radius
    z=-t/(2*beta)+lam*t*t/beta+t*t*A/(beta*beta)
    zp=-1/(2*beta)+2*lam*t/beta+2*t*A/(beta*beta)+b/beta
    # Algebraically cancel t in the b/t and c/t terms before interval evaluation.
    zpp=2*lam/beta+2*A/(beta*beta)+I([-1,1])*(4*q2i+q3i)*t/(beta*tmax*tmax)
    if not (1+z).a>0: raise ArithmeticError('1+z positivity failed')
    phi=zpp/(1+z)-(zp/(1+z))**2
    return phi,{'z':z,'zprime':zp,'zsecond':zpp,'one_plus_z':1+z}

phiT,diagT=component_origin(betaT,L,AT,q2T,q3T)
phiX,diagX=component_origin(betaX,B,AX,q2X,q3X)
R=phiT-phiX
lead=2*(betaT-betaX)
# Since |b_i|<=q2_i*(4/u_i)^4, the correction to Delta's t^-3
# coefficient is bounded by (q2_X+q2_T)*tmax.
delta_coeff_interval=lead-(q2X+q2T)*tmax
delta_coeff_lower=delta_coeff_interval.a
if not (delta_coeff_lower>0): raise ArithmeticError('Delta coefficient lower bound not positive')
if not R.b < 0: raise ArithmeticError(f'R upper is not negative: {R}')

out={
 'status':'PASS_Q1_OPTICAL_ORIGIN_CURVATURE',
 'domain':{'t':INPUT['origin_interval'],'t_upper':INPUT['t_upper'],'t_upper_exact':INPUT['t_upper_exact']},
 'beta_intervals':{'X':[str(betaX.a),str(betaX.b)],'T':[str(betaT.a),str(betaT.b)]},
 'signed_A_intervals':{
   'X':MAIN['optical_endpoint_jet_bounds_t_le_0p0015']['X_theta_0']['A_interval'],
   'T':MAIN['optical_endpoint_jet_bounds_t_le_0p0015']['T_theta_1']['A_interval']},
 'logarithmic_jet_bounds_u4':MAIN['logarithmic_jet_bounds'],
 'optical_endpoint_jet_bounds':{'X':{'q2':str(q2X),'q3':str(q3X)},'T':{'q2':str(q2T),'q3':str(q3T)}},
 'Delta':{'leading_coefficient_interval':[str(lead.a),str(lead.b)],
          'certified_lower_coefficient':str(delta_coeff_lower),
          'statement':f'Delta(t) > {delta_coeff_lower}/t^3'},
 'R_remainder':{'T_phi_interval':[str(phiT.a),str(phiT.b)],
                 'X_phi_interval':[str(phiX.a),str(phiX.b)],
                 'R_interval':[str(R.a),str(R.b)],
                 'certified_upper':str(R.b)},
 'origin_gtt_conclusion':f"g_tt(t,theta) = -Delta(t,theta) + R(t,theta) < 0 for all Q1 and 0<t<={INPUT['t_upper']}",
 'runtime':{'environment':'ChatGPT Linux container','python':sys.version.split()[0],
            'mpmath':mp.__version__,'interval_backend':'mpmath.iv','interval_digits':iv.dps,
            'platform':platform.platform(),'gpu':'not used'},
 'constants_output_sha256':hashlib.sha256((ROOT/'q1_optical_constants_output.json').read_bytes()).hexdigest(),
 'mainpath_output_sha256':hashlib.sha256((ROOT/'q1_optical_mainpath_output.json').read_bytes()).hexdigest(),
 'input_sha256':hashlib.sha256((ROOT/'q1_optical_short_time_input.json').read_bytes()).hexdigest()
}
(ROOT/'q1_optical_short_time_output.json').write_text(json.dumps(out,indent=2)+'\n')
out['output_sha256']=hashlib.sha256((ROOT/'q1_optical_short_time_output.json').read_bytes()).hexdigest()
print(json.dumps(out,indent=2))
