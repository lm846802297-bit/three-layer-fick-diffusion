"""A rational three-layer sample with three isolated crossings near 1.02, 1.04, 1.06."""
from fractions import Fraction
from math import factorial

from mpmath import iv, mp
from manuscript_modes import full_modes

H = "0.204488687011454127695985253268497678559239030406325647"
B = "0.658333502776278037978256794695592150524311624581929402"
KAPPA = "7.61713458350115710843992577130890797429982646910255443"
N = 140


def geometry(ctx):
    h, half = ctx.mpf(H), ctx.mpf(1)/2
    return ctx.mpf(KAPPA), [(h, half), (half-h, 1/ctx.sqrt(ctx.mpf(B))), (half, ctx.mpf(1))]


def early(layers, kappa):
    (w1, u1), (w2, u2), (right, _) = layers
    lengths = [w1*u1, w2*u2, right]
    left = lengths[0]+lengths[1]
    t = iv.mpf(".001")
    z, zr = left/(2*t), right/(2*t)
    gamma = (1+u2/u1)*(1+1/u2)/8
    constant = kappa/(2*gamma)
    terms = [iv.exp(-2*x*z) for x in lengths]
    error = (1+terms[0])*(1+terms[1])*(1+terms[2])-1
    beta_gap = (right**2-left**2)/4
    assert error < 1 and beta_gap > t/2 and iv.exp(-2*right*zr) < iv.mpf(1)/3
    assert (terms[2]+error)/(1-error) + 2/(z*iv.sqrt(iv.pi*t))+kappa*u1/z < iv.mpf(1)/2
    ratio = 3*kappa*left**2*iv.sqrt(iv.pi)*iv.exp(-beta_gap/t)/(constant*right*iv.sqrt(t))
    assert ratio < 1
    print("PASS optical comparison throughout (0,0.001], upper ratio", ratio)


def point_capture(t, d, lam, coeff):
    partial = d-sum(c*iv.exp(-l*t) for l,c in zip(lam,coeff))
    tail = 300*N*iv.exp(-6*N*N*t)
    return partial+iv.mpf([-1,1])*tail


def compact_positive(d, lam, coeff):
    def exact(q):
        return iv.mpf(q.numerator)/q.denominator
    def check(a, b, depth=0):
        left, mid, rad = exact(a), exact((a+b)/2), exact((b-a)/2)
        poly = [d]+[iv.mpf(0) for _ in range(11)]
        error = 300*N*iv.exp(-6*N*N*left)
        for l,c in zip(lam,coeff):
            value = -c*iv.exp(-l*mid)
            for j in range(12):
                poly[j] += value
                value = value*(-l)/(j+1)
            error += abs(c)*iv.exp(-l*left)*(l*rad)**12/factorial(12)
        if poly[0] > sum(abs(poly[j])*rad**j for j in range(1,12))+error:
            return 1
        assert depth < 28
        m = (a+b)/2
        return check(a,m,depth+1)+check(m,b,depth+1)
    cells = check(Fraction(".000999"),Fraction(".300001"))
    print("PASS compact positivity [0.000999,0.300001], cells", cells)


def certify():
    mp.dps, iv.dps = 85, 70
    I = iv.mpf
    kappa, layers = geometry(iv)
    print("Exact decimal input (h, B, kappa):", H, B, KAPPA)
    early(layers,kappa)
    rl = 1/kappa+sum(w*u*u for w,u in layers[:2])
    rr = 1/kappa+I(1)/2
    d = (rr-rl)/(rr+rl)
    modes = full_modes(geometry, N)
    lam = [x[0] for x in modes]
    coeff = [kappa*mid*(1-wall)/(l*norm) for l,mid,wall,norm in modes]
    assert 0 < I(".65") < I(B) < 1 and kappa < 8 and I(".65")*iv.pi**2 > 6
    assert coeff[2] < 0 and d < 0
    compact_positive(d,lam,coeff)
    t = I(".3")
    def w(l):
        return l*(l-lam[0])*(l-lam[1])
    lead = abs(coeff[2])*w(lam[2])
    high = sum(abs(c)*w(l)*iv.exp(-(l-lam[2])*t) for l,c in zip(lam[3:],coeff[3:]))
    high += 8000*N**5*iv.exp(-(6*N*N-lam[2])*t)
    assert high < lead
    print("PASS weighted Rolle bound after 0.3: leading", lead, "higher", high)
    for center, direction in zip(("1.02","1.04","1.06"),(-1,1,-1)):
        left = point_capture(I(center)-I("1e-12"),d,lam,coeff)
        right = point_capture(I(center)+I("1e-12"),d,lam,coeff)
        assert direction*left < 0 and direction*right > 0
        print("PASS", center, "+/- 1e-12: left", left, "right", right)
    witness = point_capture(I("1.03"),d,lam,coeff)
    assert -I("2.929e-29") < witness < -I("2.927e-29")
    print("PASS Delta(1.03)", witness, "and Delta(infinity)", d)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    certify()
