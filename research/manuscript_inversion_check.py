"""Numerical cross-check by inverting the unsummed transfer functions.

No full-spectrum residues, root counts, or enclosure routines enter these
inversions. The signs are diagnostic; the interval proofs are separate.
"""
from mpmath import mp
from certify_prescribed_example import H, B, KAPPA

mp.dps = 72


def side(s, layers, kappa):
    q = mp.sqrt(s)
    y, flux = 1, kappa
    for width, diffusivity in layers:
        impedance = q*mp.sqrt(diffusivity)
        phase = q*width/mp.sqrt(diffusivity)
        cs, sn = mp.cosh(phase), mp.sinh(phase)
        y, flux = cs*y+sn*flux/impedance, sn*impedance*y+cs*flux
    return y, flux


def responses(s, left, kappa):
    yl, pl = side(s,left,kappa)
    yr, pr = side(s,[(mp.mpf(".5"),1)],kappa)
    return yl, yr, pl*yr+pr*yl


def check_capture():
    h, b, kappa = map(mp.mpf,(H,B,KAPPA))
    left = [(h,4),(mp.mpf(".5")-h,b)]
    def transform(s):
        yl, yr, w = responses(s,left,kappa)
        return kappa*(yr-yl)/(s*w)
    for t in ("1.019999999999", "1.03","1.060000000001"):
        vals = [mp.invertlaplace(transform,mp.mpf(t),method=m) for m in ("dehoog","cohen")]
        assert abs(vals[1]-vals[0]) < mp.mpf("1e-55")
        print("Delta",t,*[mp.nstr(x,24) for x in vals])
    assert -mp.mpf("2.929e-29") < mp.invertlaplace(transform,mp.mpf("1.03"),method="cohen") < -mp.mpf("2.927e-29")


def check_edge():
    kappa, half = mp.mpf(4), mp.mpf(".5")
    left = [(mp.mpf(25)/66,25),(mp.mpf(4)/33,mp.mpf(1)/4)]
    def full_at(k):
        return mp.re(responses(-k*k,left,kappa)[2])
    l, c = [mp.findroot(full_at,seeds)**2 for seeds in [(2.3,2.5),(3.9,4.0)]]
    a = mp.findroot(lambda k:mp.re(side(-k*k,left,kappa)[0]),(3.7,3.8))**2
    right = mp.findroot(lambda k: mp.cos(k*half)+4*mp.sin(k*half)/k,(10,11))**2
    u = right-c
    def transfer(s):
        z = s-c
        yl, _, w = responses(z,left,kappa)
        return yl/w*(1+z/l)*(1+z/c)/(1+z/a)
    # Multiplying the density transform by a nonzero constant cancels from I/F.
    for endpoint, direction in [(".01769098680022",-1),(".01769098680024",1)]:
        t=mp.mpf(endpoint)
        result=[]
        for method in ("dehoog","cohen"):
            F = mp.invertlaplace(lambda s:transfer(s)/s,t,method=method)
            f = mp.invertlaplace(transfer,t,method=method)
            fp = mp.invertlaplace(lambda s:s*transfer(s),t,method=method)
            J = mp.invertlaplace(lambda s:transfer(s)/(s+u),t,method=method)
            h = f/F
            A = h*h-fp/F
            result.append(((u+h)**2+A)*J/F-(h*(u+h)+A))
        assert direction*result[0] > 0 and abs(result[1]-result[0]) < mp.mpf("1e-45")
        print("Q", endpoint, *[mp.nstr(x,24) for x in result])


if __name__ == "__main__":
    check_capture()
    check_edge()
