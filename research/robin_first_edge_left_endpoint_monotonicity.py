import platform, sys
import mpmath as mp
from mpmath import iv
mp.mp.dps = 90
iv.dps = 70
I = iv.mpf
D = I(49) / I(484)
A = D / 4
B = I(5) / 2
t0 = I('0.0015')
ell1 = I('8.6')
ell2 = I('3200')
ell3 = I('56000000')
c1 = 2 / (D - 2*t0) + ell1
c2 = ell2
c3 = ell3
q_factor = A - B*t0 - c1*t0**2
C_factor = 2*A - B*t0 - c2*t0**3
assert q_factor.a > 0
assert C_factor.a > 0
margin = q_factor*C_factor - 6*A*t0 - c3*t0**5
assert margin.a > 0
print('ROBIN_FIRST_EDGE_LEFT_ENDPOINT_MONOTONICITY: PASS')
print('D', D)
print('A', A)
print('ell1_upper', ell1, 'ell2_upper', ell2, 'ell3_upper', ell3)
print('q_factor_lower', q_factor)
print('C_factor_lower', C_factor)
print("t0^5*(q_X*C_X-q_X'')_lower", margin)
print('q_X(t0)_lower', q_factor / t0**2)
print('C_X(t0)_lower', C_factor / t0**3)
print('STATUS PASS: f_X(t)*C_X(t) is strictly increasing for 0<t<=0.0015')
print('runtime', platform.platform(), 'Python', sys.version.split()[0],
      'mpmath', mp.__version__, 'interval_digits', iv.dps)
