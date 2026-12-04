"""Outward interval evaluation of the short-time final-curvature limit."""
import mpmath as mp
from mpmath import iv
iv.dps=80

def box(a,b=None):
    return iv.mpf(a) if b is None else iv.mpf([a,b])

L1=box('14.2330872274048414782361839368066665512102034171762619233083054271190034491',
       '14.2330872274048414782361854458772269905737002190584974009966058271190045468')
R1=box('20.9567972007820985332003074125962705189067628747782692687681320121225473684',
       '20.9567972007820985332003092437400530016302547319096070077518468121225495962')

beta_T=iv.mpf(1)/16
beta_X=iv.mpf(49)/1936
ell1_T=iv.mpf(-4)
ell1_X=iv.mpf(-4)/5

gamma_T=L1+ell1_T/iv.sqrt(beta_T)
gamma_X=R1+ell1_X/iv.sqrt(beta_X)
R_T0=2*gamma_T/beta_T-1/(4*beta_T**2)
R_X0=2*gamma_X/beta_X-1/(4*beta_X**2)
R0=R_T0-R_X0

print('beta_T',beta_T)
print('beta_X',beta_X)
print('ell1_T',ell1_T)
print('ell1_X',ell1_X)
print('gamma_T',gamma_T)
print('gamma_X',gamma_X)
print('R_T_origin_constant',R_T0)
print('R_X_origin_constant',-R_X0)
print('R_origin_limit',R0)
assert R0.b<0
