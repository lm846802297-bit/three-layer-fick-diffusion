"""Verify the exact decimal endpoints and the quoted critical coordinates."""
import mpmath as mp
from manuscript_modes import unique_floor
import upper
import late_triple as triple


def check_benchmark():
    iv = mp.iv.mpf
    lam, coeff = upper.cert_roots(120)
    assert len(lam) == 120
    d = -iv(9009)/106259009
    def delta(t):
        return (d - sum(c*mp.iv.exp(-v*t) for v,c in zip(lam,coeff))
                + iv([-1,1])*upper.tail(120,t))
    for a,b,direction in [(".013569414",".013569416",-1),
                          (".083737507",".083737510",1),
                          (".596764946",".596764949",-1)]:
        assert direction*delta(iv(a)) < 0 and direction*delta(iv(b)) > 0
    for boundary, value_sign, slope_sign in [
        (".012", 1,-1), (".015",-1,-1), (".08",-1,1),
        (".09",1,1), (".55",1,-1), (".65",-1,-1),
    ]:
        box = iv(boundary)+iv([-1,1])*iv("1e-50")
        slope = (sum(l*c*mp.iv.exp(-l*box) for l,c in zip(lam,coeff))
                 + iv([-1,1])*upper.tail(120,box.a))
        assert value_sign*delta(box) > 0 and slope_sign*slope > 0
    print("PASS fixed example at all six exact decimal endpoints and all six interior slab joins")


def check_critical():
    M, V, I = mp.mp, mp.iv, mp.iv.mpf
    arr, X = triple.enclose(M.mpf("1e-58"))
    h, K, l1, l2 = X
    B = (I(".5")-h)/(I(".5")-h/4)
    for value, a, b in [(h,".20448868701146",".20448868701147"),
                         (B,".65833350277626",".65833350277627"),
                         (K,"7.61713458350127","7.61713458350128"),
                         (l1,"7.18405163448","7.18405163449"),
                         (l2,"26.03766133788","26.03766133789")]:
        assert I(a) < value < I(b)
    # Index the two roots in the Krawczyk box by their actual interior nodes.
    _, nodes = triple.calc(V.sqrt(l1),h,K,V,True)
    assert sum(unique_floor(r)-unique_floor(l) for r,l in nodes) == 0
    k2 = V.sqrt(l2)
    assert k2*h/2 < V.pi/2
    assert k2*V.sqrt((I(".5")-h)*(I(".5")-h/4)) < V.pi and k2/2 < V.pi
    # Both half-solutions vanish precisely at their common endpoint for mode 2.
    # Modes 3..16 suffice for a separate overlap around t=0.3.
    h0, K0 = arr[:2]
    z = M.mpf(".5")-h0
    u = M.sqrt((M.mpf(".5")-h0/4)/z)
    guesses = triple.make(float(K0),z=float(z),u=float(u),v=.5,n=16)[1]
    assert len(guesses) == 16
    t = I([".299999",".300001"])
    delta = I(0)
    for n,guess in enumerate(guesses[2:],3):
        seed = M.sqrt(float(guess))
        k = M.findroot(lambda q:triple.calc(q,h0,K0,M),(seed-M.mpf(".001"),seed+M.mpf(".001")))
        lo, hi = [M.nstr(k+d*M.mpf("1e-52"),80) for d in (-1,1)]
        assert triple.calc(I(lo),h,K,V)*triple.calc(I(hi),h,K,V) < 0
        q = I([lo,hi])
        c, nodes = triple.calc(q,h,K,V,True)
        assert sum(unique_floor(r)-unique_floor(l) for r,l in nodes) == n-1
        if n == 3:
            assert I("56.13800736365") < q*q < I("56.13800736367")
        delta -= c*V.exp(-q*q*t)
    # For j=n-1>=16 the trace bound is <150 j exp(-6 j^2 t)
    # after multiplication by exp(-lambda*t); successive ratios are below 1/2.
    assert (I(17)/16)*V.exp(-6*33*t.a) < I(1)/2
    assert delta > 300*16*V.exp(-6*16**2*t.a)
    print("PASS critical box, Sturm indices 1, 2, 3, and strict positivity on [0.299999,0.300001]")
    print("critical h, B, kappa, lambda1, lambda2:", h,B,K,l1,l2)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check_benchmark()
    check_critical()
