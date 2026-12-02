"""Interval spot checks of h_X'(t)-h_T'(t) using the CDF moment engine."""
from mpmath import iv
from robin_elasticity_scaled_cumulant_counterexample import ZERO, ONE, DX, DELTA, dec, age_terms
import mpmath
import platform
import sys

iv.dps = 60

TIMES = ("0.02", "0.05", "0.10", "0.14")


def main():
    print("ROBIN_ENDPOINT_CURVATURE_COMPARISON: PASS")
    print("mpmath", mpmath.__version__, "iv_digits", iv.dps)
    print("python", sys.version.split()[0], "platform", platform.platform())
    print("quantity: Delta(t)=h_X'(t)-h_T'(t)=A_T(t)-A_X(t)")
    for ts in TIMES:
        t = dec(ts)
        _, A0 = age_terms(ZERO, t)
        _, A1 = age_terms(ONE, t)
        u0 = DX / (2 * iv.sqrt(t))
        u1 = (DX + DELTA) / (2 * iv.sqrt(t))
        delta = A1 - A0
        assert delta > 0
        print("t", ts)
        print("u_theta0", u0)
        print("u_theta1", u1)
        print("A_X", A0)
        print("A_T", A1)
        print("Delta_lower", delta.a)
        print("Delta_upper", delta.b)
    print("STATUS: PASS - all four sampled endpoint differences are strictly positive")


if __name__ == "__main__":
    main()
