from mpmath import iv
import os
from math import factorial
iv.dps = 55
I = iv.mpf
kap = I([os.environ["KLO"], os.environ["KHI"]])
l, n = I(5)/66, I(8)/33

def data(q):
    S = lambda x: (iv.exp(x)+iv.exp(-x))/2
    H = lambda x: (iv.exp(x)-iv.exp(-x))/2
    C, S1 = S(l*q), H(l*q)
    c, s = S(n*q), H(n*q)
    U, V = S(q/2), H(q/2)
    y = C+I(4)/5/q*S1
    z = 5*S1+4/q*C
    L, BL = c*y+2*s*z, s*y/2+c*z
    R, BR = U+kap/q*V, V+kap/q*U
    D = L*BR+R*BL
    return 4*R-kap*L, D

Q, h, M, A = 16, I(1)/4, 400, 8
d = I(7)/22
def contour_error(tlo, thi, power):
    low, high, C = Q-A, Q+A, I(100)
    mom = [iv.sqrt(iv.pi/tlo)/2, 1/(2*tlo)]
    for k in range(2, 3):
        mom.append((k-1)*mom[k-2]/(2*tlo))
    poly = sum(
        __import__("math").comb(power, k)*Q**(power-k)*mom[k]
        for k in range(power+1))
    U = C*iv.exp(thi*high**2-d*low)*poly
    r = iv.exp(-2*iv.pi*A/h)
    alias = 2*U*r/(1-r)
    Y = (M+1)*h
    ratio = iv.exp(-tlo*(2*Y*h+h*h))
    tail = 2*h*C*iv.exp(thi*Q**2-d*Q-tlo*Y**2)*(Q+Y)**power/(1-ratio)
    return alias+tail

def jets(tlo, thi):
    rad = (thi-tlo)/2
    tm = (thi+tlo)/2
    DEG = 6
    out, der = [I(0)]*(DEG+1), [I(0)]*(DEG+1)
    rem0, rem1 = I(0), I(0)
    for j in range(M+1):
        q = iv.mpc(Q, j*h)
        p = q*q
        N, D = data(q)
        z = (1 if j == 0 else 2)*2*h/iv.pi*iv.exp(p*tm)*N/(q*q*D)
        ab = abs(p)
        e = ab*rad
        fact = iv.exp(e)
        rem0 += abs(z)*e**(DEG+1)*fact/factorial(DEG+1)
        rem1 += abs(z*p)*e**(DEG+1)*fact/factorial(DEG+1)
        power = I(1)
        for k in range(DEG+1):
            out[k] += (z*power).real
            der[k] += (z*p*power).real
            power *= p
    P = [I(1)]+[
        I([-rad.b, rad.b])**k/factorial(k) for k in range(1, DEG+1)]
    val = sum(c*x for c, x in zip(out, P))
    deriv = sum(c*x for c, x in zip(der, P))
    err0 = contour_error(tlo, thi, 0)+rem0
    err1 = contour_error(tlo, thi, 1)+rem1
    return (val+I([-err0.b, err0.b]),
            deriv+I([-err1.b, err1.b]))

for tlo, thi in [
    (".0640", ".06405"),
    (".06405", ".06410"),
    (".06410", ".06415"),
    (".06415", ".06420")
]:
    Dp, der = jets(I(tlo), I(thi))
    print(tlo, thi, "Delta", Dp, "Delta prime", der, flush=True)
    assert der.b < 0
print("PASS Delta is strictly decreasing on [0.064,0.0642]")
