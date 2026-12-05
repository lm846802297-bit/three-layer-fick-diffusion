"""Exact CDF Gaussian moments and fourth-order quadrature-budget check.

This checks the power-zero CDF contour normalization used by
certify_first_edge_continuation.py. It does not run Arb interval integration.
"""
from decimal import Decimal, getcontext
from fractions import Fraction
from math import comb, factorial
from pathlib import Path
import hashlib
import platform
import sys
import os

getcontext().prec = 80


def gaussian_poly(power: int, order: int, parameter: int = 0):
    coeff = {}
    for i in range(power + 1):
        for j in range(order + 1):
            n = i + order + j + parameter
            if n % 2:
                continue
            k = n // 2
            factor = Fraction((-1) ** k * factorial(2 * k), 4 ** k * factorial(k))
            factor *= comb(power, i) * comb(order, j) * 2 ** (order - j) * (-2) ** parameter
            exponent = order - j - i + parameter
            coeff[exponent] = coeff.get(exponent, Fraction(0)) + factor
    return sorted((p, c) for p, c in coeff.items() if c)


def main():
    expected = {
        0: {0: Fraction(1)},
        1: {0: Fraction(-1, 2)},
        2: {0: Fraction(3, 4), 2: Fraction(-2)},
        3: {0: Fraction(-15, 8), 2: Fraction(9)},
        4: {0: Fraction(105, 16), 2: Fraction(-45), 4: Fraction(12)},
    }
    actual = {k: dict(gaussian_poly(0, k, 0)) for k in range(5)}
    assert actual == expected

    D = Decimal
    a = D(1) / D(3)
    step = D(32)
    cutoff = D(8)
    pi_lower = D("3.141592653589793")
    strip_norm = D(2) * D(10) ** 4 * D(20) ** 10 * (a * a + D(1) / D(16)).exp()
    alias = D(2) * strip_norm / ((D(2) * pi_lower * a * step).exp() - D(1))
    tail = (
        D(2) * D(10) ** 4 * D(20) ** 10
        * (-cutoff * cutoff + D(4)).exp()
        / (D(16) - D(1) / D(2))
    )
    total = alias + tail
    assert total < D("1.3e-10")

    lines = ["ROBIN_CDF_FOURTH_MOMENT_CHECK: PASS"]
    for k in range(5):
        terms = ", ".join(f"u^{p}:{c}" for p, c in actual[k].items())
        lines.append(f"P_0_{k}: {terms}")
    lines.extend([
        "STEP: 1/32; CUTOFF: 8; strip_half_width: 1/3",
        "base CDF majorant: 2e4*20^8",
        "fourth centered multiplier: <=(20+|Re y|)^2",
        "fourth polynomial degree: 10",
        "alias exponent maximum: 1/16",
        f"alias_bound_decimal: {alias}",
        f"tail_bound_decimal: {tail}",
        f"total_bound_decimal: {total}",
        "accepted outward radius: 1.3e-10",
        "scope: CDF Gaussian moments and compact-band quadrature budget only; no Arb run and no K_theta sign certificate",
    ])
    output = "\n".join(lines) + "\n"
    Path("robin_elasticity_fourth_moment_check_output.txt").write_text(output)
    print(output, end="")
    print("python:", sys.version.split()[0])
    print("platform:", platform.platform())
    print("machine:", platform.machine())
    print("cpu_count:", os.cpu_count())
    print("source_sha256:", hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    print("output_sha256:", hashlib.sha256(Path("robin_elasticity_fourth_moment_check_output.txt").read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
