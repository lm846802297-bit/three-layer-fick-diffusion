import math
import mpmath as mp
import numpy as np
from scipy.optimize import brentq

mp.mp.dps = 60
K = mp.mpf(4)

def mat(k, h, D):
    z = k*h/mp.sqrt(D)
    c, s = mp.cos(z), mp.sin(z)
    return ((c, s/(mp.sqrt(D)*k)), (-mp.sqrt(D)*k*s, c))

def mm(A, B):
    return tuple(tuple(sum(A[i][q]*B[q][j] for q in range(2))
                       for j in range(2)) for i in range(2))

def full(k):
    M = mm(mat(k, mp.mpf(1)/2, 1),
           mm(mat(k, mp.mpf(4)/33, mp.mpf(1)/4),
              mat(k, mp.mpf(25)/66, 25)))
    y = M[0][0] + 4*M[0][1]
    p = M[1][0] + 4*M[1][1]
    return p + 4*y

def right(k):
    return mp.cos(k/2) + 4*mp.sin(k/2)/k

def matf(k, h, D):
    z = k*h/math.sqrt(D)
    c, s = math.cos(z), math.sin(z)
    return np.array([[c, s/(math.sqrt(D)*k)],
                     [-math.sqrt(D)*k*s, c]])

def fullf(k):
    M = (matf(k, .5, 1) @ matf(k, 4/33, .25)
         @ matf(k, 25/66, 25))
    y = M[0,0] + 4*M[0,1]
    p = M[1,0] + 4*M[1,1]
    return p + 4*y

def rightf(k):
    return math.cos(k/2) + 4*math.sin(k/2)/k

def roots(funf, funmp, kmax, step, count):
    grid = np.arange(1e-5, kmax+step, step)
    vals = np.array([funf(float(x)) for x in grid])
    out = []
    for x1, x2, f1, f2 in zip(grid[:-1], grid[1:], vals[:-1], vals[1:]):
        if f1*f2 < 0:
            x = brentq(funf, x1, x2, xtol=1e-13, rtol=1e-14)
            if not out or x-out[-1] > 1e-7:
                out.append(mp.findroot(funmp, (mp.mpf(x)-mp.mpf('1e-5'),
                                                mp.mpf(x)+mp.mpf('1e-5'))))
            if len(out) == count:
                break
    if len(out) != count:
        raise RuntimeError((len(out), count))
    return out

# X spectral residues: 102 global roots, density modes B_2,...,B_101.
kg = roots(fullf, full, 700, .05, 102)
kr = roots(rightf, right, 700, .05, 101)
lam = [x*x for x in kg]
RR = [x*x for x in kr]
c = lam[1]
lam1 = lam[0]
R1 = RR[0]
L1 = mp.mpf("3.772676401098408742004705588694220751")**2

def PGp(k):
    return -mp.diff(full, k)/(2*k*24)

def PR(k):
    return right(k)/3

C = ((1-c/R1)/PR(mp.sqrt(c))*(c*PGp(kg[1]))/(1-c/lam1))
eta, B = [], []
for i in range(2, 102):
    ln = lam[i]
    e = ln-c
    b = (C*PR(kg[i])/(1-ln/R1)*(1-ln/lam1)*(1-ln/c)
         / PGp(kg[i]))
    eta.append(e)
    B.append(b)

def xeval(t, n=100):
    ex = [mp.exp(-eta[i]*t) for i in range(n)]
    f = mp.fsum(B[i]*ex[i] for i in range(n))
    f1 = mp.fsum(-eta[i]*B[i]*ex[i] for i in range(n))
    f2 = mp.fsum(eta[i]**2*B[i]*ex[i] for i in range(n))
    F = 1-mp.fsum(B[i]/eta[i]*ex[i] for i in range(n))
    q = f1/f
    qp = f2/f-q*q
    h = f/F
    return f, F, f1, f2, q, qp, h

a = mp.findroot(lambda t: xeval(t)[3]/xeval(t)[1]
                         - xeval(t)[0]*xeval(t)[2]/xeval(t)[1]**2,
                (mp.mpf('.0144'), mp.mpf('.0145')))
f, F, f1, f2, q, qp, h = xeval(a)
hXpp = 2*h*h*(h-q)

# Z spectral residues from the right-half Robin factor.
def mat_pair(k, h, D):
    sd = mp.sqrt(D)
    z = k*h/sd
    cc, ss = mp.cos(z), mp.sin(z)
    cp, sp = -h/sd*ss, h/sd*cc
    M = ((cc, ss/(sd*k)), (-sd*k*ss, cc))
    Mp = ((cp, (sp*k-ss)/(sd*k*k)), (-sd*(ss+k*sp), cp))
    return M, Mp

def pairmul(P, Q):
    A, Ap = P
    Bm, Bp = Q
    return mm(A, Bm), tuple(
        tuple(sum(Ap[i][q]*Bm[q][j]+A[i][q]*Bp[q][j]
                  for q in range(2)) for j in range(2))
        for i in range(2))

def left_pair(k):
    M, Mp = pairmul(
        mat_pair(k, mp.mpf(4)/33, mp.mpf(1)/4),
        mat_pair(k, mp.mpf(25)/66, 25))
    return M[0][0]+4*M[0][1], Mp[0][0]+4*Mp[0][1]

def right_pair(k):
    y = mp.cos(k/2)+4*mp.sin(k/2)/k
    yp = (-mp.sin(k/2)/2
          +4*(mp.cos(k/2)/(2*k)-mp.sin(k/2)/(k*k)))
    return y, yp

YLc = left_pair(mp.sqrt(c))[0]
YRc = right_pair(mp.sqrt(c))[0]
C0 = (YRc/(1-c/R1))/(YLc/(1-c/L1))
AZ, rho = [], []
for j in range(2, 102):
    k = kr[j-1]
    Rj = RR[j-1]
    Aj = (-2*C0*k*left_pair(k)[0]/right_pair(k)[1]
          *(1-Rj/R1)/(1-Rj/L1))
    AZ.append(Aj)
    rho.append(Rj-c)

def zvals(t, n=100):
    S = [mp.fsum(AZ[i]*rho[i]**m*mp.exp(-rho[i]*t)
                 for i in range(n)) for m in range(4)]
    Ccurv = -S[2]/S[0] + (S[1]/S[0])**2
    return S, Ccurv

z = mp.findroot(lambda t: zvals(t)[1],
                (mp.mpf('.01102'), mp.mpf('.01103')))
S, Ccurv = zvals(z)
minus_Cprime = -S[3]/S[0] + (S[1]/S[0])**3
Gstar = minus_Cprime-hXpp

print("a", mp.nstr(a, 40))
print("z_star", mp.nstr(z, 40))
print("t_aligned", mp.nstr(a+z, 40))
print("q_X(a)", mp.nstr(q, 30))
print("h_X(a)", mp.nstr(h, 30))
print("h_X_second(a)", mp.nstr(hXpp, 40))
print("S0..S3", *(mp.nstr(v, 30) for v in S))
print("ell_Z(z_star)", mp.nstr(-S[1]/S[0], 30))
print("-C_Z_prime(z_star)", mp.nstr(minus_Cprime, 40))
print("G_star", mp.nstr(Gstar, 40))
print("relative_margin", mp.nstr(Gstar/minus_Cprime, 30))

print("TRUNCATION_CHECKS")
for n in (40, 60, 80, 100):
    def xe_n(t):
        ex = [mp.exp(-eta[i]*t) for i in range(n)]
        fx = mp.fsum(B[i]*ex[i] for i in range(n))
        f1x = mp.fsum(-eta[i]*B[i]*ex[i] for i in range(n))
        f2x = mp.fsum(eta[i]**2*B[i]*ex[i] for i in range(n))
        Fx = 1-mp.fsum(B[i]/eta[i]*ex[i] for i in range(n))
        qx = f1x/fx
        return fx, Fx, f1x, f2x, qx, f2x/fx-qx*qx, fx/Fx
    an = mp.findroot(lambda t: xe_n(t)[3]/xe_n(t)[1]
                          - xe_n(t)[0]*xe_n(t)[2]/xe_n(t)[1]**2,
                     (mp.mpf('.0144'), mp.mpf('.0145')))
    fx, Fx, f1x, f2x, qx, qpx, hx = xe_n(an)
    hppx = 2*hx*hx*(hx-qx)

    def z_n(t):
        Sn = [mp.fsum(AZ[i]*rho[i]**m*mp.exp(-rho[i]*t)
                      for i in range(n)) for m in range(4)]
        return Sn, -Sn[2]/Sn[0]+(Sn[1]/Sn[0])**2
    zn = mp.findroot(lambda t: z_n(t)[1],
                     (mp.mpf('.01102'), mp.mpf('.01103')))
    Sn, _ = z_n(zn)
    minusC = -Sn[3]/Sn[0]+(Sn[1]/Sn[0])**3
    print(n, mp.nstr(an,20), mp.nstr(zn,20), mp.nstr(hppx,20),
          mp.nstr(minusC,20), mp.nstr(minusC-hppx,20))


# Curvature-competition function D and its derivatives.
def x_hprime(t, n=100):
    ex=[mp.exp(-eta[i]*t) for i in range(n)]
    fx=mp.fsum(B[i]*ex[i] for i in range(n))
    f1x=mp.fsum(-eta[i]*B[i]*ex[i] for i in range(n))
    Fx=1-mp.fsum(B[i]/eta[i]*ex[i] for i in range(n))
    return f1x/Fx-fx**2/Fx**2

def x_hpp(t, n=100):
    ex=[mp.exp(-eta[i]*t) for i in range(n)]
    fx=mp.fsum(B[i]*ex[i] for i in range(n))
    f1x=mp.fsum(-eta[i]*B[i]*ex[i] for i in range(n))
    f2x=mp.fsum(eta[i]**2*B[i]*ex[i] for i in range(n))
    Fx=1-mp.fsum(B[i]/eta[i]*ex[i] for i in range(n))
    return f2x/Fx-3*fx*f1x/Fx**2+2*fx**3/Fx**3

def x_hppp(t, n=100):
    ex=[mp.exp(-eta[i]*t) for i in range(n)]
    fx=mp.fsum(B[i]*ex[i] for i in range(n))
    f1x=mp.fsum(-eta[i]*B[i]*ex[i] for i in range(n))
    f2x=mp.fsum(eta[i]**2*B[i]*ex[i] for i in range(n))
    f3x=mp.fsum(-eta[i]**3*B[i]*ex[i] for i in range(n))
    Fx=1-mp.fsum(B[i]/eta[i]*ex[i] for i in range(n))
    return f3x/Fx-4*fx*f2x/Fx**2-3*f1x**2/Fx**2+12*fx**2*f1x/Fx**3-6*fx**4/Fx**4

def z_moments(t, order=5, n=100):
    return [mp.fsum(AZ[i]*rho[i]**m*mp.exp(-rho[i]*t)
                    for i in range(n)) for m in range(order)]

def z_curv(t, n=100):
    s=z_moments(t,3,n)
    return (s[1]/s[0])**2-s[2]/s[0]

def z_curv_prime(t, n=100):
    s=z_moments(t,4,n)
    m1,m2,m3=[s[k]/s[0] for k in range(1,4)]
    return m3-3*m1*m2+2*m1**3

def z_curv_second(t, n=100):
    s=z_moments(t,5,n)
    m1,m2,m3,m4=[s[k]/s[0] for k in range(1,5)]
    return -m4+4*m1*m3+3*m2**2+6*m1**4-12*m1**2*m2

def Dfun(r):
    return z_curv(z-r)-z_curv(z+r)-(x_hprime(a+r)-x_hprime(a-r))

def Dprime(r):
    return -z_curv_prime(z-r)-z_curv_prime(z+r)-x_hpp(a+r)-x_hpp(a-r)

def Dsecond(r):
    return z_curv_second(z-r)-z_curv_second(z+r)-x_hppp(a+r)+x_hppp(a-r)

print("D_CONVEXITY_EXPLORATION")
print("a",mp.nstr(a,40))
print("z_star",mp.nstr(z,40))
print("t_aligned",mp.nstr(a+z,40))
print("G_star",mp.nstr(Gstar,40))
print("Dprime_at_zero",mp.nstr(2*Gstar,40))
rgrid=[z*mp.mpf(i)/500 for i in range(1,476)]
d2vals=[Dsecond(r) for r in rgrid]
print("Dsecond_scan_points",len(rgrid))
print("Dsecond_scan_fraction_interval",mp.nstr(rgrid[0]/z,10),mp.nstr(rgrid[-1]/z,10))
print("Dsecond_scan_min",mp.nstr(min(d2vals),30))
print("Dsecond_scan_min_fraction",mp.nstr(rgrid[d2vals.index(min(d2vals))]/z,25))
print("Dsecond_over_r_min",mp.nstr(min(d2vals[i]/rgrid[i] for i in range(len(rgrid))),30))
print("Dthird_at_zero",mp.nstr(mp.diff(Dsecond,mp.mpf("0")),30))
rrs=[z*mp.mpf(i)/500 for i in range(1,476)]
ds=[Dfun(r) for r in rrs]
changes=[(rrs[i],rrs[i+1]) for i in range(len(rrs)-1) if ds[i]*ds[i+1]<0]
print("D_sign_change_brackets",[(mp.nstr(x,18),mp.nstr(y,18)) for x,y in changes])
if changes:
    rd=mp.findroot(Dfun,changes[0])
    print("D_root",mp.nstr(rd,35))
    print("D_root_fraction",mp.nstr(rd/z,30))
dps=[Dprime(r) for r in rgrid]
dchanges=[(rgrid[i],rgrid[i+1]) for i in range(len(rgrid)-1) if dps[i]*dps[i+1]<0]
print("Dprime_sign_change_brackets",[(mp.nstr(x,18),mp.nstr(y,18)) for x,y in dchanges])
if dchanges:
    rmin=mp.findroot(Dprime,dchanges[0])
    print("Dprime_root",mp.nstr(rmin,35))
    print("D_at_minimum",mp.nstr(Dfun(rmin),30))
print("status exploratory_only_no_interval_arithmetic_no_infinite_tail_enclosure")


# Direct even-kernel B(s) exploration for the origin segment.
def x_h4(t,n=100):
    ex=[mp.exp(-eta[i]*t) for i in range(n)]
    f0=mp.fsum(B[i]*ex[i] for i in range(n))
    f1=mp.fsum(-eta[i]*B[i]*ex[i] for i in range(n))
    f2=mp.fsum(eta[i]**2*B[i]*ex[i] for i in range(n))
    f3=mp.fsum(-eta[i]**3*B[i]*ex[i] for i in range(n))
    f4=mp.fsum(eta[i]**4*B[i]*ex[i] for i in range(n))
    F0=1-mp.fsum(B[i]/eta[i]*ex[i] for i in range(n))
    return (f4/F0-(5*f0*f3+10*f1*f2)/F0**2
            +(20*f0**2*f2+30*f0*f1**2)/F0**3
            -60*f0**3*f1/F0**4+24*f0**5/F0**5)

def z_C3(t,n=100):
    S=z_moments(t,6,n)
    m=[None]+[S[k]/S[0] for k in range(1,6)]
    return (m[5]-5*m[1]*m[4]-10*m[2]*m[3]+20*m[1]**2*m[3]
            +30*m[1]*m[2]**2-60*m[1]**3*m[2]+24*m[1]**5)

def B_even(s):
    return -z_C3(z-s)-z_C3(z+s)-x_h4(a+s)-x_h4(a-s)

print("ORIGIN_B_DIRECT_EXPLORATION")
print("B0",mp.nstr(B_even(mp.mpf("0")),40))
for frac in ("0","0.001","0.005","0.01","0.02","0.05","0.1","0.2","0.3","0.4","0.5","0.75","0.9"):
    s=z*mp.mpf(frac)
    print("B_at_fraction",frac,mp.nstr(B_even(s),30))
for r0s in ("0.00001","0.00005","0.0001","0.0002","0.0005","0.001","0.002"):
    r0=mp.mpf(r0s)
    vals=[B_even(r0*i/100) for i in range(101)]
    print("B_scan",r0s,"min",mp.nstr(min(vals),30),"max",mp.nstr(max(vals),30),
          "min_at",mp.nstr(r0*vals.index(min(vals))/100,15))
print("STATUS: 100-mode, 60-digit exploratory truncation; not outward-rounded; spectral tails not enclosed.")
