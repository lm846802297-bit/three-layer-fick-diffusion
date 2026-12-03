"""Short- and long-time signs for the first-edge interpolation curvature."""
from flint import acb, arb, arb_series, ctx

from certify_first_edge_continuation import EDGE_RATE, EDGE_WAVENUMBER, T_LATE
from certify_interpolation import B, C, DELTA, DX, GROUND, L, ONE, ZERO, dec, rat, segment

LINE = arb(83)


def optical_log_bounds(real_q):
    def log_barrier(x):
        assert x<1
        return -(-x).log1p()

    e1 = (-rat(5, 33)*real_q).exp()
    e2 = (-rat(16, 33)*real_q).exp()
    e3 = (-real_q).exp()
    lb = (log_barrier(dec("3.2")/(real_q+4))+2*log_barrier(dec(".81")/real_q)
          +log_barrier(9*e1/11)+log_barrier(e2)+log_barrier(e3))
    lx0 = (log_barrier(dec(".8")/real_q)+sum(log_barrier(a/real_q**2) for a in (GROUND, B))
           +2*log_barrier(e3)+log_barrier(9*e1/11)+log_barrier(e2/3))
    return lb+lx0


def early():
    """Cauchy on |w-t| <= t/2 after removing the t² optical leading term."""
    u = arb(9)
    real_q = 8*u*u/3
    perturbation = optical_log_bounds(real_q).expm1()
    tilt_norm = rat(4, 3)**rat(1, 4)
    z = arb(3)**rat(1, 4)/u
    # The optical remainder uses the same shifted first-edge rate rho_2=R_2-c.
    edge = EDGE_RATE/real_q**2
    moment = rat(4, 3)*(3*z**2/2+2*z**3/arb.pi().sqrt()+edge/(1-edge))
    denominator = 1-tilt_norm*perturbation
    assert denominator>0
    quotient_error = tilt_norm*(moment+perturbation*(2*z/arb.pi().sqrt()+moment))/denominator
    margin = 2-18*quotient_error
    assert margin>0
    print("PASS optical u>=9: relative error and scaled minus-Q margin", quotient_error, margin, flush=True)


def side(k, lengths, impedances):
    value, flux = 1, 4
    for length, impedance in zip(lengths, impedances, strict=True):
        angle = length*k
        cn, sn = angle.cos(), angle.sin()
        value, flux = cn*value+sn*flux/(impedance*k), cn*flux-impedance*k*sn*value
    return value, flux


def real_transfer(k):
    yl, pl = side(k, (rat(5, 66), rat(8, 33)), (5, rat(1, 2)))
    yr, pr = side(k, (rat(1, 2),), (1,))
    return yl, yr, yl*pr+pl*yr


def phase(k):
    def interface(a, ratio):
        sn, cs = a.sin(), a.cos()
        return a+((ratio-1)*sn*cs/(cs**2+ratio*sn**2)).atan()

    a = 5*k/66-(4/(5*k)).atan()
    a = interface(a, 10)+8*k/33
    return interface(a, rat(1, 2))+k/2-(4/k).atan()


def first_pole():
    lam = segment("53.22857301669", "53.22857301671")
    low, high = dec("53.22857301669"), dec("53.22857301671")
    pi = arb.pi()
    assert phase(low.sqrt())<2*pi<phase(high.sqrt())
    assert 2*pi<phase((C+LINE).sqrt())<3*pi
    assert LINE<EDGE_RATE

    def at_root(k, residual_factor):
        ys, yr, det = real_transfer(arb_series([k, ONE], prec=2))
        derivative = -det[1]/(2*k)
        z = DELTA*ys[0]/yr[0]*(B-k*k)/(L-k*k)
        x = rat(33, 8)*(GROUND-k*k)/(B-k*k)*yr[0]*residual_factor/derivative
        assert z>0 and x>0
        return x*z.min(ONE), x*z.max(ONE)

    eta = lam-C
    mass_lower, _ = at_root(C.sqrt(), ONE)
    amp_lower, amp_upper = at_root(lam.sqrt(), -eta)
    return eta, mass_lower, amp_lower, amp_upper


def absolute_bound(x):
    """Transfer norm at s=-LINE+i*2*x*sqrt(x²+c+LINE), with ds/dx."""
    y = (x*x+C+LINE).sqrt()
    q = acb(x, y)
    h = 1/q
    h2 = h*h
    left = (1-rat(4, 5)*h)/(1+rat(4, 5)*h)*(-rat(5, 33)*q).exp()
    n1 = 1-rat(9, 11)*left
    y2 = (left-rat(9, 11))/n1*(-rat(16, 33)*q).exp()
    y3 = (1-4*h)/(1+4*h)*(-q).exp()
    ng = n1*(1+y2/3)*(1-(rat(1, 3)+y2)/(1+y2/3)*y3)
    x_factor = (1+GROUND*h2)*(1+C*h2)*(1+y3)/((1+rat(4, 5)*h)*(1+B*h2)*ng)
    z_factor = (1+rat(4, 5)*h)/(1+4*h)*(1+B*h2)/(1+L*h2)*n1*(1+y2)/(1+y3)
    s_abs = (LINE**2+4*(x*y)**2).sqrt()
    norm = abs(q*x_factor)*(-DX*x).exp()*abs(z_factor).max(ONE)*2*(y+x*x/y)
    assert norm.is_finite()
    return norm, s_abs


def contour_constants():
    threshold = 20
    assert 1+(C+LINE)/threshold**2<dec("1.12")**2
    norm_multiplier = (optical_log_bounds(arb(threshold))
                       -(1-C/threshold**2).log()).exp()
    assert norm_multiplier<2
    bounds = [ZERO]*3
    panels_per_unit = 128
    for j in range(threshold*panels_per_unit):
        panel = rat(j, panels_per_unit).union(rat(j+1, panels_per_unit))
        norm, s_abs = absolute_bound(panel)
        for order in range(3):
            bounds[order] += (s_abs**order*norm).upper()/panels_per_unit

    last_moment = (-DX*threshold).exp()/DX
    moments = [last_moment]
    for n in range(1, 7):
        moments.append(threshold**n*last_moment+n/DX*moments[-1])
    for order in range(3):
        # |Q| < 1.51 x, |s| < 2.5 x², and |dy/dx| < 4.24 x.
        bounds[order] += 2*dec("1.51")*dec("4.24")*dec("2.5")**order*moments[2*order+2]
    return [value/arb.pi() for value in bounds]


def late():
    eta, total_lower, amp_lower, amp_upper = first_pole()
    bounds = contour_constants()
    relative = [value*((eta-LINE)*T_LATE).exp()/amp_lower for value in bounds]
    assert relative[0]<1 and relative[1]<eta and relative[2]<eta**2
    score_max = (eta+relative[1])/(1-relative[0])
    second_min = (eta**2-relative[2])/(1+relative[0])
    decay = (-eta*T_LATE).exp()
    cumulative_lower = total_lower-amp_upper/eta*decay-bounds[0]/LINE*(-LINE*T_LATE).exp()
    assert cumulative_lower>0
    hazard_max = amp_upper*decay*(1+relative[0])/cumulative_lower
    margin = EDGE_RATE*second_min-2*hazard_max*(hazard_max+score_max)**2
    assert margin>0
    print("PASS first residue and contour bounds:", eta, total_lower, amp_lower, amp_upper, *bounds)
    print("PASS t>=0.14: late derivative margin divided by hazard", margin, flush=True)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    ctx.cap = 2
    early()
    late()
