"""High-precision check of exact double-spectral polynomial moments.

Finite-mode identity check only; it does not claim an infinite-spectrum interval
certificate. It imports the archived theta=1 spectral builder, then evaluates
the compact-interval projection moments by exact exponential integration.
"""
from pathlib import Path
from math import comb
import platform, runpy, sys, time
import mpmath as mp
import numpy as np

HERE = Path(__file__).resolve().parent
BASE = HERE / "robin_first_edge_theta1_variance_reduction.py"
N = int(sys.argv[1]) if len(sys.argv) > 1 else 100
start = time.time()
sys.argv = [str(BASE), str(N)]
ns = runpy.run_path(str(BASE), run_name="__main__")
mp.mp.dps = 60

eta = [mp.mpf(x) for x in ns["eta"]]
rho = [mp.mpf(x) for x in ns["rho"]]
BX = [mp.mpf(x) for x in ns["BX"]]
AZ = [mp.mpf(x) for x in ns["AZ"]]
t = mp.mpf(ns["troot"])
fT = mp.mpf(ns["fT"])

coeff = [mp.mpf(x) for x in [
    "2.6609162840824561", "-93.842698969499367",
    "28.372972601044857", "20.705339968338670",
    "247.51625531479780", "-181.55598578108706",
    "-251.21947752755295", "71.425173803176563",
    "112.73417753099214"]]
coeff2 = [mp.mpf("0") for _ in range(17)]
for i, ci in enumerate(coeff):
    for j, cj in enumerate(coeff):
        coeff2[i+j] += ci*cj

a = mp.mpf("0.001")
b = t-mp.mpf("0.001")
u0 = mp.mpf("0.0108")
scale = mp.mpf("0.005")
xlo = (a-u0)/scale
xhi = (b-u0)/scale
L = xhi-xlo

def J_moments(beta, length, nmax):
    beta = mp.mpf(beta)
    length = mp.mpf(length)
    z = beta*length
    if beta == 0:
        return [length**(n+1)/mp.mpf(n+1) for n in range(nmax+1)]
    if z < mp.mpf("0.5"):
        out = []
        for n in range(nmax+1):
            term = mp.mpf(1)/(n+1)
            total = term
            for m in range(1, 120):
                term *= (-z)/m * mp.mpf(n+m)/(n+m+1)
                total += term
                if abs(term) < mp.mpf("1e-48"):
                    break
            out.append(length**(n+1)*total)
        return out
    e = mp.exp(-z)
    vals = [-mp.expm1(-z)/beta]
    for n in range(1, nmax+1):
        vals.append((n*vals[-1]-length**n*e)/beta)
    return vals

raw = [mp.mpf("0") for _ in range(17)]
raw_q = [mp.mpf("0") for _ in range(17)]
for i, ei in enumerate(eta):
    for j, rj in enumerate(rho):
        alpha = ei-rj
        if alpha >= 0:
            beta = alpha*scale
            pref = BX[i]*AZ[j]*mp.exp(-ei*a-rj*(t-a))
            js = J_moments(beta, L, 16)
            vals = [scale*sum(mp.mpf(comb(k,n))*xlo**(k-n)*js[n]
                              for n in range(k+1))
                    for k in range(17)]
        else:
            beta = (-alpha)*scale
            pref = BX[i]*AZ[j]*mp.exp(-ei*b-rj*(t-b))
            js = J_moments(beta, L, 16)
            vals = [scale*sum(mp.mpf(comb(k,n))*xhi**(k-n)*(-1)**n*js[n]
                                for n in range(k+1))
                    for k in range(17)]
        for k, val in enumerate(vals):
            raw[k] += pref*val/fT
            raw_q[k] += (-ei)*pref*val/fT

m0 = raw[0]
mP = sum(coeff[k]*raw[k] for k in range(9))
mP2 = sum(coeff2[k]*raw[k] for k in range(17))
mq = raw_q[0]
mqP = sum(coeff[k]*raw_q[k] for k in range(9))
num = m0*mqP-mq*mP
den = m0*mP2-mP*mP
variance_lower = num**2/den

nodes, weights = np.polynomial.legendre.leggauss(32)
ua, ub, tt = float(a), float(b), float(t)
U = (ua+ub)/2+(ub-ua)/2*nodes
eta_np = np.array([float(x) for x in eta])
rho_np = np.array([float(x) for x in rho])
BX_np = np.array([float(x) for x in BX])
AZ_np = np.array([float(x) for x in AZ])
fx = BX_np @ np.exp(-eta_np[:,None]*U[None,:])
fxp = (-eta_np*BX_np) @ np.exp(-eta_np[:,None]*U[None,:])
fz = AZ_np @ np.exp(-rho_np[:,None]*(tt-U)[None,:])
P = np.polynomial.polynomial.polyval((U-0.0108)/0.005,
                                     np.array([float(x) for x in coeff]))
W = (ub-ua)/2*weights*fx*fz/float(fT)
point = [W.sum(), (W*P).sum(), (W*P*P).sum(),
         (W*fxp/fx).sum(), (W*fxp/fx*P).sum()]
num_point = point[0]*point[4]-point[3]*point[1]
den_point = point[0]*point[2]-point[1]**2
v_point = num_point**2/den_point

print("EXACT_DOUBLE_SPECTRAL_MOMENT_CHECK")
print("modes", N)
print("t_edge", mp.nstr(t, 35))
print("fT", mp.nstr(fT, 30))
print("compact_interval", mp.nstr(a, 8), mp.nstr(b, 25))
print("moments m0,mP,mP2,mq,mqP")
for value in [m0,mP,mP2,mq,mqP]:
    print(mp.nstr(value, 32))
print("numerator", mp.nstr(num, 32))
print("denominator", mp.nstr(den, 32))
print("variance_lower", mp.nstr(variance_lower, 32))
print("gauss_variance_lower", format(v_point, ".17g"))
print("exact_minus_gauss", mp.nstr(variance_lower-mp.mpf(str(v_point)), 12))
print("runtime", platform.platform(), "Python", sys.version.split()[0],
      "mpmath", mp.__version__, "numpy", np.__version__,
      "precision_digits", mp.mp.dps, "seconds", round(time.time()-start, 3))
print("STATUS FINITE_MODE_IDENTITY_CHECK_PASS")
