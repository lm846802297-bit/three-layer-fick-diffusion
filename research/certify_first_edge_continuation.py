"""Continuous-parameter enclosures for the curvature at the first Robin edge."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
import os

from flint import acb, arb

from certify_interpolation import (
    B, C, DELTA, DX, GROUND, NODES, ONE, ZERO, box, dec, gaussian_poly,
    levy_log, rat, segment,
)

# A finer Gaussian trapezoid grid sharpens the analytic quadrature enclosure.
STEP = 32
CUTOFF = 8
NODES = [(rat(j, STEP), (-(rat(j, STEP)**2)).exp()*(1 if j==0 else 2)
          /(arb.pi().sqrt()*STEP)) for j in range(STEP*CUTOFF+1)]

EDGE_WAVENUMBER = segment("10.17397018820454088", "10.17397018820454089")
EDGE_RATE = EDGE_WAVENUMBER**2-C
T_LATE = dec(".14")
THETA_ONE_BRACKET = (".017690", ".017692")
MOMENTS = [gaussian_poly(0, k, 0) for k in range(4)]


def integration_error():
    """Strip norm of the Gaussian integrands, including the edge multipliers."""
    a = rat(1, 3)
    strip_norm = 2*10**4*20**8*(a*a+rat(1, 25)).exp()
    alias = 2*strip_norm/((2*arb.pi()*a*STEP).exp()-1)
    tail = 2*10**4*20**8*dec("-60.8").exp()/dec("15.6")
    assert alias+tail < dec(".0000000000002")
    return arb(0, dec(".0000000000002"))


ERROR = integration_error()


def cdf_factor(theta, p, beta, decay):
    log_z, inv_q, inv_q2, n1, y2, y3 = levy_log(p, beta, decay)
    n_full = n1*(1+y2/3)*(1-(rat(1, 3)+y2)/(1+y2/3)*y3)
    x_factor = (1+GROUND*inv_q2)*(1+y3)/((1+rat(4, 5)*inv_q)*(1+B*inv_q2)*n_full)
    return (theta*log_z).exp()*x_factor, log_z


def moments(theta, u, parameter):
    """Centered moments of F, and of (F-I) divided by a positive scale."""
    beta = (DX+theta*DELTA)/(2*u)
    t = beta**2
    decay = (u.lower()/beta.upper()).lower()
    a = [sum((v*u**k for k, v in coefs), ZERO) for coefs in MOMENTS]
    b = [ZERO]*4
    derivative_a, derivative_b = [ZERO]*3, [ZERO]*3
    for y, weight in NODES:
        p = acb(u, y)
        centered = acb(-y*y, 2*u*y)
        factor, log_z = cdf_factor(theta, p, beta, decay)
        denominator = p**2+EDGE_WAVENUMBER**2*t
        # The stored b-moments are for F-I, not I-F. With the exact
        # convolution multiplier M=s/(s+rho_2), we therefore use 1-M.
        # In shifted saddle variables, 1-M=(R_2-c)t/(p^2+R_2*t).
        one_minus_multiplier = EDGE_RATE*t/denominator
        increment_a = weight*(factor-1)
        increment_b = weight*factor*one_minus_multiplier
        if parameter:
            score_perturbation = log_z-DELTA*acb(0, y)/beta
            increment_da = weight*factor*score_perturbation
            increment_db = increment_b*score_perturbation
        for k in range(4):
            a[k] += increment_a.real
            b[k] += increment_b.real
            increment_a *= centered
            increment_b *= centered
            if parameter and k < 3:
                derivative_a[k] += increment_da.real
                derivative_b[k] += increment_db.real
                increment_da *= centered
                increment_db *= centered
    return tuple([v+ERROR for v in seq] for seq in (a, b, derivative_a, derivative_b))


def normalized_quotient(theta, u, parameter=False):
    a, b, da, db = moments(theta, u, parameter)
    if not a[0]>0:
        return
    j, m = [x/a[0] for x in a], [x/a[0] for x in b]
    first = m[1]-j[1]*m[0]
    second = m[2]-2*j[1]*first-j[2]*m[0]
    if not parameter:
        return second,
    third = m[3]-3*j[1]*second-3*j[2]*first-j[3]*m[0]
    j_dot = [(da[k]-j[k]*da[0])/a[0] for k in range(3)]
    m_dot = [(db[k]-m[k]*da[0])/a[0] for k in range(3)]
    first_dot = m_dot[1]-j_dot[1]*m[0]-j[1]*m_dot[0]
    second_dot = m_dot[2]-2*(j_dot[1]*first+j[1]*first_dot)-j_dot[2]*m[0]-j[2]*m_dot[0]
    return second, third, second_dot


def adaptive(region, ta, tb, ua, ub, depth=0):
    theta = box(dec(ta), dec(tb))
    u = box(dec(ua), dec(ub))
    values = normalized_quotient(theta, u, region=="crossing")
    if values is not None:
        second = values[0]
        if region=="early" and second>0:
            return 1
        if region=="after" and second<0:
            return 1
        if region=="crossing":
            if second>0 or second<0 or (values[1]<0 and values[2]>0):
                return 1
    assert depth<34, (region, ta, tb, ua, ub, str(values))
    if tb-ta>2*(ub-ua)/ua:
        mid = (ta+tb)/2
        return adaptive(region, ta, mid, ua, ub, depth+1)+adaptive(region, mid, tb, ua, ub, depth+1)
    mid = (ua+ub)/2
    return adaptive(region, ta, tb, ua, mid, depth+1)+adaptive(region, ta, tb, mid, ub, depth+1)


def run_slab(args):
    return adaptive(*args)


def middle_error():
    # Envelope: 10^5 (12+|x|)^6 exp(-0.97*x²+0.34*|x|+1/9) / sqrt(pi).
    a, pi = rat(1, 3), arb.pi()
    strip_norm = 2*10**5*12**6/dec(".97").sqrt()*(a*a+dec(".84")**2/dec("3.88")).exp()
    alias = 2*strip_norm/((2*pi*a*24).exp()-1)
    tail = 2*10**5*12**6*(-dec(".97")*8**2+dec(".84")*8).exp()/dec("14.68")
    assert alias+tail<dec(".00000001")
    return dec(".00000001")


TAYLOR_ERROR = middle_error()


def taylor_quotient(ta, tb, sa, sb):
    """Fixed-contour quadratic enclosures with an absolute cubic remainder."""
    theta0 = dec((ta+tb)/2)
    t0 = dec((sa+sb)/2)
    theta_radius = dec((tb-ta)/2)
    time_radius = dec((sb-sa)/2)/t0
    theta_step = arb(0, theta_radius)
    time_step = arb(0, time_radius)
    beta = t0.sqrt()
    u = (DX+theta0*DELTA)/(2*beta)
    shift = ZERO.max(2*beta+rat(1, 3)-u)
    a = [[ZERO]*6 for _ in range(3)]
    b = [[ZERO]*6 for _ in range(3)]
    errors_a, errors_b = [ZERO]*3, [ZERO]*3
    decay = ((u+shift)/beta).lower()
    for y, weight in NODES:
        p = acb(u+shift, y)
        h = p*p-u*u
        transfer, log_z = cdf_factor(theta0, p, beta, decay)
        lz = log_z-DELTA*acb(shift, y)/beta
        # Match moments(): b stores F-I, so use 1-M rather than M.
        one_minus_edge = EDGE_RATE*t0/(p*p+EDGE_WAVENUMBER**2*t0)
        weight_a = weight*acb(shift**2, 2*shift*y).exp()*transfer
        weight_b = weight_a*one_minus_edge
        w = abs(time_step*h+theta_step*lz).upper()
        remainder = w**3*w.exp()/6
        error_a = abs(weight_a)*remainder
        error_b = abs(weight_b)*remainder
        powers = (ONE, h, lz, h*h/2, h*lz, lz*lz/2)
        for k in range(3):
            for i, coef in enumerate(powers):
                a[k][i] += (weight_a*coef).real
                b[k][i] += (weight_b*coef).real
            errors_a[k] += error_a
            errors_b[k] += error_b
            weight_a *= h
            weight_b *= h
            error_a *= abs(h)
            error_b *= abs(h)
    monomials = (ONE, time_step, theta_step, box(ZERO, time_radius*time_radius),
                 time_step*theta_step, box(ZERO, theta_radius*theta_radius))

    def enclose(coefs, radii):
        return [sum((coefficient*monomial for coefficient, monomial in zip(row, monomials)), ZERO)
                +arb(0, (error+TAYLOR_ERROR).upper()) for row, error in zip(coefs, radii)]

    a0, a1, a2 = enclose(a, errors_a)
    b0, b1, b2 = enclose(b, errors_b)
    if a0>0:
        return b2/a0-b0*a2/a0**2-2*a1*(a0*b1-a1*b0)/a0**3


def middle_cover(args):
    ta, tb, sa, sb, depth = args
    if (DX+dec(ta)*DELTA)/(2*dec(sb).sqrt())>dec("1.35"):
        return 0
    if (sb-sa)/(sb+sa)<=Fraction(".025") and tb-ta<=Fraction(".04"):
        value = taylor_quotient(ta, tb, sa, sb)
        if value is not None and value<0:
            return 1
    assert depth<28, (ta, tb, sa, sb)
    if tb-ta>4*(sb-sa)/(sb+sa):
        mid = (ta+tb)/2
        return middle_cover((ta, mid, sa, sb, depth+1))+middle_cover((mid, tb, sa, sb, depth+1))
    mid = (sa+sb)/2
    return middle_cover((ta, tb, sa, mid, depth+1))+middle_cover((ta, tb, mid, sb, depth+1))


def bracket(theta, t0, t1):
    for t, sign in ((t0, 1), (t1, -1)):
        u = (DX+theta*DELTA)/(2*dec(t).sqrt())
        assert sign*normalized_quotient(theta, u)[0]>0
    print("Endpoint root bracket:", theta, t0, t1)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    regions = (
        ("crossing", "1.45", "1.96"),
        ("after", "1.35", "1.45"),
        ("early", "1.96", "9"),
    )
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("region", nargs="?", choices=[name for name, *_ in regions]+["middle"])
    parser.add_argument("--workers", type=int, default=min(8, os.cpu_count() or 1))
    args = parser.parse_args()
    pi = arb.pi()
    edge_target = 3*pi/2
    k_left, k_right = dec("10.17397018820454088"), dec("10.17397018820454089")
    assert k_left/2-(4/k_left).atan() < edge_target < k_right/2-(4/k_right).atan()
    bracket(ZERO, ".010687", ".010689")
    bracket(ONE, *THETA_ONE_BRACKET)
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for name, lo, hi in regions:
            if args.region is not None and args.region!=name:
                continue
            pieces = [(name, Fraction(i, 32), Fraction(i+1, 32), Fraction(lo), Fraction(hi))
                      for i in range(32)]
            print("PASS", name, lo, hi, "accepted cells", sum(pool.map(run_slab, pieces)), flush=True)
        if args.region in (None, "middle"):
            rectangles = [(Fraction(i, 64), Fraction(i+1, 64), Fraction(".0138"), Fraction(".14"), 0)
                          for i in range(64)]
            print("PASS middle u<=1.35, t<=0.14, accepted cells",
                  sum(pool.map(middle_cover, rectangles)), flush=True)


if __name__=="__main__":
    main()
