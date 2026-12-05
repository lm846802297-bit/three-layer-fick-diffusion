"""Exact-rational grid enclosure for the first reflected CDF optical path.

The first reflection is the n1^(theta-1) term with path increment 5/33.
All theta boxes, path exponents, Gaussian inverse-Laplace derivative envelopes,
and the final maxima are enclosed with exact Fraction arithmetic.
"""
from fractions import Fraction as F
from decimal import Decimal, getcontext
from math import comb, factorial

getcontext().prec = 80


def rising(x, m):
    v = F(1)
    for j in range(m):
        v *= x + j
    return v


def falling(x, m):
    v = F(1)
    for j in range(m):
        v *= x - j
    return v


def Cnk(n, k):
    alpha = F(n + 1, 2)
    return sum(
        F(comb(k, j)) * falling(n, j) * rising(alpha, k - j)
        * F(1, 16) ** (k - j) * rising(F(n, 2), k - j)
        for j in range(min(k, n) + 1)
    )


def dec(x):
    return Decimal(x.numerator) / Decimal(x.denominator)


def P(k, z):
    if k == 0:
        return F(1)
    if k == 1:
        return z
    if k == 2:
        return z * z - 2 * z
    if k == 3:
        return z**3 - 6 * z * z + 6 * z
    return z**4 - 12 * z**3 + 36 * z * z - 24 * z


def main():
    # w(h)=(1-4h/5)/(1+4h/5), so |w_n|=2*(4/5)^n for n>=1.
    n0 = 32
    ratio_c = (
        F(n0 + 1, n0 - 3)
        * F(n0 + 2, n0 + 1) ** 4
        * F(n0 + 1, n0) ** 4
    )
    ratio_tail = F(4, 5) * F(1, 64) * ratio_c
    assert ratio_tail < F(1, 5)

    # Uniform derivative bounds for the shifted-distance rational factor
    # Wtilde(t)=sum_n w_n r_n(t), where t/sqrt(beta_shift)<=1/64.
    wtilde = []
    for k in range(5):
        finite = sum(
            (2 * F(4, 5) ** n * F(1, 64) ** n * Cnk(n, k)
             for n in range(1, 32)),
            F(0),
        )
        first32 = 2 * F(4, 5) ** 32 * F(1, 64) ** 32 * Cnk(32, k)
        tail = first32 / (1 - ratio_tail)
        total = (F(1) + finite + tail) if k == 0 else finite + tail
        wtilde.append(total)

    # For d_theta=7/22+2theta/11 and L=5/33, the shifted path exponent is
    # z(theta,u)=u^2*(2L/d_theta+(L/d_theta)^2). It decreases with theta
    # and increases with u, so u=4 is the worst endpoint.
    L = F(5, 33)
    d0 = F(7, 22)
    delta = F(2, 11)
    u2 = F(16)
    coefficient = F(9, 11)
    boxes = 10000
    maxima = [F(0) for _ in range(5)]
    argmax = [None for _ in range(5)]

    for i in range(boxes):
        theta_a = F(i, boxes)
        theta_b = F(i + 1, boxes)
        d_a = d0 + delta * theta_a
        d_b = d0 + delta * theta_b
        z_lower = u2 * (2 * L / d_b + (L / d_b) ** 2)
        z_upper = u2 * (2 * L / d_a + (L / d_a) ** 2)

        # Since exp(z)>=sum_{n=0}^{40}z^n/n!, this is a rational
        # outward upper bound for exp(-z_lower).
        exp_series = sum(
            (z_lower**n / F(factorial(n)) for n in range(41)),
            F(0),
        )
        exp_upper = 1 / exp_series

        for k in range(5):
            product_bound = sum(
                (
                    F(comb(k, j))
                    * abs(P(k - j, z_upper))
                    * wtilde[j]
                    for j in range(k + 1)
                ),
                F(0),
            )
            bound = coefficient * (1 - theta_a) * exp_upper * product_bound
            if bound > maxima[k]:
                maxima[k] = bound
                argmax[k] = (theta_a, theta_b, z_lower, z_upper)

    # Convert first-reflection W jets into log(1+W) jets.
    w0, w1, w2, w3, w4 = maxima
    q2_ref = w2 / (1 - w0) + w1 * w1 / (1 - w0) ** 2
    q3_ref = (
        w3 / (1 - w0)
        + 3 * w1 * w2 / (1 - w0) ** 2
        + 2 * w1**3 / (1 - w0) ** 3
    )
    q4_ref = (
        w4 / (1 - w0)
        + 4 * w1 * w3 / (1 - w0) ** 2
        + 3 * w2**2 / (1 - w0) ** 2
        + 12 * w1**2 * w2 / (1 - w0) ** 3
        + 6 * w1**4 / (1 - w0) ** 4
    )

    # Outward-rounded main-path bounds from the companion certificate.
    q2_main, q3_main, q4_main = F(21131, 10**6), F(10882, 10**6), F(9737, 10**6)
    q2, q3, q4 = q2_main + q2_ref, q3_main + q3_ref, q4_main + q4_ref
    combined = 30 * q2 + 14 * q3 + 2 * q4 + (q2 * q3 + q3**2 + q2 * q4) / 16

    print("FIRST_REFLECTION_EXACT_RATIONAL_ENCLOSURE: PASS")
    print("theta_boxes", boxes)
    print("wtilde_derivative_bounds")
    for k, value in enumerate(wtilde):
        print(k, dec(value))
    print("first_reflection_W_derivative_bounds")
    for k, value in enumerate(maxima):
        print(k, dec(value), "arg", argmax[k])
    print("first_reflection_log_jets")
    print("q2_ref", dec(q2_ref))
    print("q3_ref", dec(q3_ref))
    print("q4_ref", dec(q4_ref))
    print("main_plus_first_reflection_total")
    print("q2_total", dec(q2))
    print("q3_total", dec(q3))
    print("q4_total", dec(q4))
    print("relative_K_perturbation_upper", dec(combined))
    assert combined < 1


if __name__ == "__main__":
    main()
