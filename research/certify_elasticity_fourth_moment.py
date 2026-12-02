"""Fourth-CDF-moment Arb sign driver for Robin elasticity.

The normalized contour cumulants are scaled:
kappa_j = t**j * (log F)^(j), j=2,3,4. The correct sign numerator is
D = kappa_3**2 - kappa_2*kappa_4 - kappa_2*kappa_3, and
K_theta = D/t**5. A negative certified box is reported immediately.

The previous implementation used an unscaled-cumulant formula and could
falsely accept boxes. It is superseded by the corrected formula below.
The CDF power-zero normalization and compact saddle domain are unchanged.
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

POLY_CDF = {k: base.gaussian_poly(0, k, 0) for k in range(5)}
NODES4 = [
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


def fourth_error_bound():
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


def polynomial_cdf(k, u):
    return sum((coefficient * u**power for power, coefficient in POLY_CDF[k]), base.ZERO)


def fourth_moments(theta, u):
    dtheta = base.DX + theta * base.DELTA
    beta = dtheta / (2 * u)
    decay = (u.lower() / beta.upper()).lower()
    J = [polynomial_cdf(k, u) for k in range(5)]
    for y, weight in NODES4:
        p = base.acb(u, y)
        factor = cdf_factor(theta, p, beta, decay)
        jc = weight * (factor - 1)
        centered = base.acb(-y * y, 2 * u * y)
        for k in range(5):
            J[k] += jc.real
            jc *= centered
    return [v + ERROR for v in J]


def elasticity_box(theta, u):
    J = fourth_moments(theta, u)
    if not J[0] > 0:
        return None
    m = [v / J[0] for v in J]
    k2 = m[2] - m[1] ** 2
    k3 = m[3] - 3 * m[1] * m[2] + 2 * m[1] ** 3
    k4 = m[4] - 4 * m[1] * m[3] - 3 * m[2] ** 2 + 12 * m[1] ** 2 * m[2] - 6 * m[1] ** 4
    if not k2 < 0:
        return None
    t = ((base.DX + theta * base.DELTA) / (2 * u)) ** 2
    D = k3 * k3 - k2 * k4 - k2 * k3
    if D > 0 or D < 0:
        return t, k2, D
    return None


def as_arb(q):
    return base.rat(q.numerator, q.denominator)


T_MAX = base.dec("0.025")


def visit(theta_a, theta_b, u_a, u_b, depth=0, max_depth=28):
    theta = base.box(as_arb(theta_a), as_arb(theta_b))
    u = base.box(as_arb(u_a), as_arb(u_b))
    dtheta = base.DX + theta * base.DELTA
    u_required = dtheta / (2 * T_MAX.sqrt())
    # The theorem only needs e_theta'(x)>0 for 0<x<=0.025.
    # In saddle coordinates this is the wedge u>=d_theta/(2*sqrt(T_MAX)).
    if u.upper() < u_required.lower():
        return 0, None
    result = elasticity_box(theta, u)
    if result is not None:
        if result[2] > 0:
            return 1, result[2].lower()
        if result[2] < 0 and u.lower() >= u_required.upper():
            raise RuntimeError(
                f"certified negative K box inside theorem window: "
                f"theta=[{theta_a},{theta_b}], u=[{u_a},{u_b}], D={result[2]}"
            )
    if depth >= max_depth:
        raise RuntimeError(
            f"unresolved Arb box: theta=[{theta_a},{theta_b}], "
            f"u=[{u_a},{u_b}], required_u={u_required}, depth={depth}"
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
    accepted = [v for v in (left[1], right[1]) if v is not None]
    return left[0] + right[0], min(accepted) if accepted else None


def worker(args):
    return visit(*args[:4], depth=0, max_depth=args[4])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=min(4, os.cpu_count() or 1))
    parser.add_argument("--theta-pieces", type=int, default=32)
    parser.add_argument("--u-pieces", type=int, default=32)
    parser.add_argument("--max-depth", type=int, default=28)
    args = parser.parse_args()
    total_error = fourth_error_bound()
    print("FOURTH_CDF_MOMENT_ERROR_BOUND", total_error)
    print("THEOREM_WEDGE", "theta=[0,1]", "0<t<=0.025", "u>=d_theta/(2*sqrt(0.025))", "u<=4")
    tasks = []
    for i in range(args.theta_pieces):
        ta, tb = Fraction(i, args.theta_pieces), Fraction(i + 1, args.theta_pieces)
        for j in range(args.u_pieces):
            ua = Fraction(1, 1) + Fraction(3, 1) * Fraction(j, args.u_pieces)
            ub = Fraction(1, 1) + Fraction(3, 1) * Fraction(j + 1, args.u_pieces)
            tasks.append((ta, tb, ua, ub, args.max_depth))
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(worker, tasks))
    print("PASS_COMPACT_CDF_ELASTICITY_BOXES", sum(v[0] for v in results))
    minima = [v[1] for v in results if v[1] is not None]
    print("MINIMUM_CERTIFIED_SCALED_K_NUMERATOR_LOWER", min(minima))
    print("SCOPE: compact CDF saddle region only; optical and late-time tails not certified")


if __name__ == "__main__":
    main()
