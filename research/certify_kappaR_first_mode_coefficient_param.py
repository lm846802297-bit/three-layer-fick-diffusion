from mpmath import iv
import os
iv.dps = 55
I = iv.mpf
kap = I([os.environ["KLO"], os.environ["KHI"]])
layers = [
    (I(25)/66, I(1)/5),
    (I(4)/33, I(2)),
    (I(1)/2, I(1))
]

def determinant(k, kappa):
    q = iv.mpc(0, k)
    S = lambda x: (iv.exp(x)+iv.exp(-x))/2
    H = lambda x: (iv.exp(x)-iv.exp(-x))/2
    l, n = I(5)/66, I(8)/33
    C, S1 = S(l*q), H(l*q)
    c, s = S(n*q), H(n*q)
    U, V = S(q/2), H(q/2)
    y = C+I(4)/5/q*S1
    z = 5*S1+4/q*C
    L = c*y+2*s*z
    BL = s*y/2+c*z
    R = U+kappa/q*V
    BR = V+kappa/q*U
    return (L*BR+R*BL).imag

def root(kappa):
    lo, hi = I("2.4189"), I("2.4191")
    sign = 1 if determinant(lo, kappa).a > 0 else -1
    assert (sign*determinant(lo, kappa)).a > 0
    assert (sign*determinant(hi, kappa)).b < 0
    for _ in range(70):
        mid = (lo+hi)/2
        z = sign*determinant(mid, kappa)
        if z.a > 0:
            lo = mid
        elif z.b < 0:
            hi = mid
        else:
            raise ArithmeticError("uncertain eigenvalue root")
    return I([lo.a, hi.b])**2

lamlo = root(I(os.environ["KLO"]))
lamhi = root(I(os.environ["KHI"]))
lam = I([lamlo.a, lamhi.b])
k = iv.sqrt(lam)

def propagate(k, ctx):
    y, p, norm = ctx.mpf(1), ctx.mpf(4)/k, ctx.mpf(0)
    for layer, (width, inv_speed) in enumerate(layers):
        a, b = y, inv_speed*p
        angle = k*width*inv_speed
        cs, sn = ctx.cos(angle), ctx.sin(angle)
        norm += ((a*a+b*b)*width/2
                 +((a*a-b*b)*sn*cs/2+a*b*sn*sn)/(k*inv_speed))
        y, p = a*cs+b*sn, (b*cs-a*sn)/inv_speed
        if layer == 1:
            mid = y
    return mid, y, norm

mid, wall, norm = propagate(k, iv)
a1 = mid*(4-kap*wall)/(lam*norm)
print("lambda1", lam)
print("k", k)
print("midpoint trace", mid)
print("right-wall trace", wall)
print("modal norm", norm)
print("a1 interval", a1)
assert a1.a > 0
