"""Exact-interval coefficient and derivative bounds for the CDF optical main path.

The calculation excludes reflected optical paths. It bounds the rational
high-frequency transfer factor in the CDF normalization and its contribution
to the dimensionless logarithmic correction jets q_2,q_3,q_4.
"""
from fractions import Fraction as F
from decimal import Decimal, getcontext
from math import comb

getcontext().prec = 80


def I(a, b=None):
    a = F(a)
    b = a if b is None else F(b)
    return a, b


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def neg(x):
    return -x[1], -x[0]


def sub(x, y):
    return add(x, neg(y))


def mul(x, y):
    v = (x[0] * y[0], x[0] * y[1], x[1] * y[0], x[1] * y[1])
    return min(v), max(v)


def scale(x, c):
    return mul(x, I(c))


def absup(x):
    return max(abs(x[0]), abs(x[1]))


def powi(x, n):
    r = I(1)
    for _ in range(n):
        r = mul(r, x)
    return r


def padd(a, b):
    n = max(len(a), len(b))
    return [
        add(a[i] if i < len(a) else I(0),
            b[i] if i < len(b) else I(0))
        for i in range(n)
    ]


def pmul(a, b):
    out = [I(0) for _ in range(len(a) + len(b) - 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = add(out[i + j], mul(x, y))
    return out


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
        F(comb(k, j)) * falling(n, j)
        * rising(alpha, k - j) * F(1, 16) ** (k - j)
        * rising(F(n, 2), k - j)
        for j in range(min(k, n) + 1)
    )


def dec_frac(x):
    return Decimal(x.numerator) / Decimal(x.denominator)


def main():
    # Frozen outward intervals from certify_interpolation.py.
    ground = I("5.85153416378", "5.85153416390")
    root_b = I("4.57785945620680872", "4.57785945620680874")
    bcoef = mul(root_b, root_b)
    lcoef = I("14.2330872273", "14.2330872276")

    # CDF main-path factor:
    # R_X(h)=(1+GROUND*h^2)/[(1+4h/5)(1+B*h^2)]
    # R_Z(h)=[(1+4h/5)/(1+4h)] [(1+B*h^2)/(1+L*h^2)]
    # R_theta=R_X*R_Z^theta.
    order = 16
    log_coeff = [[I(0)] for _ in range(order + 1)]
    for n in range(1, order + 1):
        # Every order receives a contribution from the linear factors:
        # -log(1+4h/5) + theta*[log(1+4h/5)-log(1+4h)].
        lx = I(F((-1) ** n, n) * F(4, 5) ** n)
        lz = I(F((-1) ** n, n) * (F(4) ** n - F(4, 5) ** n))
        if n % 2 == 0:
            m = n // 2
            sign = 1 if m % 2 else -1
            lx = add(lx, scale(sub(powi(ground, m), powi(bcoef, m)), F(sign, m)))
            lz = add(lz, scale(sub(powi(bcoef, m), powi(lcoef, m)), F(sign, m)))
        log_coeff[n] = [lx, lz]

    # Exponentiate the theta-polynomial log series:
    # n*c_n = sum_{k=1}^n k*l_k*c_{n-k}.
    coeff = [[I(1)]]
    for n in range(1, order + 1):
        acc = [I(0)]
        for k in range(1, n + 1):
            term = pmul(log_coeff[k], coeff[n - k])
            term = [scale(v, k) for v in term]
            acc = padd(acc, term)
        coeff.append([scale(v, F(1, n)) for v in acc])

    c_bounds = {}
    for n in range(1, order + 1):
        power_coeff = coeff[n]
        degree = len(power_coeff) - 1
        bernstein = []
        for k in range(degree + 1):
            value = I(0)
            for j in range(k + 1):
                value = add(
                    value,
                    scale(power_coeff[j], F(comb(k, j), comb(degree, j))),
                )
            bernstein.append(value)
        c_bounds[n] = max(absup(v) for v in bernstein)

    # On |h|=1/8, the frozen parameter bounds give
    # |R_X|<1.804, |R_Z|<3.756, hence |R_theta|<9.
    # Cauchy's estimate therefore gives |c_n(theta)| <= 9*8^n.
    cauchy_M = F(9)
    print('corrected_c1_to_c16_bounds', [dec_frac(c_bounds[n]) for n in range(1, order + 1)])
    n0 = 32
    ratio_c = F(n0 + 1, n0 - 3) * F(n0 + 1, n0) ** 8
    ratio_tail = ratio_c / 8
    assert ratio_tail < F(1, 5)

    # r_n= L^{-1}[q^{-n-1} exp(-d q)] / F_0, with
    # t^k |r_n^(k)| <= (t/sqrt(beta))^n C_{n,k},
    # t/sqrt(beta)<=1/64 on u>=4.
    w = []
    for k in range(5):
        finite = sum(
            (dec_frac(c_bounds[n]) * dec_frac(F(1, 64) ** n * Cnk(n, k))
             for n in range(1, order + 1)),
            Decimal(0),
        )
        cauchy_17_31 = sum(
            (Decimal(9) * dec_frac(F(1, 8) ** n * Cnk(n, k))
             for n in range(17, 32)),
            Decimal(0),
        )
        first_32 = Decimal(9) * dec_frac(F(1, 8) ** 32 * Cnk(32, k))
        cauchy_32_plus = first_32 / (Decimal(1) - dec_frac(ratio_tail))
        total = finite + cauchy_17_31 + cauchy_32_plus
        w.append(total)
        print(f"W{k}_bound={total}")
        print(f"  finite_1_16={finite}")
        print(f"  cauchy_17_31={cauchy_17_31}")
        print(f"  cauchy_tail_32_plus={cauchy_32_plus}")

    w0, w1, w2, w3, w4 = w
    q2 = w2 / (1 - w0) + w1 * w1 / (1 - w0) ** 2
    q3 = (
        w3 / (1 - w0)
        + 3 * w1 * w2 / (1 - w0) ** 2
        + 2 * w1 ** 3 / (1 - w0) ** 3
    )
    q4 = (
        w4 / (1 - w0)
        + 4 * w1 * w3 / (1 - w0) ** 2
        + 3 * w2 * w2 / (1 - w0) ** 2
        + 12 * w1 * w1 * w2 / (1 - w0) ** 3
        + 6 * w1 ** 4 / (1 - w0) ** 4
    )
    perturb = (
        30 * q2 + 14 * q3 + 2 * q4
        + (q2 * q3 + q3 * q3 + q2 * q4) / 16
    )
    print("CAUCHY_COEFFICIENT_BOUND_M=9")
    print("CAUCHY_TAIL_RATIO_BOUND", dec_frac(ratio_tail))
    print("q2_bound", q2)
    print("q3_bound", q3)
    print("q4_bound", q4)
    print("MAINPATH_RELATIVE_K_PERTURBATION", perturb)
    assert w0 < 1
    assert perturb < 1


if __name__ == "__main__":
    main()
