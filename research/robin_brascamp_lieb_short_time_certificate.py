"""Interval arithmetic checks for the Robin short-time Brascamp-Lieb certificate.

This script does not solve new spectral roots or scan time grids. It checks the
coarse root bounds, transfer-matrix constants, endpoint remainder bounds, and
all scalar inequalities used in the analytic proof on 0 < t <= 1e-4.
"""
import json
import platform
import sys
from fractions import Fraction
from pathlib import Path
import mpmath as mp
from mpmath import iv

HERE = Path(__file__).resolve().parent
CFG = json.loads((HERE / "robin_brascamp_lieb_short_time_certificate_input.json").read_text(encoding="utf-8"))
mp.mp.dps = 80
iv.dps = 70
I = iv.mpf

def upper(x):
    return mp.make_mpf(x._mpi_[1])

def lower(x):
    return mp.make_mpf(x._mpi_[0])

def abs_upper(x):
    return max(abs(lower(x)), abs(upper(x)))

def assert_lt(x, bound):
    assert upper(x) < mp.mpf(str(bound)), (x, bound)

def mat(k, h, D):
    sd = iv.sqrt(D)
    z = k * h / sd
    C, S = iv.cos(z), iv.sin(z)
    return [[C, S / (sd * k)], [-sd * k * S, C]]

def mm(A, B):
    return [
        [A[0][0] * B[0][0] + A[0][1] * B[1][0],
         A[0][0] * B[0][1] + A[0][1] * B[1][1]],
        [A[1][0] * B[0][0] + A[1][1] * B[1][0],
         A[1][0] * B[0][1] + A[1][1] * B[1][1]],
    ]

def full_characteristic(k):
    M = mm(mat(k, I(1) / 2, I(1)),
           mm(mat(k, I(4) / 33, I(1) / 4),
              mat(k, I(25) / 66, I(25))))
    y = M[0][0] + 4 * M[0][1]
    p = M[1][0] + 4 * M[1][1]
    return p + 4 * y

# Coarse first-eigenvalue bracket from exact interval endpoint signs.
D5 = full_characteristic(iv.sqrt(I(5)))
D6 = full_characteristic(iv.sqrt(I(6)))
assert lower(D5) > 0 and upper(D6) < 0
# The existing Sturm-Pruefer root indexing identifies this sign-changing root
# as the first global eigenvalue; therefore 5 < lambda_1 < 6.

# Independent high-precision check of the closed transfer-matrix factorization.
def mp_mat(q, a, D):
    sd = mp.sqrt(D)
    C, S = mp.cosh(q*a), mp.sinh(q*a)
    return mp.matrix([[C, S/(sd*q)], [sd*q*S, C]])

def mp_ng(q):
    r1 = (q-4)/(q+4)
    r2 = (5*q-4)/(5*q+4)
    return (1-mp.mpf(9)/11*r2*mp.e**(-mp.mpf(5)*q/33)
            -mp.mpf(3)/11*mp.e**(-mp.mpf(16)*q/33)
            +mp.mpf(1)/3*r2*mp.e**(-mp.mpf(7)*q/11)
            -mp.mpf(1)/3*r1*mp.e**(-q)
            +mp.mpf(3)/11*r1*r2*mp.e**(-mp.mpf(38)*q/33)
            +mp.mpf(9)/11*r1*mp.e**(-mp.mpf(49)*q/33)
            -r1*r2*mp.e**(-mp.mpf(18)*q/11))

for qv in [mp.mpf(1), mp.mpf(3), mp.mpf(10)]:
    M = (mp_mat(qv, mp.mpf(33)/66, 1)
         * mp_mat(qv, mp.mpf(16)/66, mp.mpf(1)/4)
         * mp_mat(qv, mp.mpf(5)/66, 25))
    y, p = M*mp.matrix([1, 4])
    direct = p + 4*y
    closed = (mp.mpf(33)*(qv+4)*(5*qv+4)/(80*qv)
              * mp.e**(mp.mpf(9)*qv/11)*mp_ng(qv))
    assert abs(direct/closed-1) < mp.mpf('1e-70')

# Reused rigorous brackets imply 15 < c < 16 and 20 < R_1 < 21.
lam1 = I(["5", "6"])
c = I(["15", "16"])
R1 = I(["20", "21"])
alpha = I(4) / 5
B = lam1 + c - R1 + alpha**2
D = lam1 * c + alpha**2 * R1
E = (D + B * alpha**2) / (R1 + alpha**2)
F = B - E
G = -alpha * F
assert abs_upper(B) < 3
assert abs_upper(E) < 6
assert abs_upper(F) < 9
assert abs_upper(G) < 8

# Bounds for the positive convolution ratios in the partial-fraction inverse.
t = I("1e-4")
d = I(7) / 22
d2 = d**2
R1max = I(21)
r0 = 2 * t / d / (1 - 2 * t / d2)
r0p = 2 / d / (1 - 2 * t / d2)**2
beta_alpha = 2 * t / d2
r_alpha = 2 * t / d * (1 + beta_alpha)
r_alpha_p = ((2 / d) * (1 + beta_alpha)
             + (2 * t / d) * ((4 + 6 * beta_alpha) / d2
                              + (2 * alpha / d) * (1 + 2 * beta_alpha)))
j = 4 * t**2 / d2
j_p = 10 * t / d2 + 4 * R1max * t**2 / d2
r_b = 4 * t**2 / (d2 - 2 * t)
r_b_p = 8 * t / (d2 - 2 * t) + 8 * t**2 / (d2 - 2 * t)**2
J_p = 1 + R1max * t + d2 / (4 * t) - I(1) / 2
j_q = r_b * (1 + R1max * t)
j_q_p = r_b_p * (1 + R1max * t) + r_b * R1max * J_p

assert_lt(r0, "0.00063")
assert_lt(r0p, "6.32")
assert_lt(r_alpha, "0.00063")
assert_lt(r_alpha_p, "6.33")
assert_lt(j, "4e-7")
assert_lt(j_p, "0.01")
assert_lt(j_q, "4e-7")
assert_lt(j_q_p, "0.011")

delta_main = alpha * r0 + I(6) * r_alpha * r0 + I(9) * j_q + I(8) * j * r0
delta_main_p = (alpha * r0p
                + I(6) * (r_alpha_p * r0 + r_alpha * r0p)
                + I(9) * j_q_p
                + I(8) * (j_p * r0 + j * r0p))
assert_lt(delta_main, "0.0006")
assert_lt(delta_main_p, "5.3")

# Reflection term: exact transfer-matrix reflection gap and Bromwich bound.
d_ref = I(31) / 66
alpha_ref = I(65) / 2178
A_contour = d_ref**2 / (2 * t)
sigma = d_ref**2 / (4 * t**2)
assert lower(A_contour) > 37
assert lower(sigma) > 5_000_000
assert_lt(I(16) / sigma, "1e-5")
refl_small = 4 * iv.exp(-I(5) * d_ref / (66 * t))
assert_lt(refl_small, "0.01")
rational_R_bound = ((1 + I(6) / sigma) * (1 + I(16) / sigma)
                    / ((1 - I(21) / sigma)
                       * (1 - alpha / iv.sqrt(sigma))))
assert_lt(rational_R_bound, "1.001")
# J_m(A) <= 64/sqrt(A), m <= 2, A >= 37, is the elementary
# Bromwich integral lemma already used in the f_Z reflection certificate.
C0 = (I("6.006") / (2 * iv.pi) * 64 * iv.sqrt(2)
      * d_ref**2 / 8)
C1 = (I("6.006") / (2 * iv.pi) * 64 * iv.sqrt(2)
      * d_ref**4 / 32 * (1 + I(16) / sigma))
assert_lt(C0, "2.4")
assert_lt(C1, "0.14")
leading_gq = d2 / (8 * iv.sqrt(iv.pi))
exp_ref = iv.exp(-alpha_ref / t)
ref_m = C0 / leading_gq * exp_ref
ref_mp = (C1 / leading_gq * t**-2 * exp_ref
          + (d2 / 4) * t**-2 * ref_m)
assert_lt(ref_m, "1e-120")
assert_lt(ref_mp, "1e-110")

# m_X(t) in f_X(t)=K_X g_q(t) m_X(t).
ct_factor = iv.exp(I(16) * t)
m_upper = ct_factor * (1 + delta_main) + ref_m
m_lower = 1 - delta_main - ref_m
mprime_upper = ct_factor * (I(16) * (1 + delta_main) + delta_main_p) + ref_mp
assert lower(m_lower) > I("0.997")
assert_lt(m_upper - 1, "0.003")
assert_lt(mprime_upper, "23")

# F_X(t)=K_X b_d(t) mbar(t), with b_d'=g_q and mbar the g_q-weighted
# average of m_X. The log-convex endpoint kernel gives E[t-S] <= b_d/g_q.
M1 = I(23) * 4 / (d2 - 2 * t) / I("0.997")
assert_lt(M1, "920")
r_h_upper = 1 + M1 * t**2
assert_lt(r_h_upper, "1.001")
e_score = I(23) / I("0.997")
assert_lt(e_score, "23.1")
aX = d2 / 4
qg_lower = aX / t**2 - I("2.5") / t - 2 / (d2 - 2 * t)
assert lower(qg_lower) > 0
# h0-q0 <= 2.002/t for 0<t<=1e-4.
assert lower(I("0.002") / t - 2 / (d2 - 2 * t)) > 0

A_relative_error = (t / d2
                    + I("1.001") * M1 * t**2
                    + I("0.5") * I("1.001") * aX * M1 * t
                    + I("0.5") * I("1.001") * e_score * t)
assert_lt(A_relative_error, "0.0034")
assert lower(1 - A_relative_error) > I("0.995")
assert_lt(1 + A_relative_error, "1.005")

# C_Z(v)=-(log f_Z)''; use the existing certified Z reflection bounds.
dz = I(2) / 11
dz2 = dz**2
vmax = I("0.6") * t
C_relative_error = I("3.4") * vmax / dz2 + I(96822) * vmax**3 / dz2
assert_lt(C_relative_error, "0.007")
assert lower(1 - C_relative_error) > I("0.99")

# Conditional law concentration on x=u/t in [2/5,9/10].
a = I(49) / 1936
b = I(1) / 121
phi_star = I(1) / 16
phi_left = a / (I(2) / 5) + b / (I(3) / 5)
gap_left = phi_left - phi_star
gap_right = a + 10 * b - phi_star
local_lower_coeff = I("6.7")
left_tail_ratio = (I("1.01") / I("0.99")
                   * I("2.8") / (local_lower_coeff * iv.sqrt(t))
                   * iv.exp(-gap_left / t))
right_tail_ratio = (I("1.01") / I("0.99")
                    * I("1.06") / (local_lower_coeff * iv.sqrt(10) * b)
                    * iv.sqrt(t) * iv.exp(-gap_right / t))
tail_ratio = left_tail_ratio + right_tail_ratio
assert_lt(tail_ratio, "3e-62")

# Harmonic-curvature lower bound on the central interval. The reciprocal
# denominator is convex, so its maximum on [2/5,9/10] is at an endpoint.
from fractions import Fraction as Q
dx2 = Q(49, 484)
dz2q = Q(4, 121)
eA = Q(995, 1000)
eC = Q(99, 100)
def H_at(x):
    den = Q(2) * x**3 / (eA * dx2) + Q(2) * (1-x)**3 / (eC * dz2q)
    return 1 / den
Hmin = min(H_at(Q(2,5)), H_at(Q(9,10)))
Amax = Q(1005,1000) * dx2 / 2
margin = Q(99,100) * Hmin - Amax
assert margin > Q(17,1000)

print("ROBIN_BRASCAMP_LIEB_SHORT_TIME_CERTIFICATE: PASS")
print("lambda_1 coarse interval: (5,6), D(sqrt(5))=", D5, "D(sqrt(6))=", D6)
print("independent transfer-matrix identity checks: q=1,3,10; relative error <1e-70")
print("partial-fraction bounds: |E|<6, |F|<9, |G|<8")
print("main inverse-Laplace correction: |delta|<0.0006, |delta'|<5.3")
print("reflection remainder: |m_ref|<1e-120, |m_ref'|<1e-110")
print("f_X factor: 0.997 < m_X < 1.003, |m_X'|<23")
print("reverse-hazard slope: 0.995 < A(t)/(d_X^2/(2t^3)) < 1.005")
print("A relative error upper:", mp.nstr(upper(A_relative_error), 12))
print("Z log-curvature: C(v) > 0.99*d_Z^2/(2v^3), v<=6e-5")
print("C relative error upper:", mp.nstr(upper(C_relative_error), 12))
print("conditional tail outside [0.4,0.9]:", mp.nstr(upper(tail_ratio), 12))
print("harmonic-curvature minimum on [0.4,0.9]:", Hmin)
print("A(t) upper coefficient:", Amax)
print("strict margin coefficient:", margin, float(margin))
print("strict margin decimal lower:", mp.nstr(mp.mpf(margin.numerator) / margin.denominator, 16))
print("conclusion: h_X'(t)-h_T'(t) > 0.017/t^3 for 0<t<=1e-4")
print("runtime:", platform.platform(), "Python", sys.version.split()[0], "mpmath", mp.__version__, "machine", platform.machine(), "cpu_count", __import__("os").cpu_count(), "processor", platform.processor() or "not exposed")
