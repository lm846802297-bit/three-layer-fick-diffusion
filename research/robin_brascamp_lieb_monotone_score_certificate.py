"""Validated score-sign and endpoint-ratio certificate for the Robin BL bridge.

The script reuses the kappa=4 benchmark and the previously proved analytic
spectral-tail bounds. It encloses 82 full roots and 50 right-half roots, then
uses interval mean-value boxes (not point sampling) to certify chi_X>0 and
chi_Z<0. It does not scan the full spectrum or solve a new physical model.
"""
import json
import math
import os
import platform
import sys
import time
from pathlib import Path

import mpmath as mp
import numpy as np
from mpmath import iv
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
CFG = json.loads((HERE / "robin_brascamp_lieb_monotone_score_certificate_input.json").read_text(encoding="utf-8"))
mp.mp.dps = 80
iv.dps = 60
I = iv.mpf

KAPPA = I(4)
W1, W2, WR = I(25) / 66, I(4) / 33, I(1) / 2
D1, D2, DR = I(25), I(1) / 4, I(1)

def mat_iv(k, h, D):
    sd = iv.sqrt(D)
    z = k * h / sd
    return [[iv.cos(z), iv.sin(z) / (sd * k)],
            [-sd * k * iv.sin(z), iv.cos(z)]]

def matmul_iv(A, B):
    return [[A[0][0]*B[0][0] + A[0][1]*B[1][0],
             A[0][0]*B[0][1] + A[0][1]*B[1][1]],
            [A[1][0]*B[0][0] + A[1][1]*B[1][0],
             A[1][0]*B[0][1] + A[1][1]*B[1][1]]]

def mat_pair_iv(k, h, D):
    sd = iv.sqrt(D)
    a = h / sd
    z = k * a
    C, S = iv.cos(z), iv.sin(z)
    Cp, Sp = -a*S, a*C
    M = [[C, S/(sd*k)], [-sd*k*S, C]]
    Mp = [[Cp, (Sp*k-S)/(sd*k*k)], [-sd*(S+k*Sp), Cp]]
    return M, Mp

def pairmul_iv(P, Q):
    A, Ap = P
    B, Bp = Q
    M = matmul_iv(A, B)
    ApB = matmul_iv(Ap, B)
    ABp = matmul_iv(A, Bp)
    Mp = [[ApB[i][j] + ABp[i][j] for j in range(2)] for i in range(2)]
    return M, Mp

def full_pair_iv(k):
    M, Mp = pairmul_iv(
        pairmul_iv(mat_pair_iv(k, WR, DR), mat_pair_iv(k, W2, D2)),
        mat_pair_iv(k, W1, D1))
    y, p = M[0][0] + M[0][1]*KAPPA, M[1][0] + M[1][1]*KAPPA
    yp, pp = Mp[0][0] + Mp[0][1]*KAPPA, Mp[1][0] + Mp[1][1]*KAPPA
    return p + KAPPA*y, pp + KAPPA*yp

def left_pair_iv(k):
    M, Mp = pairmul_iv(mat_pair_iv(k, W2, D2), mat_pair_iv(k, W1, D1))
    return M[0][0] + M[0][1]*KAPPA, Mp[0][0] + Mp[0][1]*KAPPA

def right_pair_iv(k):
    Y = iv.cos(k/2) + KAPPA/k*iv.sin(k/2)
    Yp = -iv.sin(k/2)/2 + KAPPA*(iv.cos(k/2)/(2*k) - iv.sin(k/2)/(k*k))
    return Y, Yp

def mat_mp(k, h, D):
    sd = mp.sqrt(D)
    z = k*h/sd
    C, S = mp.cos(z), mp.sin(z)
    Cp, Sp = -h/sd*S, h/sd*C
    M = ((C, S/(sd*k)), (-sd*k*S, C))
    Mp = ((Cp, (Sp*k-S)/(sd*k*k)), (-sd*(S+k*Sp), Cp))
    return M, Mp

def matmul_mp(A, B):
    return tuple(tuple(sum(A[i][q]*B[q][j] for q in range(2)) for j in range(2))
                 for i in range(2))

def pairmul_mp(P, Q):
    A, Ap = P
    B, Bp = Q
    M = matmul_mp(A, B)
    Mp = tuple(tuple(sum(Ap[i][q]*B[q][j] + A[i][q]*Bp[q][j] for q in range(2))
                      for j in range(2)) for i in range(2))
    return M, Mp

def full_pair_mp(k):
    M, Mp = pairmul_mp(
        pairmul_mp(mat_mp(k, mp.mpf(1)/2, 1),
                   mat_mp(k, mp.mpf(4)/33, mp.mpf(1)/4)),
        mat_mp(k, mp.mpf(25)/66, 25))
    y, p = M[0][0] + 4*M[0][1], M[1][0] + 4*M[1][1]
    yp, pp = Mp[0][0] + 4*Mp[0][1], Mp[1][0] + 4*Mp[1][1]
    return p + 4*y, pp + 4*yp

def left_y_mp(k):
    M, _ = pairmul_mp(mat_mp(k, mp.mpf(4)/33, mp.mpf(1)/4),
                      mat_mp(k, mp.mpf(25)/66, 25))
    return M[0][0] + 4*M[0][1]

def right_y_mp(k):
    return mp.cos(k/2) + 4*mp.sin(k/2)/k

def full_y_float(k):
    def M(h, D):
        z = k*h/math.sqrt(D)
        C, S = math.cos(z), math.sin(z)
        return np.array([[C, S/(math.sqrt(D)*k)],
                         [-math.sqrt(D)*k*S, C]])
    Q = M(.5, 1) @ M(4/33, .25) @ M(25/66, 25)
    y, p = Q[0,0] + 4*Q[0,1], Q[1,0] + 4*Q[1,1]
    return p + 4*y

def scan_roots(fun, kmax, step, count):
    grid = np.arange(1e-5, kmax+step, step)
    vals = np.array([fun(float(x)) for x in grid])
    roots = []
    for a, b, fa, fb in zip(grid[:-1], grid[1:], vals[:-1], vals[1:]):
        if fa*fb < 0:
            root = brentq(fun, a, b, xtol=1e-13, rtol=1e-14)
            if not roots or root-roots[-1] > 1e-7:
                roots.append(root)
            if len(roots) == count:
                break
    if len(roots) != count:
        raise RuntimeError(f"root seed count {len(roots)} != {count}")
    return roots

def isolate_root(fun_iv, root, radius=mp.mpf("1e-30")):
    lo = mp.nstr(root-radius, 75)
    hi = mp.nstr(root+radius, 75)
    flo, fhi = fun_iv(I(lo)), fun_iv(I(hi))
    if not ((flo.b < 0 and fhi.a > 0) or (flo.a > 0 and fhi.b < 0)):
        raise RuntimeError(("root bracket sign failure", lo, hi, flo, fhi))
    return I([lo, hi])

def node_count_interval(kI):
    y, p = I(1), I(4)
    total = 0
    layers = [(I(25)/66, I(25)), (I(4)/33, I(1)/4), (I(1)/2, I(1))]
    for h, D in layers:
        sd = iv.sqrt(D)
        phi = iv.atan2(p/(sd*kI), y)
        theta = kI*h/sd
        km = (mp.mpf(kI.a) + mp.mpf(kI.b))/2
        ym, pm = mp.mpf(y.mid), mp.mpf(p.mid)
        phim = mp.atan2(pm/(mp.sqrt(mp.mpf(D.mid))*km), ym)
        thetam = km*mp.mpf(h.mid)/mp.sqrt(mp.mpf(D.mid))
        low = (phim-mp.pi/2-thetam)/mp.pi
        high = (phim-mp.pi/2)/mp.pi
        m0, m1 = int(mp.floor(low))-1, int(mp.ceil(high))+1
        for m in range(m0, m1+1):
            z = phi-iv.pi/2-m*iv.pi
            if z.a > 0 and z.b < theta.a:
                total += 1
            elif z.b < 0 or z.a > theta.b:
                pass
            else:
                raise RuntimeError(("ambiguous Prüfer crossing", kI, m, z))
        M = mat_iv(kI, h, D)
        y, p = M[0][0]*y + M[0][1]*p, M[1][0]*y + M[1][1]*p
    return total

def lower(x):
    return mp.make_mpf(x._mpi_[0])

def upper(x):
    return mp.make_mpf(x._mpi_[1])

def absmax(x):
    return max(abs(lower(x)), abs(upper(x)))

def gaussian_tail_sum(power, a, tau, start, jmax=250):
    total = I(0)
    for j in range(start, jmax+1):
        total += I(j)**power * iv.exp(-a*tau*j*j)
    j = jmax+1
    term = I(j)**power * iv.exp(-a*tau*j*j)
    ratio = (I(j+1)/j)**power * iv.exp(-a*tau*(2*j+1))
    if ratio.b >= 1:
        raise RuntimeError(("Gaussian tail ratio not below one", power, tau, ratio))
    total += term/(1-ratio)
    return total

def interval_abs_symmetric(bound):
    return I([-bound.b, bound.b])

def build_spectral_data():
    # Re-enclose the same first 82 full roots used by the existing psi_X certificate.
    kseed = scan_roots(full_y_float, 500, .05, 82)
    kmp = [mp.findroot(lambda x: full_pair_mp(x)[0],
                       (mp.mpf(k)-mp.mpf("1e-5"), mp.mpf(k)+mp.mpf("1e-5")))
           for k in kseed]
    kfull = [isolate_root(lambda x: full_pair_iv(x)[0], k) for k in kmp]
    nodes = [node_count_interval(k) for k in kfull]
    if nodes != list(range(82)):
        raise RuntimeError(("full Sturm node sequence mismatch", nodes))

    # Reuse the already certified first left and first right half-spectrum brackets.
    kL1 = I(["3.7726764010984087420047054886942",
             "3.7726764010984087420047056886943"])
    kR1 = I(["4.5778594562068087296428282443474",
             "4.5778594562068087296428284443475"])
    for bracket, fun, name in [(kL1, lambda x:left_pair_iv(x)[0], "L1"),
                               (kR1, lambda x:right_pair_iv(x)[0], "R1")]:
        fl, fh = fun(I(str(bracket.a))), fun(I(str(bracket.b)))
        if not ((fl.b < 0 and fh.a > 0) or (fl.a > 0 and fh.b < 0)):
            raise RuntimeError((name, "reused endpoint sign check failed", fl, fh))
    L1, R1 = kL1*kL1, kR1*kR1
    lam = [k*k for k in kfull]
    lam1, c = lam[0], lam[1]
    if not (L1.a < c.a and c.b < R1.a):
        raise RuntimeError("required L1<c<R1 ordering failed")

    # Full-spectrum residues B_i, i=2,...,80.
    def PGp(k):
        return -full_pair_iv(k)[1]/(2*k*24)
    def PR(k):
        return right_pair_iv(k)[0]/3
    Cnorm = (1-c/R1)/PR(kfull[1]) * (c*PGp(kfull[1]))/(1-c/lam1)
    eta, B = [], []
    for i in range(2, 81):
        ln = lam[i]
        eta.append(ln-c)
        B.append(Cnorm*PR(kfull[i])/(1-ln/R1)
                 *(1-ln/lam1)*(1-ln/c)/PGp(kfull[i]))

    # Right-half roots R_2,...,R_50 and their exact residues A_j.
    kr, RR = [kR1], [R1]
    for j in range(2, 51):
        lo = (2*j-1)*mp.pi + mp.mpf("1e-8")
        hi = 2*j*mp.pi - mp.mpf("1e-8")
        root = brentq(lambda x: math.cos(x/2)+4*math.sin(x/2)/x,
                      float(lo), float(hi), xtol=1e-13, rtol=1e-14)
        root_mp = mp.findroot(right_y_mp,
                              (mp.mpf(root)-mp.mpf("1e-5"),
                               mp.mpf(root)+mp.mpf("1e-5")))
        kI = isolate_root(lambda x:right_pair_iv(x)[0], root_mp)
        if not (kI.a > (2*j-1)*iv.pi and kI.b < 2*j*iv.pi):
            raise RuntimeError(("right root phase cell failure", j, kI))
        kr.append(kI)
        RR.append(kI*kI)

    # First left root and c normalization for the delay residues.
    YRc = right_pair_iv(kfull[1])[0]
    YLc = left_pair_iv(kfull[1])[0]
    C0 = (YRc/(1-c/R1))/(YLc/(1-c/L1))
    A, rho = [], []
    for j in range(2, 51):
        kj, Rj = kr[j-1], RR[j-1]
        Aj = -2*C0*kj*left_pair_iv(kj)[0]/right_pair_iv(kj)[1] \
             *(1-Rj/R1)/(1-Rj/L1)
        A.append(Aj)
        rho.append(Rj-c)

    return {
        "kfull": kfull, "lam": lam, "lam1": lam1, "c": c,
        "L1": L1, "R1": R1, "Cnorm": Cnorm, "C0": C0,
        "eta": eta, "B": B, "kr": kr, "RR": RR, "rho": rho, "A": A,
        "nodes": nodes
    }

def certify_short_time_chiX():
    # Exact partial-fraction and positive-convolution bounds at t=0.002.
    t = I("0.002")
    d = I(7)/22
    d2 = d*d
    alpha = I(4)/5
    R1max = I(21)
    lam1c, cc, R1c = I([5,6]), I([15,16]), I([20,21])
    Bpf = lam1c+cc-R1c+alpha**2
    Dpf = lam1c*cc+alpha**2*R1c
    Epf = (Dpf+alpha**2*Bpf)/(R1c+alpha**2)
    Fpf = Bpf-Epf
    Gpf = -alpha*Fpf
    if not (absmax(Bpf)<3 and absmax(Epf)<6 and absmax(Fpf)<9 and absmax(Gpf)<8):
        raise RuntimeError("partial-fraction coefficient bounds failed")

    r0 = 2*t/d/(1-2*t/d2)
    r0p = 2/d/(1-2*t/d2)**2
    ra, rap = 2*t/d, 2/d
    j = 4*t*t/d2
    jp = 10*t/d2+4*R1max*t*t/d2
    rb = 4*t*t/(d2-2*t)
    rbp = 8*t/(d2-2*t)+8*t*t/(d2-2*t)**2
    Jp = 1+R1max*t+d2/(4*t)-I(1)/2
    rqp = rbp*(1+R1max*t)+rb*R1max*Jp
    delta_abs = alpha*r0+6*ra*r0+9*rb+8*j*r0
    delta_p_abs = alpha*r0p+6*(rap*r0+ra*r0p)+9*rqp+8*(jp*r0+j*r0p)
    if not (delta_abs.b < I("0.013") and delta_p_abs.b < I("8.48")):
        raise RuntimeError("main partial-fraction correction bounds failed")
    if not (rap.b < I("6.30")):
        raise RuntimeError("exact r_alpha derivative bound failed")

    # First reflected optical path, including the e^(c t) shift factor.
    dref = I(31)/66
    gap = I(65)/2178
    sigma = dref*dref/(4*t*t)
    Acont = dref*dref/(2*t)
    rational = ((1+I(6)/sigma)*(1+I(16)/sigma)
                /((1-I(21)/sigma)*(1-alpha/iv.sqrt(sigma))))
    cshift = iv.exp(I(16)*t)
    base = I("6.1")*rational*cshift/(2*iv.pi)*64*iv.sqrt(2)
    C0ref = base*dref*dref/8
    C1ref = base*dref**4/32*(1+I(16)/sigma)
    leading = d2/(8*iv.sqrt(iv.pi))
    egap = iv.exp(-gap/t)
    ref_m = C0ref/leading*egap
    ref_mp = C1ref/leading*t**-2*egap+(d2/4)*t**-2*ref_m
    if not (Acont.a > 37 and C0ref.b < I("2.53") and C1ref.b < I("0.14")
            and ref_m.b < I("1.18e-4") and ref_mp.b < I("2.36")):
        raise RuntimeError("reflected Bromwich remainder bounds failed")

    den_lower = I(1)-delta_abs-ref_m
    correction = delta_p_abs+ref_mp+I(16)*ref_m
    log_derivative_lower = I("15.80")-correction/den_lower
    if not (den_lower.a > I("0.986") and log_derivative_lower.a > I("4.8")):
        raise RuntimeError("short-time chi_X logarithmic derivative bound failed")

    # r_alpha' <= 2/d follows from h_alpha <= h_0 and
    # d_t[g_d(t-s)/g_d(t)] >= 0 for t <= d^2/3.
    if not (t.b < d2.a/3):
        raise RuntimeError("kernel monotonicity condition failed")
    return {
        "delta_abs": delta_abs, "delta_prime_abs": delta_p_abs,
        "reflection_m": ref_m, "reflection_m_prime": ref_mp,
        "log_derivative_lower": log_derivative_lower
    }

def certify_short_time_chiZ():
    t0 = I("0.0015")
    delta = I(2)/11
    kappa = I(4)
    rprime_lower = 2/(delta*(1+2*kappa*t0/delta))-4*kappa*t0/delta**2
    a0, b0 = I(16)/5, I("6.73")
    ell_prime_abs = I(1)
    j_prime_abs = 2*t0/delta
    H0_prime_upper = -a0*rprime_lower+b0*ell_prime_abs+a0*b0*j_prime_abs
    H0_upper = 1+b0*t0
    eps0, eps1 = I("1.74e-4"), I("2.920405")
    chi_upper = I("15.81")+H0_prime_upper/H0_upper+eps1/(1-eps0)
    if not (rprime_lower.a > I("9.5929") and H0_prime_upper.b < I("-23.61")
            and H0_upper.b < I("1.011") and chi_upper.b < I("-4.6")):
        raise RuntimeError("short-time chi_Z bound failed")
    return {"r_prime_lower":rprime_lower, "H0_prime_upper":H0_prime_upper,
            "chi_Z_upper":chi_upper}

def make_tail_bounds(data):
    eta, B = data["eta"], data["B"]
    rho, A = data["rho"], data["A"]
    tauX, tauZ = I("0.002"), I("0.0015")
    # X: i >= 81, |B_i| <= 3e7 i^2, 14 i^2 <= eta_i <= 100 pi^2 i^2.
    tail_fX = I("3e7")*gaussian_tail_sum(2,I(14),tauX,81)
    tail_fpX = I("3e7")*(I(100)*iv.pi**2)*gaussian_tail_sum(4,I(14),tauX,81)
    tail_FX = I("3e7")/14*gaussian_tail_sum(0,I(14),tauX,81)
    S2X = I(0)
    for e,bv in zip(eta,B):
        S2X += I(absmax(bv))*I(absmax(e))**2*iv.exp(-e*tauX)
    S2X += I("3e7")*(I(100)*iv.pi**2)**2*gaussian_tail_sum(6,I(14),tauX,81)

    # Z: j >= 51, |A_j| <= B0 j, pi^2 j^2 <= rho_j <= 4 pi^2 j^2.
    B0 = I("265.424329828643")
    tail_fZ = B0*gaussian_tail_sum(1,iv.pi**2,tauZ,51)
    tail_fpZ = B0*4*iv.pi**2*gaussian_tail_sum(3,iv.pi**2,tauZ,51)
    S2Z = I(0)
    for r,a in zip(rho,A):
        S2Z += I(absmax(a))*I(absmax(r))**2*iv.exp(-r*tauZ)
    S2Z += B0*(4*iv.pi**2)**2*gaussian_tail_sum(5,iv.pi**2,tauZ,51)
    return (tail_fX,tail_fpX,tail_FX,S2X,
            tail_fZ,tail_fpZ,S2Z)

def point_X(tc, data, tails):
    tail_fX,tail_fpX,tail_FX,_,_,_,_ = tails
    f,fp,F = I(0),I(0),I(1)
    for e,bv in zip(data["eta"],data["B"]):
        ex = iv.exp(-e*tc)
        f += bv*ex
        fp -= e*bv*ex
        F -= bv/e*ex
    return (f+interval_abs_symmetric(tail_fX),
            fp+interval_abs_symmetric(tail_fpX),
            F+interval_abs_symmetric(tail_FX))

def point_Z(tc, data, tails):
    _,_,_,_,tail_fZ,tail_fpZ,_ = tails
    f,fp = I(0),I(0)
    for r,a in zip(data["rho"],data["A"]):
        ex = iv.exp(-r*tc)
        f += a*ex
        fp -= r*a*ex
    return f+interval_abs_symmetric(tail_fZ), fp+interval_abs_symmetric(tail_fpZ)

def chi_X_box(lo,hi,data,tails):
    lo,hi = mp.mpf(lo),mp.mpf(hi)
    center,rad = (lo+hi)/2,(hi-lo)/2
    tc = I(mp.nstr(center,70))
    f0,fp0,F0 = point_X(tc,data,tails)
    S2X = tails[3]
    fpmax = I(absmax(fp0))+S2X*rad
    ferr = fpmax*rad
    fI = f0+I([-ferr.b,ferr.b])
    fmax = I(absmax(f0))+ferr
    Ferr = fmax*rad
    FI = F0+I([-Ferr.b,Ferr.b])
    TI = I([mp.nstr(lo,70),mp.nstr(hi,70)])
    d = I(7)/22
    qb = d*d/(4*TI**2)-I(1)/(2*TI)
    return fI/FI-qb

def chi_Z_box(lo,hi,data,tails):
    lo,hi = mp.mpf(lo),mp.mpf(hi)
    center,rad = (lo+hi)/2,(hi-lo)/2
    tc = I(mp.nstr(center,70))
    f0,fp0 = point_Z(tc,data,tails)
    S2Z = tails[6]
    fperr = S2Z*rad
    fpI = fp0+I([-fperr.b,fperr.b])
    fpmax = I(absmax(fp0))+fperr
    ferr = fpmax*rad
    fI = f0+I([-ferr.b,ferr.b])
    TI = I([mp.nstr(lo,70),mp.nstr(hi,70)])
    d = I(2)/11
    qg = -I(3)/(2*TI)+d*d/(4*TI**2)
    return fpI/fI-qg

def certify_boxes(fun, start, end, width, sign):
    a,b,w = mp.mpf(start),mp.mpf(end),mp.mpf(width)
    n = int(mp.ceil((b-a)/w))
    best, worst = None, None
    for j in range(n):
        lo = a+(b-a)*j/n
        hi = a+(b-a)*(j+1)/n
        value = fun(lo,hi)
        bound = lower(value) if sign=="positive" else upper(value)
        if sign=="positive":
            if bound <= 0:
                raise RuntimeError(("positive score box failed",j,lo,hi,value))
            if best is None or bound < best:
                best,worst = bound,(lo,hi,value)
        else:
            if bound >= 0:
                raise RuntimeError(("negative score box failed",j,lo,hi,value))
            if best is None or bound > best:
                best,worst = bound,(lo,hi,value)
    return n,best,worst

def main():
    start = time.time()
    data = build_spectral_data()
    shortX = certify_short_time_chiX()
    shortZ = certify_short_time_chiZ()
    tails = make_tail_bounds(data)

    nX,minX,worstX = certify_boxes(
        lambda a,b:chi_X_box(a,b,data,tails),
        "0.002","0.01103","2e-7","positive")
    nZ,maxZ,worstZ = certify_boxes(
        lambda a,b:chi_Z_box(a,b,data,tails),
        "0.0015","0.01103","2e-7","negative")

    # Exact leading constants from the high-frequency transfer-matrix factors.
    Cnorm = data["Cnorm"]
    lam1,c,L1,R1,C0 = (data[k] for k in ("lam1","c","L1","R1","C0"))
    KX = I(64)/33*Cnorm*R1/(lam1*c)
    KZ = I(11)*C0*L1/(2*R1)
    t = I("0.01103")
    fX,fpX,FX = point_X(t,data,tails)
    fZ,fpZ = point_Z(t,data,tails)
    dX,dZ = I(7)/22,I(2)/11
    bX = 1/iv.sqrt(iv.pi*t)*iv.exp(-dX*dX/(4*t))
    gZ = dZ/(2*iv.sqrt(iv.pi))*t**(-I(3)/2)*iv.exp(-dZ*dZ/(4*t))
    MX = FX/(KX*iv.exp(c*t)*bX)
    MZ = fZ/(KZ*iv.exp(c*t)*gZ)
    E = MX/MZ
    if not (minX > 0 and maxZ < 0 and upper(E) < I("1.7")):
        raise RuntimeError("score signs or endpoint oscillation bound failed")

    lines = [
        "ROBIN_BRASCAMP_LIEB_MONOTONE_SCORE_CERTIFICATE: PASS",
        "benchmark: static equal-resistance three-layer Robin, kappa=4",
        f"full roots: {len(data['kfull'])}; Sturm node counts 0,...,81",
        "right roots: R1 reused; R2,...,R50 interval-isolated in phase cells",
        "interval precision: 60 decimal digits; root bracket radius 1e-30",
        f"short-time chi_X: d/dt log(f_X/g_q) > {mp.nstr(lower(shortX['log_derivative_lower']),14)} on (0,0.002]",
        f"short-time chi_Z: chi_Z < {mp.nstr(upper(shortZ['chi_Z_upper']),14)} on (0,0.0015]",
        f"chi_X interval boxes: {nX}; minimum lower endpoint {mp.nstr(minX,18)}",
        f"chi_X worst box: [{mp.nstr(worstX[0],16)}, {mp.nstr(worstX[1],16)}]",
        f"chi_Z interval boxes: {nZ}; maximum upper endpoint {mp.nstr(maxZ,18)}",
        f"chi_Z worst box: [{mp.nstr(worstZ[0],16)}, {mp.nstr(worstZ[1],16)}]",
        f"K_X: {KX}",
        f"K_Z: {KZ}",
        f"M_X(0.01103): {MX}",
        f"M_Z(0.01103): {MZ}",
        f"E(0.01103)=M_X/M_Z: {E}",
        f"endpoint oscillation bound: E(0.01103) < {mp.nstr(upper(E),18)} < 1.7",
        "conclusion: chi_X>0 and chi_Z<0 on (0,0.01103]; R_t(x) is strictly increasing in x",
        f"runtime_seconds: {time.time()-start:.6f}",
        f"environment: {platform.platform()} Python {sys.version.split()[0]} mpmath {mp.__version__} numpy {np.__version__} scipy {__import__('scipy').__version__} machine {platform.machine()} cpu_count {os.cpu_count()} processor {platform.processor() or 'not exposed'}"
    ]
    output = "\n".join(lines)+"\n"
    outpath = HERE/"robin_brascamp_lieb_monotone_score_certificate_output.txt"
    outpath.write_text(output,encoding="utf-8")
    print(output,end="")

if __name__ == "__main__":
    main()
