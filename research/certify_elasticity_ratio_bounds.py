"""Arb certificate for two-sided elasticity bounds on the theorem time wedge.

The sufficient one-crossing criterion is 2.9 <= e_theta(t) <= 3.2,
where e = t*(-A'/A) = kappa3/(-kappa2). This driver covers
0 < t <= 0.025 and u <= 4; the u >= 4 optical tail is certified separately.
Run from research/ with python-flint 0.9.0:
    python certify_elasticity_ratio_bounds.py --workers 4
"""
from fractions import Fraction
from concurrent.futures import ProcessPoolExecutor
import argparse
import os
import certify_interpolation as base

STEP = 32
CUTOFF = 8
ERROR_BOUND = base.dec("0.00000000013")
ERROR = base.arb(0, ERROR_BOUND)
E_MIN = base.dec("2.9")
E_MAX = base.dec("3.2")
T_MAX = base.dec("0.025")
POLY_CDF = {k: base.gaussian_poly(0, k, 0) for k in range(4)}
NODES3 = [
    (base.rat(j, STEP),
     (-(base.rat(j, STEP) ** 2)).exp() * (1 if j == 0 else 2)
     / (base.arb.pi().sqrt() * STEP))
    for j in range(STEP * CUTOFF + 1)
]

def cdf_factor(theta, p, beta, decay):
    lz, inv_q, inv_q2, n1, v2, ve3 = base.levy_log(p, beta, decay)
    n_full = n1 * (1 + v2 / 3) * (
        1 - (base.rat(1, 3) + v2) / (1 + v2 / 3) * ve3
    )
    x_factor = (
        (1 + base.GROUND * inv_q2) * (1 + ve3)
        / ((1 + base.rat(4, 5) * inv_q) * (1 + base.B * inv_q2) * n_full)
    )
    return (theta * lz).exp() * x_factor

def moment_error_bound():
    a, pi = base.rat(1, 3), base.arb.pi()
    strip_norm = 2 * 10**4 * 20**10 * (a * a + base.rat(1, 16)).exp()
    alias = 2 * strip_norm / ((2 * pi * a * STEP).exp() - 1)
    tail = (
        2 * 10**4 * 20**10 * (-64 + base.rat(4)).exp()
        / (16 - base.rat(1, 2))
    )
    total = alias + tail
    assert total < ERROR_BOUND, total
    return total

def cdf_moments(theta, u):
    dtheta = base.DX + theta * base.DELTA
    speed = dtheta / (2 * u)
    decay = (u.lower() / speed.upper()).lower()
    J = [
        sum((coefficient * u**power for power, coefficient in POLY_CDF[k]), base.ZERO)
        for k in range(4)
    ]
    for y, weight in NODES3:
        p = base.acb(u, y)
        factor = cdf_factor(theta, p, speed, decay)
        increment = weight * (factor - 1)
        centered = base.acb(-y * y, 2 * u * y)
        for k in range(4):
            J[k] += increment.real
            increment *= centered
    return [value + ERROR for value in J]

def elasticity_ratio(theta, u):
    J = cdf_moments(theta, u)
    if not J[0] > 0:
        return None
    m = [value / J[0] for value in J]
    k2 = m[2] - m[1]**2
    k3 = m[3] - 3 * m[1] * m[2] + 2 * m[1]**3
    if not k2 < 0 or not k3 > 0:
        return None
    return k3 / (-k2), k2, k3

def as_arb(q):
    return base.rat(q.numerator, q.denominator)

def visit(theta_a, theta_b, u_a, u_b, depth=0, max_depth=28):
    theta = base.box(as_arb(theta_a), as_arb(theta_b))
    u = base.box(as_arb(u_a), as_arb(u_b))
    dtheta = base.DX + theta * base.DELTA
    u_required = dtheta / (2 * T_MAX.sqrt())
    if u.upper() < u_required.lower():
        return 0, None
    result = elasticity_ratio(theta, u)
    if result is not None:
        e = result[0]
        if e > E_MIN and e < E_MAX:
            margin = min((e.lower() - E_MIN).lower(), (E_MAX - e.upper()).lower())
            return 1, margin
        if e < E_MIN or e > E_MAX:
            if u.lower() >= u_required.upper():
                raise RuntimeError(
                    f"certified elasticity-ratio counterexample: theta=[{theta_a},{theta_b}], "
                    f"u=[{u_a},{u_b}], e={e}"
                )
    if depth >= max_depth:
        raise RuntimeError(
            f"unresolved Arb box: theta=[{theta_a},{theta_b}], u=[{u_a},{u_b}], "
            f"u_required={u_required}, depth={depth}, result={result}"
        )
    theta_width = float(theta_b - theta_a)
    u_relative_width = float((u_b - u_a) / ((u_a + u_b) / 2))
    if theta_width >= u_relative_width:
        mid = (theta_a + theta_b) / 2
        left = visit(theta_a, mid, u_a, u_b, depth + 1, max_depth)
        right = visit(mid, theta_b, u_a, u_b, depth + 1, max_depth)
    else:
        mid = (u_a + u_b) / 2
        left = visit(theta_a, theta_b, u_a, mid, depth + 1, max_depth)
        right = visit(theta_a, theta_b, mid, u_b, depth + 1, max_depth)
    margins = [value for value in (left[1], right[1]) if value is not None]
    return left[0] + right[0], min(margins) if margins else None

def worker(args):
    return visit(*args[:4], depth=0, max_depth=args[4])

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=min(4, os.cpu_count() or 1))
    parser.add_argument("--theta-pieces", type=int, default=32)
    parser.add_argument("--u-pieces", type=int, default=32)
    parser.add_argument("--max-depth", type=int, default=28)
    args = parser.parse_args()
    error = moment_error_bound()
    print("CDF_MOMENT_ERROR_BOUND", error)
    print("TARGET", "2.9 <= e_theta(t)=kappa3/(-kappa2) <= 3.2")
    print("WEDGE", "theta=[0,1]", "0<t<=0.025", "u>=d_theta/(2*sqrt(0.025))", "u<=4")
    tasks = []
    for i in range(args.theta_pieces):
        ta, tb = Fraction(i, args.theta_pieces), Fraction(i + 1, args.theta_pieces)
        for j in range(args.u_pieces):
            ua = Fraction(1, 1) + Fraction(3, 1) * Fraction(j, args.u_pieces)
            ub = Fraction(1, 1) + Fraction(3, 1) * Fraction(j + 1, args.u_pieces)
            tasks.append((ta, tb, ua, ub, args.max_depth))
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(worker, tasks))
    margins = [value[1] for value in results if value[1] is not None]
    print("PASS_ELASTICITY_RATIO_BOXES", sum(value[0] for value in results))
    print("MINIMUM_CERTIFIED_RATIO_MARGIN", min(margins))
    print("SCOPE: compact theorem wedge only; u>=4 optical tail is separate")

if __name__ == "__main__":
    main()
