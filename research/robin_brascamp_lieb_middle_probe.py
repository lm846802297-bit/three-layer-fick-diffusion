"""Exploratory 300-mode probe for the Robin Brascamp-Lieb middle bridge.

Not an interval certificate. Exact characteristic functions and residue
formulas are used, with 300 modes. Root seeds come from floating brackets and
are refined at 60 decimal digits. No time grid is used.
"""
import math
import time
import mpmath as mp
import numpy as np
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss

mp.mp.dps = 60
K = mp.mpf(4)
w1, w2, wr = mp.mpf(25)/66, mp.mpf(4)/33, mp.mpf(1)/2
D1, D2, DR = mp.mpf(25), mp.mpf(1)/4, mp.mpf(1)
N = 300

def mat_pair(k, h, D):
    sd = mp.sqrt(D)
    a = h / sd
    z = k * a
    C, S = mp.cos(z), mp.sin(z)
    Cp, Sp = -a*S, a*C
    M = ((C, S/(sd*k)), (-sd*k*S, C))
    Mp = ((Cp, (Sp*k-S)/(sd*k*k)), (-sd*(S+k*Sp), Cp))
    return M, Mp

def mm(A, B):
    return tuple(tuple(sum(A[i][q]*B[q][j] for q in range(2))
                       for j in range(2)) for i in range(2))

def madd(A, B):
    return tuple(tuple(A[i][j]+B[i][j] for j in range(2))
                 for i in range(2))

def pairmul(P, Q):
    A, Ap = P
    B, Bp = Q
    return mm(A, B), madd(mm(Ap, B), mm(A, Bp))

def full_pair(k):
    M, Mp = pairmul(pairmul(mat_pair(k, wr, DR),
                            mat_pair(k, w2, D2)),
                    mat_pair(k, w1, D1))
    y = M[0][0] + M[0][1]*K
    p = M[1][0] + M[1][1]*K
    yp = Mp[0][0] + Mp[0][1]*K
    pp = Mp[1][0] + Mp[1][1]*K
    return p + K*y, pp + K*yp

def fullchar(k):
    return full_pair(k)[0]

def fullchar_float(k):
    def m(h, D):
        z = k*h/math.sqrt(D)
        c, s = math.cos(z), math.sin(z)
        return np.array([[c, s/(math.sqrt(D)*k)],
                         [-math.sqrt(D)*k*s, c]])
    M = m(.5, 1) @ m(4/33, .25) @ m(25/66, 25)
    y = M[0,0] + 4*M[0,1]
    p = M[1,0] + 4*M[1,1]
    return p + 4*y

def left_pair(k):
    M, Mp = pairmul(mat_pair(k, w2, D2), mat_pair(k, w1, D1))
    return M[0][0]+M[0][1]*K, Mp[0][0]+Mp[0][1]*K

def leftY(k):
    return left_pair(k)[0]

def rightY(k):
    return mp.cos(k/2) + K*mp.sin(k/2)/k

def rightYp(k):
    return (-mp.sin(k/2)/2
            + K*(mp.cos(k/2)/(2*k)-mp.sin(k/2)/(k*k)))

def scan(fun, kmax, step, count):
    grid = np.arange(1e-5, kmax+step, step)
    vals = np.array([fun(float(x)) for x in grid])
    roots = []
    for a, b, fa, fb in zip(grid[:-1], grid[1:], vals[:-1], vals[1:]):
        if fa*fb < 0:
            r = brentq(fun, a, b, xtol=1e-13, rtol=1e-14)
            if not roots or r-roots[-1] > 1e-7:
                roots.append(r)
            if len(roots) == count:
                break
    if len(roots) != count:
        raise RuntimeError((len(roots), count))
    return roots

start = time.time()
kg_seed = scan(fullchar_float, 1500, .05, N+2)
kg = [mp.findroot(fullchar, (mp.mpf(x)-mp.mpf('1e-5'),
                             mp.mpf(x)+mp.mpf('1e-5'))) for x in kg_seed]
kL1 = mp.findroot(leftY, (mp.mpf('3.7'), mp.mpf('3.8')))
L1 = kL1*kL1
kr_seed = [brentq(lambda x: math.cos(x/2)+4*math.sin(x/2)/x,
                  (2*j-1)*math.pi+1e-9, 2*j*math.pi-1e-9,
                  xtol=1e-13, rtol=1e-14) for j in range(1, N+2)]
kr = [mp.findroot(rightY, (mp.mpf(x)-mp.mpf('1e-5'),
                           mp.mpf(x)+mp.mpf('1e-5'))) for x in kr_seed]
lam = [x*x for x in kg]
R = [x*x for x in kr]
c = lam[1]
lam1, R1 = lam[0], R[0]

def PGp(k):
    return -full_pair(k)[1]/(2*k*24)

def PR(k):
    return rightY(k)/3

PGpc = PGp(kg[1])
PRc = PR(mp.sqrt(c))
normalization = ((1-c/R1)/PRc * (c*PGpc)/(1-c/lam1))
eta, rho, B, Az = [], [], [], []
for i in range(2, N+2):
    ln = lam[i]
    e = ln-c
    PGpn = PGp(kg[i])
    PRn = PR(kg[i])
    bi = (normalization*PRn/(1-ln/R1)*(1-ln/lam1)
          *(1-ln/c)/PGpn)
    eta.append(e)
    B.append(bi)
C0 = ((rightY(mp.sqrt(c))/(1-c/R1))
      /(leftY(mp.sqrt(c))/(1-c/L1)))
for j in range(2, N+2):
    kj, Rj = kr[j-1], R[j-1]
    aj = (-2*C0*kj*leftY(kj)/rightYp(kj)
          *(1-Rj/R1)/(1-Rj/L1))
    rho.append(Rj-c)
    Az.append(aj)

def fX(u):
    ex = [mp.exp(-eta[i]*u) for i in range(N)]
    f = mp.fsum(B[i]*ex[i] for i in range(N))
    fp = mp.fsum(-eta[i]*B[i]*ex[i] for i in range(N))
    F = 1-mp.fsum(B[i]/eta[i]*ex[i] for i in range(N))
    return f, fp, F

def AX(u):
    f, fp, F = fX(u)
    return (f*f-fp*F)/(F*F)

def fZ(v):
    ex = [mp.exp(-rho[i]*v) for i in range(N)]
    f = mp.fsum(Az[i]*ex[i] for i in range(N))
    fp = mp.fsum(-rho[i]*Az[i]*ex[i] for i in range(N))
    fpp = mp.fsum(rho[i]**2*Az[i]*ex[i] for i in range(N))
    return f, fp, fpp

def CZ(v):
    f, fp, fpp = fZ(v)
    return (fp*fp-f*fpp)/(f*f)

GX, GW = leggauss(50)
GX = [mp.mpf(float(x)) for x in GX]
GW = [mp.mpf(float(x)) for x in GW]
aX = mp.mpf(49)/968
aZ = mp.mpf(2)/121

def mass(t, lo, hi):
    mid, half = (lo+hi)/2, (hi-lo)/2
    total = mp.mpf(0)
    for x0, w0 in zip(GX, GW):
        x = mid + half*x0
        total += w0*fX(t*x)[2]*fZ(t*(1-x))[0]
    return t*half*total

def mean_harmonic_ratio(t):
    lo, hi = mp.mpf('.1'), mp.mpf('.99')
    mid, half = (lo+hi)/2, (hi-lo)/2
    den, num = mp.mpf(0), mp.mpf(0)
    for x0, w0 in zip(GX, GW):
        x = mid + half*x0
        u, v = t*x, t*(1-x)
        fx, fpx, Fx = fX(u)
        fz, fzp, fzpp = fZ(v)
        A = (fx*fx-fpx*Fx)/(Fx*Fx)
        C = (fzp*fzp-fz*fzpp)/(fz*fz)
        weight = w0*Fx*fz
        den += weight
        num += weight*A*C/(A+C)
    return num/den/AX(t)

def pointwise_min_ratio(t, n=101):
    vals = []
    lo, hi = mp.mpf('.48'), mp.mpf('.92')
    for i in range(n):
        x = lo+(hi-lo)*i/(n-1)
        u, v = t*x, t*(1-x)
        A, C = AX(u), CZ(v)
        vals.append(A*C/(A+C)/AX(t))
    return min(vals)

def sample_range(fun, lo, hi, n=15):
    vals = []
    for i in range(n):
        x = mp.mpf(str(lo))+(mp.mpf(str(hi))-mp.mpf(str(lo)))*i/(n-1)
        vals.append(float(fun(x)))
    return min(vals), max(vals)

print('STATUS: exploratory_300_mode_mpmath60; not interval certified')
print('benchmark: static equal-resistance three-layer Robin, kappa=4')
print('modes: 300 full and 300 right residues; root seeds from floating brackets, roots refined at 60 dps')
print('quadrature: 50-point Gauss-Legendre; no time grid')
print('setup_seconds:', time.time()-start)
slabs = [
    ('I1', .0015, .005, .48*.0015, .92*.005, .08*.0015, .52*.005),
    ('I2', .005, .009, .48*.005, .92*.009, .08*.005, .52*.009),
    ('I3', .009, .01103, .48*.009, .92*.01103, .08*.009, .52*.01103),
]
for name, tlo, thi, ulo, uhi, vlo, vhi in slabs:
    At = sample_range(lambda t: AX(t)*t**3/aX, tlo, thi)
    Au = sample_range(lambda u: AX(u)*u**3/aX, ulo, uhi)
    Cv = sample_range(lambda v: CZ(v)*v**3/aZ, vlo, vhi)
    print(name, 'A_t_dimless', At, 'A_u_dimless', Au, 'C_v_dimless', Cv)
for ts in ['0.0015', '0.005', '0.009', '0.01102']:
    t = mp.mpf(ts)
    total = mass(t, mp.mpf('.1'), mp.mpf('.99'))
    central = mass(t, mp.mpf('.48'), mp.mpf('.92'))
    print(ts, 'Pcentral_truncated', mp.nstr(central/total, 12),
          'pointwise_min_H_over_A', mp.nstr(pointwise_min_ratio(t), 12),
          'mean_H_over_A_truncated', mp.nstr(mean_harmonic_ratio(t), 12))
