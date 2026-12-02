"""Exact Gaussian polynomial and high-precision quadrature-budget check.

This is an algebra/error-budget check only; it does not execute Arb interval
integration or certify the full Robin elasticity sign.
"""
from decimal import Decimal, getcontext
from fractions import Fraction
from math import comb, factorial
from pathlib import Path
import hashlib
import platform
import sys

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
        0: {0: Fraction(1), -2: Fraction(-1, 2)},
        1: {0: Fraction(-5, 2), -2: Fraction(3, 4)},
        2: {2: Fraction(-2), 0: Fraction(39, 4), -2: Fraction(-15, 8)},
        3: {2: Fraction(21), 0: Fraction(-375, 8), -2: Fraction(105, 16)},
        4: {4: Fraction(12), 2: Fraction(-195), 0: Fraction(4305, 16), -2: Fraction(-945, 32)},
    }
    actual = {k: dict(gaussian_poly(2, k, 0)) for k in range(5)}
    assert actual == expected

    D = Decimal
    a = D(1) / D(3)
    step = D(28)
    cutoff = D(8)
    strip_norm = D(10) ** 4 * D(12) ** 11 * D(2) * (a * a + D(121) / D(576)).exp()
    # math.pi is a downward-rounded lower bound, so the alias denominator is
    # underestimated and the resulting alias bound is conservative.
    pi_lower = D("3.141592653589793")
    alias = D(2) * strip_norm / ((D(2) * pi_lower * a * step).exp() - D(1))
    tail = (D(2) * D(10) ** 4 * D(12) ** 11
            * (-cutoff * cutoff + D(11) * cutoff / D(12)).exp()
            / (D(2) * cutoff - D(11) / D(12)))
    total = alias + tail
    assert total < D("1.7e-9")

    lines = ["ROBIN_ELASTICITY_FOURTH_MOMENT_CHECK: PASS"]
    for k in range(5):
        terms = ", ".join(f"u^{p}:{c}" for p, c in actual[k].items())
        lines.append(f"P_2_{k}: {terms}")
    lines.extend([
        "STEP: 1/28; CUTOFF: 8; strip_half_width: 1/3",
        "alias_exponent_maximum: 121/576",
        f"alias_bound_decimal: {alias}",
        f"tail_bound_decimal: {tail}",
        f"total_bound_decimal: {total}",
        "acceptance: total compact-region fourth-moment quadrature majorant < 1.7e-9",
        "scope: symbolic Gaussian moments and compact-region quadrature budget only; no Arb run and no K_theta sign certificate",
    ])
    output = "\n".join(lines) + "\n"
    Path("robin_elasticity_fourth_moment_check_output.txt").write_text(output)
    print(output, end="")
    print("python:", sys.version.split()[0])
    print("platform:", platform.platform())
    print("machine:", platform.machine())
    print("cpu_count:", __import__("os").cpu_count())
    print("source_sha256:", hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    print("output_sha256:", hashlib.sha256(Path("robin_elasticity_fourth_moment_check_output.txt").read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
