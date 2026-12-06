from mpmath import iv
from math import comb
import os
iv.dps = 55
I = iv.mpf
KLO, KHI = I(os.environ["KLO"]), I(os.environ["KHI"])
kap = I(4)
l, n = I(5)/66, I(8)/33

def data(q, kappa):
    S = lambda x: (iv.exp(x)+iv.exp(-x))/2
    H = lambda x: (iv.exp(x)-iv.exp(-x))/2
    C, S1 = S(l*q), H(l*q)
    c, s = S(n*q), H(n*q)
    U, V = S(q/2), H(q/2)
    y = C + I(4)/5/q*S1
    z = 5*S1 + 4/q*C
    L, BL = c*y+2*s*z, s*y/2+c*z
    R, BR = U+kappa/q*V, V+kappa/q*U
    Rk, BRk = V/q, U/q
    D, Dk = L*BR+R*BL, L*BRk+Rk*BL
    return L, R, D, Rk, Dk

def det_im(k, kappa):
    return data(iv.mpc(0, k), kappa)[2].imag

def root(kappa):
    lo, hi = I("2.4189"), I("2.4191")
    sg = 1 if det_im(lo, kappa).a > 0 else -1
    assert (sg*det_im(lo, kappa)).a > 0 and (sg*det_im(hi, kappa)).b < 0
    for _ in range(90):
        mid = (lo+hi)/2
        v = sg*det_im(mid, kappa)
        if v.a > 0:
            lo = mid
        elif v.b < 0:
            hi = mid
        else:
            raise ArithmeticError("uncertain root")
    return I([lo.a, hi.b])**2

lam0 = root(I(4))
lamlo, lamhi = root(KLO), root(KHI)
dlam = I([lamlo.a-lam0.b, lamhi.b-lam0.a])
dkap = I([KLO.a-I(4).b, KHI.b-I(4).a])
print("lambda0", lam0, "delta_lambda", dlam, flush=True)

Q, h, M, t = 16, I(1)/4, 400, I(".106")
N0 = I(0)
Sl = I(0)
Sk = I(0)
residual = I(0)
maxd = I(0)
maxz = I(0)
for j in range(M+1):
    q = iv.mpc(Q, j*h)
    p = q*q
    L, R, D, Rk, Dk = data(q, I(4))
    weight = (1 if j == 0 else 2)*h/iv.pi
    U0 = weight*iv.exp(p*t)*L/D*(p+lam0)
    z = dlam/(p+lam0)
    d = dkap*Dk/D
    N0 += U0.real
    Sl += (U0/(p+lam0)).real
    Sk += (-U0*Dk/D).real
    res = d*(d-z)/(1+d)
    residual += abs(U0)*abs(res)
    maxd = max(maxd, abs(d).b)
    maxz = max(maxz, abs(z).b)

A, XMIN = 8, 8
delta = I(7)/22
mx, yend = Q+A, (M+1)*h
mom = [iv.sqrt(iv.pi/t)/2, 1/(2*t)]
for j in range(2, 7):
    mom.append((j-1)*mom[j-2]/(2*t))
U = 20*iv.exp(t*mx**2-delta*(Q-A))*sum(
    comb(6, j)*mx**(6-j)*mom[j] for j in range(7))
rr = iv.exp(-2*iv.pi*A/h)
alias = 2*U*rr/(1-rr)
rr = ((Q+yend+h)/(Q+yend))**6*iv.exp(-t*(2*yend*h+h*h))
assert rr < 1
tail = 20*h*iv.exp(t*Q**2-delta*Q-t*yend**2)*(Q+yend)**6/(1-rr)
contour_error = 2*(alias+tail)
assert maxd < I("1e-6") and maxz < I("1e-6")

N = (N0 + dlam*Sl + dkap*Sk
     + I([-residual.b, residual.b])
     + I([-contour_error.b, contour_error.b]))
print("base N0", N0, flush=True)
print("signed sensitivities dN/dlambda, dN/dkappa", Sl, Sk, flush=True)
print("residual abs sum", residual, flush=True)
print("contour error", contour_error, flush=True)
print("max |d|, |z|", maxd, maxz, flush=True)
print("N(0.106) interval for kappa_R box", N, flush=True)
assert N.b < 0
print("PASS N(0.106)<0")
