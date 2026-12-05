"""First spectral edge at theta=1, kappa=4. All sign decisions use intervals.

The rational multiplier of the right-wall resolvent removes both low poles.
Its value at the extra filter pole gives the coefficient of exp(-u*t).
See the manuscript appendix for the resolvent expansion and tail proof.
"""
from fractions import Fraction
from mpmath import mp, iv
from manuscript_modes import full_modes, propagate, root_box

mp.dps = 85
iv.dps = 68
I = iv.mpf
MODE_COUNT = 64
MIN_TIME = Fraction("0.01")
LATE_TIME = Fraction("0.2")


def rational(x):
    return I(x.numerator) / x.denominator


def hull(a, b):
    return I([a.a, b.b])


def geometry(ctx):
    v = ctx.mpf
    layers = [(v(25)/66, v(1)/5), (v(4)/33, v(2)), (v(1)/2, v(1))]
    return v(4), layers


def omitted_tail(order, t, shift, count=MODE_COUNT):
    """Absolute tail for derivatives of either F or I, optionally scaled."""
    j = count
    lower = I("2.4")*j*j
    exponent = I(order) + I(3)/2
    assert iv.pi**2/4 > I("2.4") and lower*t > exponent
    first = 40*lower**exponent*iv.exp(-(lower-shift)*t)
    ratio = (I(j+1)/j)**(2*order+3)*iv.exp(-I("2.4")*(2*j+1)*t)
    assert ratio < I(1)/2
    upper = (2*first).b
    return I([-upper, upper])


def coefficients():
    modes = full_modes(geometry, MODE_COUNT)
    lam = [x[0] for x in modes]
    base = [8*mid*wall/norm for _, mid, wall, norm in modes]
    l, c = lam[:2]
    k_left = root_box(lambda k, ctx: propagate(k, ctx, geometry)[1], (3.7, 3.8))
    # The first left layer stays positive, the second ends in its sole zero.
    assert k_left*I(5)/66 < iv.pi/2 and k_left*I(8)/33 < iv.pi
    a = k_left**2
    def right(k, ctx):
        return ctx.cos(k/2) + 4*ctx.sin(k/2)/k
    k_r1 = root_box(right, (4.5, 4.6))
    k_r2 = root_box(right, (10, 11))
    assert iv.pi < k_r1 < 2*iv.pi and 3*iv.pi < k_r2 < 4*iv.pi
    assert k_r1**2 < 9*iv.pi**2/4  # L_2 >= second Neumann--Dirichlet bound
    r2, u = k_r2**2, k_r2**2-c
    assert 5 < l < a < 15 < c < 16 and lam[2] < r2 < lam[3]
    def mult(z):
        return (1+z/l)*(1+z/c)/(1+z/a)
    normal = base[1]*(1-c/l)/(c*(1-c/a))
    assert normal > 1 and 2*a < l*c
    W, yl, _, _, _ = propagate(k_r2, iv, geometry)
    filter_residue = mult(-r2)*8*yl/(W*normal)
    rates = [x-c for x in lam[2:]]
    weights = [mult(-x)*b/normal for x, b in zip(lam[2:], base[2:])]
    # At high modes |b| <= 8(1+4 sqrt(lambda)), |mult| < lambda.
    assert I("2.4")*MODE_COUNT**2 > r2+1
    return c, u, rates, weights, filter_residue


def series_tables(rates, weights, u, filter_residue):
    """Rows carry coefficients of F, I and their first three derivatives."""
    rows = []
    for e, b in zip(rates, weights):
        f0, i0 = -b/e, b/(u-e)
        rows.append((e, [[v*(-e)**k for k in range(4)] for v in (f0, i0)]))
    rows.append((u, [[I(0)]*4, [filter_residue*(-u)**k for k in range(4)]]))
    return rows


def enclose(rows, t, tails, *, late=False):
    fs, ii = list(tails), list(tails)
    eta = rows[0][0]
    for index, (r, (ff, jj)) in enumerate(rows):
        if late:
            factor = I(1) if index == 0 else hull(I(0), iv.exp(-(r-eta)*t))
        else:
            factor = iv.exp(-r*t)
        for k in range(4):
            fs[k] += factor*ff[k]
            ii[k] += factor*jj[k]
    if not late:
        fs[0] += 1
    return fs, ii


def numerator(fs, v):
    F, f, fp, fpp = fs
    J, jp, jpp, j3 = v
    value = jpp*F**2 - J*fp*F - 2*jp*f*F + 2*J*f**2
    deriv = j3*F**2 - J*fpp*F - 3*jp*fp*F + 3*J*f*fp
    return value, deriv


def certify():
    c, u, rates, weights, filter_residue = coefficients()
    rows = series_tables(rates, weights, u, filter_residue)
    tails = [omitted_tail(k, rational(MIN_TIME), c) for k in range(4)]
    left, right = map(Fraction, ("0.01769098680022", "0.01769098680024"))
    def data(t):
        return enclose(rows, t, tails)
    def signed_cover(a, b, sign, derivative=False, depth=0):
        assert depth <= 26, (a, b)
        lo, hi = rational(a), rational(b)
        FS, J = data(hull(lo, hi))
        n, dn = numerator(FS, J)
        target = dn if derivative else n
        if FS[0] > 0 and sign*target > 0:
            return 1
        mid = (a+b)/2
        if not derivative:
            val = numerator(*data(rational(mid)))[0]
            if FS[0] > 0 and sign*val > abs(dn)*rational((b-a)/2):
                return 1
        return (signed_cover(a, mid, sign, derivative, depth+1)
                + signed_cover(mid, b, sign, derivative, depth+1))

    guards = [Fraction(".017"), Fraction(".019")]
    neg = signed_cover(MIN_TIME, guards[0], -1)
    inc = signed_cover(*guards, +1, derivative=True)
    pos = signed_cover(guards[1], LATE_TIME, +1)
    print("PASS compact sign cover: negative, increasing numerator, positive; cells", neg, inc, pos)
    for endpoint, sign in [(left,-1), (right,1)]:
        FS, J = data(rational(endpoint))
        n, _ = numerator(FS, J)
        assert FS[0] > 0 and sign*n > 0
        print("Q at", str(endpoint), n/FS[0]**3)
    fs, ii = data(hull(rational(left), rational(right)))
    F, f, fp, fpp = fs
    assert F > 0 and f > 0
    h, q = f/F, fp/f
    assert h*(h-q) > 0
    margin = (h-q)*(h+(u-h)/(u+h)*(h-q)) - (q**2-fpp/f)
    assert 1640 < margin < 1641
    print("PASS local Gamma-C", margin)
    t = rational(LATE_TIME)
    late_tails = [omitted_tail(k, t, c+rates[0]) for k in range(4)]
    fs, ii = enclose(rows, t, late_tails, late=True)
    z = hull(I(0), iv.exp(-rates[0]*t))
    F = 1+z*fs[0]
    bound = ii[2]*F**2-z*ii[0]*fs[2]*F-2*z*ii[1]*fs[1]*F+2*z**2*ii[0]*fs[1]**2
    assert F > 0 and bound > 0
    print("PASS t >= 0.2: exp(eta*t) F^3 Q", bound)
    print("PASS unique upward zero for t >= 0.01 in (0.01769098680022, 0.01769098680024)")
    print("Full modes:", MODE_COUNT, "u:", u, "H(-u), analytic continuation:", filter_residue)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    certify()
