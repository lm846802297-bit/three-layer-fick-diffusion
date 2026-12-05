"""Interval counterexample to global Robin increasing-elasticity positivity.

This is an independent mpmath.iv enclosure of the existing CDF power-zero
contour formula. It reuses the archived compact-band Gaussian error radius
1.3e-10 and tests two small boxes at theta close to one.
"""
from fractions import Fraction
from mpmath import iv
import platform
import sys

iv.dps = 60


def rat(n, d=1):
    if isinstance(n, Fraction):
        return iv.mpf(n.numerator) / n.denominator
    return iv.mpf(n) / d


def dec(value):
    q = Fraction(value)
    return rat(q.numerator, q.denominator)


def box(a, b):
    return iv.mpf([a, b])


ZERO = rat(0)
ONE = rat(1)
DX = rat(7, 22)
DELTA = rat(2, 11)
L = box(dec("14.2330872273"), dec("14.2330872276"))
B = box(dec("4.57785945620680872"), dec("4.57785945620680874")) ** 2
GROUND = box(dec("5.85153416378"), dec("5.85153416390"))
STEP = 32
CUTOFF = 8
ERROR_RADIUS = dec("0.00000000013")
ERROR = box(-ERROR_RADIUS, ERROR_RADIUS)

POLYS = {
    0: [(0, ONE)],
    1: [(0, rat(-1, 2))],
    2: [(0, rat(3, 4)), (2, rat(-2))],
    3: [(0, rat(-15, 8)), (2, rat(9))],
    4: [(0, rat(105, 16)), (2, rat(-45)), (4, rat(12))],
}
NODES = []
for j in range(STEP * CUTOFF + 1):
    y = rat(j, STEP)
    weight = iv.exp(-(y * y)) * (1 if j == 0 else 2) / (iv.sqrt(iv.pi) * STEP)
    NODES.append((y, weight))


def reflection(length, p, speed, real_decay):
    if not (speed > 0) or not (length * real_decay > 32):
        return iv.exp(-length * p / speed)
    eps = iv.exp(-length * real_decay).b
    return iv.mpc(box(-eps, eps), box(-eps, eps))


def levy_log(p, speed, decay):
    h = speed / p
    h2 = h * h
    w = (1 - rat(4, 5) * h) / (1 + rat(4, 5) * h)
    v = (1 - 4 * h) / (1 + 4 * h)
    e1 = reflection(rat(5, 33), p, speed, decay)
    e2 = reflection(rat(16, 33), p, speed, decay)
    e3 = reflection(ONE, p, speed, decay)
    x = w * e1
    n1 = 1 - rat(9, 11) * x
    v2 = (x - rat(9, 11)) / n1 * e2
    lz = iv.log(1 - rat(16, 5) * h / (1 + 4 * h))
    lz += iv.log(1 + (B - L) * h2 / (1 + L * h2))
    lz += iv.log(1 - rat(9, 11) * x) + iv.log(1 + v2) - iv.log(1 - v * e3)
    return lz, h, h2, n1, v2, v * e3


def cdf_factor(theta, p, beta, decay):
    lz, inv_q, inv_q2, n1, v2, ve3 = levy_log(p, beta, decay)
    n_full = n1 * (1 + v2 / 3) * (1 - (rat(1, 3) + v2) / (1 + v2 / 3) * ve3)
    x_factor = (1 + GROUND * inv_q2) * (1 + ve3) / (
        (1 + rat(4, 5) * inv_q) * (1 + B * inv_q2) * n_full
    )
    return iv.exp(theta * lz) * x_factor


def polynomial_cdf(k, u):
    return sum((coef * u**power for power, coef in POLYS[k]), ZERO)


def moments(theta, u):
    dtheta = DX + theta * DELTA
    speed = dtheta / (2 * u)
    decay = u.a / speed.b
    J = [polynomial_cdf(k, u) for k in range(5)]
    for y, weight in NODES:
        p = iv.mpc(u, y)
        factor = cdf_factor(theta, p, speed, decay)
        increment = weight * (factor - 1)
        centered = iv.mpc(-y * y, 2 * u * y)
        for k in range(5):
            J[k] += increment.real
            increment *= centered
    return [value + ERROR for value in J]


def evaluate(theta, u):
    J = moments(theta, u)
    if not (J[0] > 0):
        raise ArithmeticError("J0 positivity was not established")
    m = [value / J[0] for value in J]
    k2 = m[2] - m[1] ** 2
    k3 = m[3] - 3 * m[1] * m[2] + 2 * m[1] ** 3
    k4 = m[4] - 4 * m[1] * m[3] - 3 * m[2] ** 2 + 12 * m[1] ** 2 * m[2] - 6 * m[1] ** 4
    if not (k2 < 0):
        raise ArithmeticError("A_theta positivity was not established")
    t = ((DX + theta * DELTA) / (2 * u)) ** 2
    D = k3 * k3 - k2 * k4 - k2 * k3
    old_eprime = t * (k3 * k3 - k2 * k4) / (k2 * k2) - k3 / k2
    correct_eprime = D / (t * k2 * k2)
    K = D / (t ** 5)
    return J[0], k2, k3, k4, D, t, old_eprime, correct_eprime, K


def age_terms(theta, t):
    dtheta = DX + theta * DELTA
    u = dtheta / (2 * iv.sqrt(t))
    J = moments(theta, u)
    if not (J[0] > 0):
        raise ArithmeticError("J0 positivity was not established")
    m = [value / J[0] for value in J]
    k2 = m[2] - m[1] ** 2
    if not (k2 < 0):
        raise ArithmeticError("A_theta positivity was not established")
    # The transfer representation omits the common exp(c*t) factor.
    # Its contribution is an additive constant c to h and cancels in h(x)-h(t).
    h_reduced = (u * u + m[1]) / t
    A = -k2 / (t ** 2)
    return h_reduced, A


def main():
    cases = [
        ("NEGATIVE_K_BOX", "0.999999", "1", "0.799999", "0.800001", -1),
        ("POSITIVE_K_BOX", "0.999999", "1", "0.839999", "0.840001", 1),
    ]
    print("ROBIN_SCALED_CUMULANT_COUNTEREXAMPLE")
    print("mpmath", __import__("mpmath").__version__)
    print("interval_digits", iv.dps)
    print("quadrature_step", "1/32")
    print("quadrature_cutoff", "8")
    print("applied_outward_moment_radius", ERROR_RADIUS)
    print("platform", platform.platform())
    print("python", sys.version.split()[0])
    for name, ta, tb, ua, ub, expected in cases:
        theta = box(dec(ta), dec(tb))
        u = box(dec(ua), dec(ub))
        J0, k2, k3, k4, D, t, old, correct, K = evaluate(theta, u)
        if expected < 0:
            assert D < 0 and correct < 0 and K < 0
            assert old > 0, "The legacy formula should falsely accept this box"
        else:
            assert D > 0 and correct > 0 and K > 0
        print(name)
        print("theta", ta, tb)
        print("u", ua, ub)
        print("J0", J0)
        print("kappa2_scaled", k2)
        print("kappa3_scaled", k3)
        print("kappa4_scaled", k4)
        print("D_scaled", D)
        print("time", t)
        print("legacy_eprime", old)
        print("correct_eprime", correct)
        print("K", K)
    theta = ONE
    t = dec("0.14")
    ht, At = age_terms(theta, t)
    print("H_SIGN_BRACKET_AT_THETA_1_T_0.14")
    print("t", t, "h_reduced(t)", ht, "A(t)", At)
    h_signs = []
    for xs, expected in (("0.02", 1), ("0.04", -1), ("0.12", 1)):
        x = dec(xs)
        hx, Ax = age_terms(theta, x)
        bracket = (hx - ht) ** 2 + At - Ax
        if expected > 0:
            assert bracket > 0
        else:
            assert bracket < 0
        h_signs.append(expected)
        print("x", xs, "h_reduced(x)", hx, "A(x)", Ax, "H_bracket", bracket)
    assert h_signs == [1, -1, 1]
    print("STATUS: PASS - global K_theta>0 is false; H_theta,t also has a +,-,+ sign witness at t=0.14")


if __name__ == "__main__":
    main()
