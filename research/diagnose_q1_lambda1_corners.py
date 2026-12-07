from fractions import Fraction as F
from itertools import product
import mpmath as mp, platform, sys

mp.mp.dps = 50
EPS = F(1, 10**10)
BASE = (F(25), F(1,4), F(1), F(25,66), F(4))

def mat(k, h, D):
    q = k*h/mp.sqrt(D)
    c, s = mp.cos(q), mp.sin(q)
    return ((c, s/(mp.sqrt(D)*k)), (-mp.sqrt(D)*k*s, c))

def mm(A, B):
    return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2))
                       for j in range(2)) for i in range(2))

def residual(k, D1, D2, D3, z, kL, kR):
    M = mm(mat(k, mp.mpf("0.5"), D3),
           mm(mat(k, mp.mpf("0.5")-z, D2), mat(k, z, D1)))
    y = M[0][0] + kL*M[0][1]
    p = M[1][0] + kL*M[1][1]
    return p + kR*y

rows = []
for signs in product((-1,1), repeat=6):
    D1,D2,D3,z,kL = (b*(1+s*EPS) for b,s in zip(BASE,signs[:5]))
    nu = signs[5]*EPS
    RL = 1/kL + z/D1 + (F(1,2)-z)/D2
    kR = 1/(RL*(1+nu)/(1-nu) - 1/(2*D3))
    vals = tuple(mp.mpf(x.numerator)/x.denominator
                 for x in (D1,D2,D3,z,kL,kR))
    root = mp.findroot(lambda k: residual(k,*vals),
                       (mp.mpf("2.418"),mp.mpf("2.420")))
    rows.append((root**2, signs, root, kR))

lo = min(rows, key=lambda x:x[0])
hi = max(rows, key=lambda x:x[0])
print("corners", len(rows))
print("lambda1_min_corner", mp.nstr(lo[0],45), "signs", lo[1])
print("lambda1_max_corner", mp.nstr(hi[0],45), "signs", hi[1])
print("corner_spread", mp.nstr(hi[0]-lo[0],30))
print("kappaR_at_minmax", mp.nstr(lo[3],25), mp.nstr(hi[3],25))
print("runtime", sys.version.split()[0], platform.platform())
