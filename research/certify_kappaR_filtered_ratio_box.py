from mpmath import iv
from fractions import Fraction
from math import comb, factorial

iv.dps = 40
I = iv.mpf
KLO, KHI = I("3.999999999999"), I("4.000000000001")
kap = I(4)

def data(q, ctx):
    S = lambda x: (ctx.exp(x) + ctx.exp(-x)) / 2
    H = lambda x: (ctx.exp(x) - ctx.exp(-x)) / 2
    l, n = ctx.mpf(5) / 66, ctx.mpf(8) / 33
    C, S1 = S(l*q), H(l*q)
    c, s = S(n*q), H(n*q)
    U, V = S(q/2), H(q/2)
    y = C + ctx.mpf(4) / 5 / q * S1
    z = 5*S1 + 4/q*C
    L, BL = c*y + 2*s*z, s*y/2 + c*z
    R, BR = U + kap/q*V, V + kap/q*U
    return L, R, L*BR + R*BL

def spec(x):
    return data(iv.mpc(0, x), iv)[2].imag

def rs(x):
    return data(iv.mpc(0, x), iv)[1].real

def ls(x):
    return data(iv.mpc(0, x), iv)[0].real

def root_scalar(fun, x, y, kval):
    global kap
    kap = I(kval)
    lo, hi = I(x), I(y)
    z, z1 = fun(lo), fun(hi)
    sg = 1 if z.a > 0 else -1
    assert (sg*z).a > 0 and (sg*z1).b < 0, (x, y, z, z1, kval)
    for _ in range(70):
        mid = (lo + hi) / 2
        v = sg * fun(mid)
        if v.a > 0:
            lo = mid
        elif v.b < 0:
            hi = mid
        else:
            raise ArithmeticError("uncertain root")
    return I([lo.a, hi.b])**2

def root_box(fun, x, y, depends=True):
    if not depends:
        return root_scalar(fun, x, y, "4")
    z0 = root_scalar(fun, x, y, KLO)
    z1 = root_scalar(fun, x, y, KHI)
    return I([min(z0.a, z1.a), max(z0.b, z1.b)])

a = root_box(ls, "3.77267640109", "3.77267640111", False)
b = root_box(rs, "4.5", "4.6", True)
la = root_box(spec, "2.4189", "2.4191", True)
c = root_box(spec, "3.9", "4", True)
kap = I([KLO.a, KHI.b])
assert 0 < la.a < a.a and a.b < c.a and c.b < b.a
print("spectral enclosures a,b,lambda1,c:", a, b, la, c, flush=True)

from fractions import Fraction as Fr
dx, dt = Fr(7, 22), Fr(1, 2)
t0 = Fr(3, 2000)
assert dx/(2*t0) > 100 and 64*t0 < dx**2
assert ((dt**2-dx**2)/2
        - 540*t0**2*(1/dx+1/dt)
        - 6400*t0**3*(1/dx**2+1/dt**2) > Fr(67, 1000))

blocks = [
    (".0015", ".002", 90, 140, ".00002", "up"),
    (".002", ".004", 62, 92, ".00005", "up"),
    (".004", ".008", 35, 47, ".0001", "up"),
    (".008", ".014", 30, 30, ".0001", "up"),
    (".014", ".020", 30, 30, ".0001", "up"),
    (".020", ".025", 16, 16, ".0001", "up"),
    (".025", ".030", 16, 16, ".0001", "up"),
    (".030", ".039", 16, 16, ".00015", "critical"),
    (".039", ".060", 16, 16, ".0003", "down"),
    (".060", ".080", 16, 16, ".0002", "down"),
    (".080", ".100", 16, 16, ".0002", "down"),
    (".100", ".106", 16, 16, ".0001", "down"),
]

def setup(qx, Yr):
    Q = int(qx)
    assert Q-A >= XMIN
    delta = l+n if Yr else I(1)/2
    mx = Q+A
    U = 20*iv.exp(T1*mx**2-delta*(Q-A))*sum(
        comb(6, j)*mx**(6-j)*mom[j] for j in range(7))
    rr = iv.exp(-2*iv.pi*A/h)
    alias = 2*U*rr/(1-rr)
    M = 200 if T0 >= I(".020") else 500
    y = (M+1)*h
    rr = ((Q+y+h)/(Q+y))**6*iv.exp(-T0*(2*y*h+h*h))
    assert rr < 1
    tail = 20*h*iv.exp(T1*Q**2-delta*Q-T0*y*y)*(Q+y)**6/(1-rr)
    E = (alias+tail).b
    err = I([-E, E])
    data_rows = []
    for j in range(M+1):
        q = iv.mpc(Q, j*h)
        p = q*q
        L, R, D = data(q, iv)
        Y = R if Yr else L
        z = (1 if not j else 2)*h/iv.pi*Y/D*(p+la)
        z *= iv.exp(p*(T0-w))
        rho = iv.exp(p*st)
        expand = iv.exp(abs(p.real)*w)*abs(p)**(DEG+1)*w**(DEG+1)/factorial(DEG+1)
        powers = [p**k for k in range(DEG+1)]
        weights = [(p+c)**k for k in range(3)]
        data_rows.append((z, rho, powers, weights, [expand*abs(q0) for q0 in weights]))
    return data_rows, err

def build(Q, kind):
    rows, err = setup(Q, kind)
    return [[z, rho, [[p*q0 for p in powers] for q0 in weights], errs]
            for z, rho, powers, weights, errs in rows], err

def coeffs(rows, err):
    out = [[I(0) for _ in P] for _ in range(3)]
    rem = [I(0)]*3
    for row in rows:
        z, rho, table, est = row
        znew = z*rho
        row[0] = znew
        az = abs(znew)
        for i in range(3):
            rem[i] += az*est[i]
            for j, p in enumerate(table[i]):
                out[i][j] += (znew*p).real
    return out, [v+err.b for v in rem]

def evaluate(result, beta):
    out, rem = result
    a0, a1, a2 = out
    rows = [
        a0,
        [v-beta*u for u, v in zip(a0, a1)],
        [v-2*beta*u+beta**2*w0 for w0, u, v in zip(a0, a1, a2)]
    ]
    r0, r1, r2 = rem
    E = [r0, r1+abs(beta)*r0, r2+2*abs(beta)*r1+beta**2*r0]
    return [sum(p*b0 for p, b0 in zip(P, row))+I([-e.b, e.b])
            for row, e in zip(rows, E)]

import sys
selected = {int(x) for x in sys.argv[1:]}
for block_index, (lo, hi, qx, qt, step, mode) in enumerate(blocks):
    if selected and block_index not in selected:
        continue
    T0, T1, st = map(I, (lo, hi, step))
    N = (Fraction(hi)-Fraction(lo))/Fraction(step)
    assert N.denominator == 1
    N = int(N)
    w = st/2
    DEG = 6
    late = min(int(qx), int(qt)) < 30
    A = 8 if late else 10
    h = I(1)/(4 if late else 2)
    XMIN = min(int(qx), int(qt))-A if late else 20
    assert XMIN >= 8
    l, n = I(5)/66, I(8)/33
    mom = [iv.sqrt(iv.pi/T0)/2, 1/(2*T0)]
    for j in range(2, 7):
        mom.append((j-1)*mom[j-2]/(2*T0))
    P = [I(1)] + [
        I([0, (w**j).b]) if j % 2 == 0 else I([-(w**j).b, (w**j).b])
        for j in range(1, DEG+1)
    ]
    P = [p/factorial(j) for j, p in enumerate(P)]
    X, eX = build(qx, True)
    T, eT = build(qt, False)
    margin = I("1e60")
    for i in range(N):
        cx, ct = coeffs(X, eX), coeffs(T, eT)
        assert cx[0][0][0].a > 0
        beta = (cx[0][1][0]/cx[0][0][0]).mid
        x, u, v = evaluate(cx, beta)
        y, p, q = evaluate(ct, beta)
        assert x.a > 0, ("D+", lo, hi, i, x)
        if mode == "up":
            assert y.a > 0, ("N+", lo, hi, i, y)
            M = p/y-u/x
        elif mode == "down":
            M = y*u/x-p
        elif mode == "critical":
            assert y.a > 0, ("N+critical", lo, hi, i, y)
            M = v/x-q/y
        else:
            raise ValueError(mode)
        assert M.a > 0, ("shape", lo, hi, i, M)
        margin = min(margin, M.a)
    print("PASS", lo, hi, mode, "cells", N, "minimum margin", margin, flush=True)
