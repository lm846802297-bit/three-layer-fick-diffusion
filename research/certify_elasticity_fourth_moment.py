"""Outward-Arb compact-region certificate for Robin increasing elasticity.

Run from research/ with python-flint 0.9.0:
    python certify_elasticity_fourth_moment.py --workers 4

This reuses certify_interpolation.py for the frozen transfer factors and
spectral intervals, but uses a separate 1/28 Gaussian grid and a fourth-moment
error radius. It certifies only the compact saddle band 0.65 <= u <= 4.
Optical and late-time tails remain separate obligations.
"""
from fractions import Fraction
from concurrent.futures import ProcessPoolExecutor
import argparse
import os

import certify_interpolation as base

STEP = 28
CUTOFF = 8
ERROR_BOUND = base.dec("0.0000000016")
ERROR = base.arb(0, ERROR_BOUND)

# Extend only the local polynomial table. The archived base module is not
# modified, preserving every previously recorded certificate.
base.POLYS[(2, 4, 0)] = base.gaussian_poly(2, 4, 0)

NODES4 = [
    (
        base.rat(j, STEP),
        (-(base.rat(j, STEP) ** 2)).exp()
        * (1 if j == 0 else 2)
        / (base.arb.pi().sqrt() * STEP),
    )
    for j in range(STEP * CUTOFF + 1)
]


def fourth_error_bound():
    a = base.rat(1, 3)
    pi = base.arb.pi()
    strip_norm = 10**4 * 12**11 * 2 * (a * a + base.rat(9, 64)).exp()
    alias = 2 * strip_norm / ((2 * pi * a * STEP).exp() - 1)
    tail = (
        2
        * 10**4
        * 12**11
        * base.arb(-64 + base.rat(22, 3)).exp()
        / (16 - base.rat(11, 12))
    )
    total = alias + tail
    assert total < ERROR_BOUND, total
    return total


def as_arb(q):
    return base.rat(q.numerator, q.denominator)


def fourth_moments(theta, u):
    """Return J_0,...,J_4 for the combined X+Z_theta CDF transform."""
    d = base.DX + theta * base.DELTA
    speed = d / (2 * u)
    decay = (u.lower() / speed.upper()).lower()
    J = [base.polynomial(2, k, 0, u) for k in range(5)]

    for y, weight in NODES4:
        p = base.acb(u, y)
        lz, h, h2, n1, v2, ve3 = base.levy_log(p, speed, decay)
        change = (theta * lz).expm1()

        ng = n1 * (1 + v2 / 3) * (
            1 - (base.rat(1, 3) + v2) / (1 + v2 / 3) * ve3
        )
        xlaw = (
            (1 + base.GROUND * h2)
            * (1 + base.C * h2)
            * (1 + ve3)
            / ((1 + base.rat(4, 5) * h) * (1 + base.B * h2) * ng)
        )
        change = (1 + change) * xlaw - 1

        gauss = weight * (p / u) ** 2
        jc = gauss * change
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
    # K_theta = A_theta^2 e_theta', and A_theta=-kappa_2.
    eprime = t * (k3 * k3 - k2 * k4) / (k2 * k2) - k3 / k2
    Kscaled = eprime
    if Kscaled > 0:
        return t, k2, eprime
    return None


def visit(theta_a, theta_b, u_a, u_b, depth=0, max_depth=28):
    theta = base.box(as_arb(theta_a), as_arb(theta_b))
    u = base.box(as_arb(u_a), as_arb(u_b))
    result = elasticity_box(theta, u)
    if result is not None:
        return 1, result[2].lower()

    if depth >= max_depth:
        raise RuntimeError(
            "unresolved Arb box: "
            f"theta=[{theta_a},{theta_b}], u=[{u_a},{u_b}], depth={depth}"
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
    return left[0] + right[0], min(left[1], right[1])


def worker(args):
    theta_a, theta_b, u_a, u_b, max_depth = args
    return visit(theta_a, theta_b, u_a, u_b, 0, max_depth)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=min(4, os.cpu_count() or 1))
    parser.add_argument("--theta-pieces", type=int, default=32)
    parser.add_argument("--u-pieces", type=int, default=32)
    parser.add_argument("--max-depth", type=int, default=28)
    args = parser.parse_args()

    total_error = fourth_error_bound()
    print("FOURTH_MOMENT_ERROR_BOUND", total_error)
    print("COMPACT_REGION", "theta=[0,1]", "u=[0.65,4]")

    tasks = []
    for i in range(args.theta_pieces):
        ta = Fraction(i, args.theta_pieces)
        tb = Fraction(i + 1, args.theta_pieces)
        for j in range(args.u_pieces):
            ua = Fraction(65, 100) + Fraction(335, 100) * Fraction(j, args.u_pieces)
            ub = Fraction(65, 100) + Fraction(335, 100) * Fraction(j + 1, args.u_pieces)
            tasks.append((ta, tb, ua, ub, args.max_depth))

    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(worker, tasks))

    cells = sum(v[0] for v in results)
    margin = min(v[1] for v in results)
    print("PASS_COMPACT_ELASTICITY_BOXES", cells)
    print("MINIMUM_CERTIFIED_EPRIME_LOWER", margin)
    print("SCOPE: compact saddle region only; optical and late-time tails are not certified here")


if __name__ == "__main__":
    main()
