#!/usr/bin/env python3
"""Uniform interval enclosure of the first eigenvalue over Q1.

The six physical parameters are enclosed using the exact Q1 normal-chart
box. mpmath.iv evaluates the transfer residual and its k derivative.
Uniform endpoint signs and F_k<0 give one root for every parameter vector.
A mean-value interval-Newton map then tightens the common root enclosure.
"""
import json
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
import mpmath as mp
import platform
import sys

iv = mp.iv
iv.dps = 60
mp.mp.dps = 80
I = iv.mpf
rel = I(['-1e-10', '1e-10'])
D1 = I(25) * (1 + rel)
D2 = I('0.25') * (1 + rel)
D3 = I(1) * (1 + rel)
z = I(25) / 66 * (1 + rel)
h1, h2, h3 = z, I('0.5') - z, I('0.5')
kL = I(4) * (1 + rel)
kR = I(['3.9999999931', '4.0000000069'])

def mm(A, B):
    return [[sum(A[i][q] * B[q][j] for q in range(2))
             for j in range(2)] for i in range(2)]

def madd(A, B):
    return [[A[i][j] + B[i][j] for j in range(2)]
            for i in range(2)]

def layer(k, h, D):
    sd = iv.sqrt(D)
    q = k * h / sd
    s, c = iv.sin(q), iv.cos(q)
    qk = h / sd
    T = [[c, s / (sd * k)], [-sd * k * s, c]]
    Tk = [[-s * qk, (c * qk * k - s) / (sd * k * k)],
          [-sd * (s + k * c * qk), -s * qk]]
    return T, Tk

def residual_and_derivative(k):
    T1, K1 = layer(k, h1, D1)
    T2, K2 = layer(k, h2, D2)
    T3, K3 = layer(k, h3, D3)
    A = mm(T2, T1)
    Ak = madd(mm(K2, T1), mm(T2, K1))
    M = mm(T3, A)
    Mk = madd(mm(K3, A), mm(T3, Ak))
    y = M[0][0] + M[0][1] * kL
    p = M[1][0] + M[1][1] * kL
    f = kR * y + p
    yk = Mk[0][0] + Mk[0][1] * kL
    pk = Mk[1][0] + Mk[1][1] * kL
    fk = kR * yk + pk
    return f, fk

def outward_decimal(x, rounding, places=38):
    with localcontext() as ctx:
        ctx.prec = 90
        quantum = Decimal(1).scaleb(-places)
        return format(Decimal(str(mp.mpf(x))).quantize(quantum, rounding=rounding), 'f')

left, right = I('2.4189'), I('2.4191')
fleft, _ = residual_and_derivative(left)
fright, _ = residual_and_derivative(right)
_, fprime_bracket = residual_and_derivative(I(['2.4189', '2.4191']))
assert fleft.a > 0, fleft
assert fright.b < 0, fright
assert fprime_bracket.b < 0, fprime_bracket

k0 = I('2.41899445')
f0, _ = residual_and_derivative(k0)
root = k0 - f0 / fprime_bracket
assert root.a > left.a and root.b < right.b

refinements = []
for n in range(6):
    center = (root.a + root.b) / 2
    fc, _ = residual_and_derivative(center)
    _, fp = residual_and_derivative(root)
    image = center - fc / fp
    new_lo = max(root.a, image.a)
    new_hi = min(root.b, image.b)
    assert new_lo <= new_hi
    root = I([new_lo, new_hi])
    refinements.append({
        'iteration': n + 1,
        'k_lower': mp.nstr(root.a, 55),
        'k_upper': mp.nstr(root.b, 55),
        'width': mp.nstr(root.delta, 12),
        'derivative_upper': mp.nstr(fp.b, 20)
    })

# Sturm oscillation: certify that the enclosed root is the principal eigenvalue.
def state(k, h, D, y, p):
    sd = iv.sqrt(D)
    q = k * h / sd
    ss, cc = iv.sin(q), iv.cos(q)
    return y * cc + p / (sd * k) * ss, -sd * k * y * ss + p * cc

y1, p1 = state(root, h1, D1, I(1), kL)
y2, p2 = state(root, h2, D2, y1, p1)
qmax = [root * h1 / iv.sqrt(D1),
        root * h2 / iv.sqrt(D2),
        root * h3 / iv.sqrt(D3)]
assert all(q.b < (iv.pi / 2).a for q in qmax)
assert y1.a > 0 and p1.a > 0 and y2.a > 0 and p2.a > 0

def norm_layer(k, h, D, y, p):
    sd = iv.sqrt(D)
    alpha = k / sd
    q = alpha * h
    b = p / (sd * k)
    return (y * y * (h / 2 + iv.sin(2 * q) / (4 * alpha))
            + b * b * (h / 2 - iv.sin(2 * q) / (4 * alpha))
            + y * b * iv.sin(q) ** 2 / alpha)

N1 = norm_layer(root, h1, D1, I(1), kL)
N2 = norm_layer(root, h2, D2, y1, p1)
N3 = norm_layer(root, h3, D3, y2, p2)
Ntotal = N1 + N2 + N3
J_normalized = p1 / iv.sqrt(Ntotal)
dlambda_dz = (1 / D2 - 1 / D1) * p1 * p1 / Ntotal

lam = root ** 2
out = {
    'artifact': 'Q1 continuous-box first-eigenvalue interval certificate',
    'arithmetic': 'mpmath.iv outward interval arithmetic',
    'interval_precision_decimal_digits': iv.dps,
    'parameter_box': {
        'D1': ['25*(1-1e-10)', '25*(1+1e-10)'],
        'D2': ['0.25*(1-1e-10)', '0.25*(1+1e-10)'],
        'D3': ['1-1e-10', '1+1e-10'],
        'z': ['(25/66)*(1-1e-10)', '(25/66)*(1+1e-10)'],
        'kappa_L': ['4*(1-1e-10)', '4*(1+1e-10)'],
        'kappa_R': ['3.9999999931', '4.0000000069']
    },
    'uniform_root_bracket': ['2.4189', '2.4191'],
    'uniform_residual_signs': {
        'F_left_lower': mp.nstr(fleft.a, 35),
        'F_right_upper': mp.nstr(fright.b, 35)
    },
    'uniform_derivative_interval_on_initial_bracket': [
        mp.nstr(fprime_bracket.a, 35), mp.nstr(fprime_bracket.b, 35)],
    'interval_newton_refinements': refinements,
    'k1_interval_outward_decimal': [
        outward_decimal(root.a, ROUND_FLOOR),
        outward_decimal(root.b, ROUND_CEILING)],
    'lambda1_interval_outward_decimal': [
        outward_decimal(lam.a, ROUND_FLOOR),
        outward_decimal(lam.b, ROUND_CEILING)],
    'principal_eigenfunction_norm': {
        'N1': [mp.nstr(N1.a, 35), mp.nstr(N1.b, 35)],
        'N2': [mp.nstr(N2.a, 35), mp.nstr(N2.b, 35)],
        'N3': [mp.nstr(N3.a, 35), mp.nstr(N3.b, 35)],
        'Ntotal': [mp.nstr(Ntotal.a, 35), mp.nstr(Ntotal.b, 35)]
    },
    'principal_eigenvalue_z_sensitivity': {
        'normalized_interface_flux': [outward_decimal(J_normalized.a, ROUND_FLOOR), outward_decimal(J_normalized.b, ROUND_CEILING)],
        'd_lambda1_dz': [outward_decimal(dlambda_dz.a, ROUND_FLOOR), outward_decimal(dlambda_dz.b, ROUND_CEILING)],
        'formula': '(1/D2-1/D1)*J_phi1(z)^2'
    },
    'principal_eigenfunction_positivity': {
        'phase_upper_bounds': [outward_decimal(q.b, ROUND_CEILING) for q in qmax],
        'interface_state_at_z': {
            'u_lower': outward_decimal(y1.a, ROUND_FLOOR),
            'p_lower': outward_decimal(p1.a, ROUND_FLOOR)},
        'state_at_half': {
            'u_lower': outward_decimal(y2.a, ROUND_FLOOR),
            'p_lower': outward_decimal(p2.a, ROUND_FLOOR)},
        'criterion': 'All three layer phase intervals lie in [0,pi/2), and incoming u,p are positive at each layer start. The eigenfunction is strictly positive on [0,1], so Sturm oscillation identifies this root as the principal eigenvalue.'
    },
    'root_width': mp.nstr(root.delta, 15),
    'lambda_width': mp.nstr(lam.delta, 15),
    'proof_logic': [
        'F(left,Q)>0 and F(right,Q)<0 give a root for every parameter vector.',
        'F_k([left,right],Q)<0 gives uniqueness and a common initial bracket.',
        'The mean-value theorem and interval evaluation of F(c,Q)/F_k(root_box,Q) enclose every root.',
        'Strict positivity of the corresponding eigenfunction identifies the root as lambda_1.'
    ],
    'scope': 'Continuous Q1 enclosure of the principal eigenvalue only. Does not certify response jets, curvature, or crossing count.',
    'runtime': {
        'python': sys.version.split()[0],
        'mpmath': mp.__version__,
        'platform': platform.platform(),
        'execution': 'ChatGPT Linux container'
    }
}
print(json.dumps(out, indent=2))
