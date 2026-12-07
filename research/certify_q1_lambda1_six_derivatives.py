#!/usr/bin/env python3
"""Uniform first-eigenvalue gradient enclosure on the continuous Q1 box."""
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
k = I([
    '2.41899445129658275229454493034450905198',
    '2.41899445478397044051130109602799331340'])

def outdec(x, rounding, places=38):
    with localcontext() as ctx:
        ctx.prec = 90
        quantum = Decimal(1).scaleb(-places)
        return format(Decimal(str(mp.mpf(x))).quantize(quantum, rounding=rounding), 'f')

def mm(A, B):
    return [[sum(A[i][q] * B[q][j] for q in range(2))
             for j in range(2)] for i in range(2)]

def madd(A, B):
    return [[A[i][j] + B[i][j] for j in range(2)]
            for i in range(2)]

def mneg(A):
    return [[-A[i][j] for j in range(2)] for i in range(2)]

def mat_and_derivatives(k, h, D):
    sd = iv.sqrt(D)
    q = k * h / sd
    s, c = iv.sin(q), iv.cos(q)
    T = [[c, s / (sd * k)], [-sd * k * s, c]]
    Tk = [[-s * h / sd, (c * h / sd * k - s) / (sd * k * k)],
          [-sd * (s + k * c * h / sd), -s * h / sd]]
    Th = [[-s * k / sd, c / D], [-k * k * c, -s * k / sd]]
    TD = [[-s * q / (2 * D), -(s + q * c) / (2 * D * sd * k)],
          [-k * (s - q * c) / (2 * sd), -s * q / (2 * D)]]
    return T, Tk, Th, TD

T1, K1, H1, E1 = mat_and_derivatives(k, h1, D1)
T2, K2, H2, E2 = mat_and_derivatives(k, h2, D2)
T3, K3, H3, E3 = mat_and_derivatives(k, h3, D3)
A = mm(T2, T1)
Ak = madd(mm(K2, T1), mm(T2, K1))
M = mm(T3, A)
Mk = madd(mm(K3, A), mm(T3, Ak))
vL = [I(1), kL]
rowR = [kR, I(1)]

def matvec(X, v):
    return [sum(X[i][q] * v[q] for q in range(2)) for i in range(2)]

def rowmat(r, X):
    return [sum(r[q] * X[q][j] for q in range(2)) for j in range(2)]

Mv = matvec(M, vL)
Mkv = matvec(Mk, vL)
F = rowR[0] * Mv[0] + Mv[1]
Fk = rowR[0] * Mkv[0] + Mkv[1]

Md1 = mm(T3, mm(T2, E1))
Md2 = mm(T3, mm(E2, T1))
Md3 = mm(E3, A)
Mz = mm(T3, madd(mneg(mm(H2, T1)), mm(T2, H1)))
Ftheta = {}
for name, Mp in [('D1', Md1), ('D2', Md2), ('D3', Md3), ('z', Mz)]:
    v = matvec(Mp, vL)
    Ftheta[name] = rowR[0] * v[0] + v[1]
Ftheta['kappa_L'] = rowmat(rowR, M)[1]
Ftheta['kappa_R'] = Mv[0]

dlambda = {name: -2 * k * fp / Fk for name, fp in Ftheta.items()}
assert Fk.b < 0
assert all(v.a > 0 for v in dlambda.values())

def state(k, h, D, y, p):
    sd = iv.sqrt(D)
    q = k * h / sd
    ss, cc = iv.sin(q), iv.cos(q)
    return y * cc + p / (sd * k) * ss, -sd * k * y * ss + p * cc

def norm_layer(k, h, D, y, p):
    sd = iv.sqrt(D)
    alpha = k / sd
    q = alpha * h
    b = p / (sd * k)
    return (y * y * (h / 2 + iv.sin(2 * q) / (4 * alpha))
            + b * b * (h / 2 - iv.sin(2 * q) / (4 * alpha))
            + y * b * iv.sin(q) ** 2 / alpha)

y1, p1 = state(k, h1, D1, I(1), kL)
y2, p2 = state(k, h2, D2, y1, p1)
Ntotal = (norm_layer(k, h1, D1, I(1), kL)
          + norm_layer(k, h2, D2, y1, p1)
          + norm_layer(k, h3, D3, y2, p2))
Jphi = p1 / iv.sqrt(Ntotal)
dlambda_z_shape = (1 / D2 - 1 / D1) * Jphi ** 2
intersection = [max(dlambda['z'].a, dlambda_z_shape.a),
                min(dlambda['z'].b, dlambda_z_shape.b)]
assert intersection[0] <= intersection[1]

out = {
    'artifact': 'Q1 continuous-box first-eigenvalue six-coordinate gradient enclosure',
    'arithmetic': 'mpmath.iv outward interval arithmetic',
    'precision_decimal_digits': iv.dps,
    'root_interval': [
        '2.41899445129658275229454493034450905198',
        '2.41899445478397044051130109602799331340'],
    'F_k_interval': [outdec(Fk.a, ROUND_FLOOR), outdec(Fk.b, ROUND_CEILING)],
    'F_parameter_intervals': {
        name: [outdec(fp.a, ROUND_FLOOR), outdec(fp.b, ROUND_CEILING)]
        for name, fp in Ftheta.items()},
    'lambda1_gradient_intervals': {
        name: [outdec(value.a, ROUND_FLOOR), outdec(value.b, ROUND_CEILING)]
        for name, value in dlambda.items()},
    'all_six_derivatives_strictly_positive': True,
    'interface_shape_independent_check': {
        'normalized_flux_interval': [outdec(Jphi.a, ROUND_FLOOR), outdec(Jphi.b, ROUND_CEILING)],
        'shape_formula_interval': [outdec(dlambda_z_shape.a, ROUND_FLOOR), outdec(dlambda_z_shape.b, ROUND_CEILING)],
        'implicit_transfer_derivative_interval': [outdec(dlambda['z'].a, ROUND_FLOOR), outdec(dlambda['z'].b, ROUND_CEILING)],
        'intersection': [outdec(intersection[0], ROUND_FLOOR), outdec(intersection[1], ROUND_CEILING)],
        'formula': 'partial_z lambda_1=(1/D2-1/D1)*J_phi1(z)^2'
    },
    'scope': 'First-eigenvalue gradient only; no modal-amplitude derivatives, full response jets, curvature, or crossing-count certification.',
    'runtime': {'python': sys.version.split()[0], 'mpmath': mp.__version__,
                'platform': platform.platform(), 'execution': 'ChatGPT Linux container'}
}
print(json.dumps(out, indent=2))
