from fractions import Fraction
from functools import cache
from math import comb, factorial
from flint import acb, arb, ctx, fmpq

ctx.prec = 100
ZERO, ONE = arb(0), arb(1)

def rat(n, d=1):
    return arb(fmpq(n, d))

def dec(s):
    f = Fraction(s)
    return rat(f.numerator, f.denominator)

def seg(a, b):
    return dec(a).union(dec(b))

DELTA, DX = rat(2, 11), rat(7, 22)
L = seg("14.2330872273", "14.2330872276")
B = seg("4.57785945620680872", "4.57785945620680874")**2
C = seg("15.80112306464483282", "15.80112306464483284")
GROUND = seg("5.85153416378", "5.85153416390")
STEP, CUTOFF = 24, 8
NODES = [(rat(j, STEP), (-(rat(j, STEP)**2)).exp()*(1 if j == 0 else 2)
          /(arb.pi().sqrt()*STEP)) for j in range(STEP*CUTOFF+1)]

# Production continuation quadrature enclosure, including the edge multiplier.
def integration_error():
    a = rat(1, 3)
    strip_norm = 2*10**4*20**8*(a*a+rat(1, 25)).exp()
    alias = 2*strip_norm/((2*arb.pi()*a*STEP).exp()-1)
    tail = 2*10**4*20**8*dec("-60.8").exp()/dec("15.6")
    assert alias+tail < dec("0.0000002")
    print("QUADRATURE_ALIAS", alias, "TAIL", tail, "SUM", alias+tail, "RADIUS", dec("0.0000002"))
    return arb(0, dec("0.0000002"))
ERROR = integration_error()

def gaussian_poly(power, order, parameter):
    coeff = {}
    for i in range(power+1):
        for j in range(order+1):
            n = i+order+j+parameter
            if n % 2:
                continue
            k = n//2
            factor = Fraction((-1)**k*factorial(2*k), 4**k*factorial(k))
            factor *= comb(power, i)*comb(order, j)*2**(order-j)*(-2)**parameter
            exponent = order-j-i+parameter
            coeff[exponent] = coeff.get(exponent, 0)+factor
    return [(p, rat(c.numerator, c.denominator)) for p,c in coeff.items() if c]

MOMENTS = [gaussian_poly(0, k, 0) for k in range(4)]

def reflection(length, p, speed, real_decay):
    if not speed > 0 or length*real_decay > 32:
        eps = (-length*real_decay).exp().upper()
        return acb(arb(0, eps), arb(0, eps))
    return (-length*p/speed).exp()

def levy_log(p, speed, decay):
    h = speed/p
    h2 = h*h
    w = (1-rat(4,5)*h)/(1+rat(4,5)*h)
    v = (1-4*h)/(1+4*h)
    e1 = reflection(rat(5,33), p, speed, decay)
    e2 = reflection(rat(16,33), p, speed, decay)
    e3 = reflection(ONE, p, speed, decay)
    x = w*e1
    n1 = 1-rat(9,11)*x
    v2 = (x-rat(9,11))/n1*e2
    lz = (-rat(16,5)*h/(1+4*h)).log1p()+((B-L)*h2/(1+L*h2)).log1p()
    lz += (-rat(9,11)*x).log1p()+v2.log1p()-(v*e3).log1p()
    return lz, h, h2, n1, v2, v*e3

def cdf_factor(theta, p, beta, decay):
    lz, inv_q, inv_q2, n1, y2, y3 = levy_log(p, beta, decay)
    n_full = n1*(1+y2/3)*(1-(rat(1,3)+y2)/(1+y2/3)*y3)
    x_factor = (1+GROUND*inv_q2)*(1+y3)/((1+rat(4,5)*inv_q)*(1+B*inv_q2)*n_full)
    return (theta*lz).exp()*x_factor

def q_edge(theta, t, rate):
    """Outward Arb enclosure of Q_{rate,theta}(t)=R''; uses t^2 S''=-t^2 Q."""
    beta = t.sqrt()
    u = (DX+theta*DELTA)/(2*beta)
    decay = (u.lower()/beta.upper()).lower()
    a = [sum((v*u**k for k,v in coefs), ZERO) for coefs in MOMENTS]
    b = [ZERO]*4
    total_rate = C+rate
    for y, weight in NODES:
        p = acb(u, y)
        centered = acb(-y*y, 2*u*y)
        factor = cdf_factor(theta, p, beta, decay)
        denominator = p*p+total_rate*t
        one_minus = rate*t/denominator
        inc_a = weight*(factor-1)
        inc_b = weight*factor*one_minus
        for k in range(4):
            a[k] += inc_a.real
            b[k] += inc_b.real
            inc_a *= centered
            inc_b *= centered
    a = [v+ERROR for v in a]
    b = [v+ERROR for v in b]
    if not a[0] > 0:
        return None
    j = [x/a[0] for x in a]
    m = [x/a[0] for x in b]
    first = m[1]-j[1]*m[0]
    second = m[2]-2*j[1]*first-j[2]*m[0]
    # Stored moments are for S=(F-I)/F=-R; second=t^2*S''.
    return -second/(t*t)

# Characteristic functions used to re-enclose the four band edges.
def mat(k, length, diffusivity):
    sd = diffusivity.sqrt()
    z = k*length/sd
    cc, ss = z.cos(), z.sin()
    return ((cc, ss/(sd*k)), (-sd*k*ss, cc))

def mm(A, Bm):
    return tuple(tuple(sum(A[i][q]*Bm[q][j] for q in range(2)) for j in range(2)) for i in range(2))

def right_char(k):
    return (k/2).cos()+4*(k/2).sin()/k

def left_char(k):
    M = mm(mat(k, rat(4,33), rat(1,4)), mat(k, rat(25,66), rat(25)))
    return M[0][0]+4*M[0][1]

def root_interval(fun, lo, hi, name):
    flo, fhi = fun(dec(lo)), fun(dec(hi))
    assert flo*fhi < 0, (name, flo, fhi)
    print("ROOT", name, "[", lo, ",", hi, "] signs", flo, fhi)
    return seg(lo, hi)

# Outward rational brackets for the required right/left roots.
K_R2 = root_interval(right_char, "10.17397018820454088", "10.17397018820454089", "k_R2")
K_R3 = root_interval(right_char, "16.1923272064458408427", "16.1923272064458408429", "k_R3")
K_L2 = root_interval(left_char,  "13.2572484102734604167", "13.2572484102734604170", "k_L2")
K_L3 = root_interval(left_char,  "25.7675146610676651429", "25.7675146610676651434", "k_L3")
RHO2 = K_R2*K_R2-C
RHO3 = K_R3*K_R3-C
SIGMA2 = K_L2*K_L2-C
SIGMA3 = K_L3*K_L3-C
print("SPECTRAL_EDGES", "rho2", RHO2, "sigma2", SIGMA2, "rho3", RHO3, "sigma3", SIGMA3)

R11 = seg("0.8004954257708927536", "0.8004954257708927538")
D11 = ONE-R11

def elasticity_equation(r):
    return ((r**rat(-29,10)-1)*rat(11,5)**2/(r**rat(-11,5)-1)**2)-11
assert elasticity_equation(dec("0.8004954257708927536")) < 0
assert elasticity_equation(dec("0.8004954257708927538")) > 0
print("D11", D11)

A_EDGES = [RHO3+(SIGMA3-RHO3)*rat(i,8) for i in range(9)]

def partition_bound(theta, t):
    q2 = q_edge(theta, t, RHO2)
    if q2 is None:
        return None
    q_edges = [q_edge(theta, t, a) for a in A_EDGES]
    if any(q is None for q in q_edges):
        return None
    if not q_edges[0] > 0:
        return None
    positive = ZERO
    for i in range(8):
        width = A_EDGES[i+1]-A_EDGES[i]
        positive += q_edges[i]/(A_EDGES[i]*t)*(1-(-width*t).exp())
    neg_q2 = (-q2).max(ZERO)
    negative = neg_q2/(RHO2*D11*t)*(1-(-(SIGMA2-RHO2)*D11*t).exp())
    return positive-negative, positive, negative, q2, q_edges


def point_tests():
    for ths, ts in [("1", ".01103"), (".5", ".01103"), (".1", ".01103"),
                    ("1", ".014"), ("1", ".01769"), ("0", ".01103")]:
        th, t = dec(ths), dec(ts)
        out = partition_bound(th, t)
        if out is None:
            print("POINT", ths, ts, "UNRESOLVED")
        else:
            p, plus, minus, q2, qs = out
            print("POINT", ths, ts, "P", p, "positive", plus, "negative", minus, "Qrho2", q2,
                  "Qrho3", qs[0], "Qsigma3", qs[-1])

if __name__ == "__main__":
    point_tests()

# Sturm phase checks identify the indexed roots, not just local sign brackets.
def interface_phase(a, ratio):
    sn, cs = a.sin(), a.cos()
    return a+((ratio-1)*sn*cs/(cs**2+ratio*sn**2)).atan()

def phase_right(k):
    return k/2-(4/k).atan()

def phase_left(k):
    a = 5*k/66-(4/(5*k)).atan()
    return interface_phase(a, 10)+8*k/33

def verify_phase_indices():
    pi = arb.pi()
    checks = [
        (phase_right(K_R2.lower()), phase_right(K_R2.upper()), 3*pi/2, "right-2"),
        (phase_right(K_R3.lower()), phase_right(K_R3.upper()), 5*pi/2, "right-3"),
        (phase_left(K_L2.lower()), phase_left(K_L2.upper()), 3*pi/2, "left-2"),
        (phase_left(K_L3.lower()), phase_left(K_L3.upper()), 5*pi/2, "left-3"),
    ]
    for lo, hi, target, name in checks:
        assert lo < target < hi, (name, lo, hi, target)
        print("PHASE", name, "[", lo, ",", hi, "] target", target)

verify_phase_indices()

# Uniform bound for the exact transfer defect on the complex Gaussian strip.
T0 = dec("0.01103")
TMAX = dec("0.017690987000")
U_MIN = DX/(2*TMAX.sqrt())
R_MIN = U_MIN-rat(1,3)
B_MIN = (C+RHO2)*T0
A_MAX = SIGMA3
assert B_MIN > R_MIN**2
TRANSFER_DEFECT_BOUND = A_MAX*TMAX.sqrt()/(2*R_MIN*(C+A_MAX).sqrt())
assert TRANSFER_DEFECT_BOUND < 2
print("TRANSFER_DEFECT_STRIP_BOUND", TRANSFER_DEFECT_BOUND)