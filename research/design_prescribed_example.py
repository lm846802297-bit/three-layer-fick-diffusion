"""Regenerate the exact decimal input of the late example before its independent certification."""
from mpmath import mp

from late_triple import eq as critical_equations
from manuscript_modes import propagate
from certify_prescribed_example import H, B, KAPPA


def mode(k, h, kappa, b):
    def geometry(ctx):
        half = ctx.mpf(".5")
        return kappa, [(h,half),(half-h,1/ctx.sqrt(b)),(half,1)]
    residual, mid, wall, norm, _ = propagate(k, mp, geometry)
    return residual, kappa*mid*(1-wall)/(k*k*norm)


def material(h, kappa, d):
    half = mp.mpf(".5")
    return (half-h)/((half+1/kappa)*(1-d)/(1+d)-1/kappa-h/4)


def main():
    mp.dps = 80
    h0, k0, l1, l2 = mp.findroot(lambda *v:critical_equations(v,mp),
                                  (".20449","7.61713","7.18405","26.03766"))
    b0 = material(h0,k0,0)
    q3 = mp.findroot(lambda q:mode(q,h0,k0,b0)[0],("7.48","7.50"))
    l3, c3 = q3*q3, mode(q3,h0,k0,b0)[1]
    offsets = list(map(mp.mpf,(".02",".04",".06")))
    matrix = mp.matrix([[1,-mp.exp(-l1*t),-mp.exp(-l2*t)] for t in offsets])
    alpha = mp.lu_solve(matrix,mp.matrix([c3*mp.exp(-l3*t) for t in offsets]))
    # Translation T=1. Correct the leading three-mode approximation twice.
    for iteration in range(3):
        d = alpha[0]*mp.exp(-l3)
        target1, target2 = alpha[1]*mp.exp(l1-l3), alpha[2]*mp.exp(l2-l3)
        def equations(h, kappa, q1, q2):
            b=material(h,kappa,d)
            w1,c1=mode(q1,h,kappa,b)
            w2,c2=mode(q2,h,kappa,b)
            return w1,w2,c1-target1,c2-target2
        h,kappa,q1,q2 = mp.findroot(equations,(h0,k0,mp.sqrt(l1),mp.sqrt(l2)))
        b = material(h,kappa,d)
        if iteration < 2:
            q3 = mp.findroot(lambda q:mode(q,h,kappa,b)[0],q3)
            ks = (q1,q2,q3)
            coeff = [mode(q,h,kappa,b)[1] for q in ks]
            errors = [mp.exp(l3)*(d-sum(c*mp.exp(-q*q*(1+t)) for q,c in zip(ks,coeff)))
                      for t in offsets]
            alpha -= mp.lu_solve(matrix,mp.matrix(errors))
    proposal = tuple(mp.nstr(x,54) for x in (h,b,kappa))
    assert proposal == (H,B,KAPPA), proposal
    print("54-significant-digit proposal reproduced (h, B, kappa):", *proposal, sep="\n")


if __name__ == "__main__":
    main()
