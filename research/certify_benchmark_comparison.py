"""All positive times for the fixed equal-resistance, kappa=4 benchmark.

X and T denote the two tilted waiting laws in the first-inversion reduction.
The optical factors and bounds are derived in the accompanying manuscript.
"""
from fractions import Fraction
from math import factorial

from mpmath import iv

from certify_theta_one_edge import I, geometry, hull, omitted_tail, rational
from manuscript_modes import full_modes, propagate, root_box

MODE_COUNT = 112


def short_time():
    t = I(1)/400
    dx, dt = I(7)/22, I(1)/2
    lengths = [I(5)/66, I(8)/33, I(1)/2]
    def optical_errors(distance, alpha, numerator_layers):
        z = distance/(3*t)
        reflections = [iv.exp(-2*d*z) for d in lengths]
        whole = (1+reflections[0])*(1+reflections[1])*(1+reflections[2])-1
        part = I(1)
        for k in numerator_layers:
            part *= 1+reflections[k]
        # b <= 21, l >= 5 and b > l for both channels.
        assert whole < 1 and z*z > 21
        rational_error = 16/(z*z-21)
        relative = alpha/z + rational_error + (1+rational_error)*(part-1+whole)/(1-whole)
        # On |w-t| <= t/2, sqrt(|w|/Re w) <= (4/3)^(1/4).
        error = (I(4)/3)**(I(1)/4)*relative
        assert error < 1
        # For the optical factor of f_i+(b_i-c)F_i on |w-t| <= t/4.
        w = 5*t/4
        kernel_error = error+((w/2+21*w*w)*(1+error)+4*w*w*error/t)/(distance**2/4)
        assert kernel_error < 1
        return -iv.log(1-error), -iv.log(1-kernel_error)
    xerr, xker = optical_errors(dx, I(4)/5, [2])
    terr, tker = optical_errors(dt, I(4), [0,1])
    gap = dt**2-dx**2
    gap_lo = gap/2-8*t*(xerr+terr)
    growth = gap/4-4*t*(xker+tker)
    concavity = gap/2-32*t*(xker+tker)
    assert gap_lo > 0 and growth > 0 and concavity > 0
    print("PASS 0<t<=1/400: |log g_i| and |log k_i| upper bounds", xerr,terr,xker,tker)
    print("lower bounds t^3(h_X'-h_T'), t^2(log r)', -t^3(log r)''",gap_lo,growth,concavity)


def spectra():
    modes = full_modes(geometry, MODE_COUNT)
    l, c = (m[0] for m in modes[:2])
    a = root_box(lambda k, ctx: propagate(k, ctx, geometry)[1], (3.7, 3.8))**2
    b = root_box(lambda k, ctx: ctx.cos(k/2)+4*ctx.sin(k/2)/k, (4.5, 4.6))**2
    assert iv.sqrt(a)*I(5)/66 < iv.pi/2 and iv.sqrt(a)*I(8)/33 < iv.pi
    assert iv.pi < iv.sqrt(b) < 2*iv.pi
    assert 5 < l < a < c < b < 21 and 2*b < l*c
    def amplitudes(half, right):
        raw = [8*mid*(wall if right else 1)/norm for _, mid, wall, norm in modes]
        normal = raw[1]*(1-c/l)/(c*(1-c/half))
        assert normal > 1
        return [v*(1-lam/l)*(1-lam/c)/((1-lam/half)*normal)
                for v,(lam,*_) in zip(raw[2:],modes[2:])]
    rx, rt = amplitudes(b, False), amplitudes(a, True)
    rates = [m[0]-c for m in modes[2:]]
    assert I("2.4")*MODE_COUNT**2 > 2*b+1
    assert 0 < rx[0] < rt[0]
    l, mid, wall, norm = modes[0]
    c1 = 4*mid*(1-wall)/(l*norm)
    assert I(".08360") < c1 < I(".08361")
    physical = [4*mid*(1-wall)/(lam*norm) for lam,mid,wall,norm in modes]
    for endpoint, sign in [(".06411105444155",1),(".06411105444156",-1)]:
        t = I(endpoint)
        partial = -sum(v*iv.exp(-row[0]*t) for v,row in zip(physical,modes))
        # For n>112 the trace bound gives |c_n|<40. Successive Gaussian
        # bounds have ratio <1/2; the static difference is exactly zero.
        lb = I("2.4")
        assert iv.exp(-lb*(2*MODE_COUNT+1)*t) < I(1)/2
        assert sign*partial > 80*iv.exp(-lb*MODE_COUNT**2*t)
    print("PASS fixed static-tie Delta: c1 in (0.08360,0.08361); signs +,- at",
          "0.06411105444155 and 0.06411105444156")
    return c, a-c, b-c, rates, rx, rt


def jet_table(rates, rx, rt, degree):
    """Coefficients of the exponentials for F and its derivatives."""
    return [(r, [[-w/r*(-r)**j for j in range(degree+1)] for w in (x,t)])
            for r,x,t in zip(rates,rx,rt)]


def compact_jet(table, tails, lo, hi, degree=6):
    """Sum midpoint coefficients before bounding time variation and spectral tails."""
    order = 3
    m, rad = (lo+hi)/2, (hi-lo)/2
    mid = [[I(0)]*(order+degree) for _ in range(2)]
    rem = [[I(0)]*(order+1) for _ in range(2)]
    for rate, pair in table:
        exp_mid, exp_left = iv.exp(-rate*m), iv.exp(-rate*lo)
        for k, coeff in enumerate(pair):
            for j in range(order+degree):
                mid[k][j] += coeff[j]*exp_mid
            for j in range(order+1):
                rem[k][j] += abs(coeff[j+degree])*exp_left
    jets = []
    for values,error in zip(mid,rem):
        values[0] += 1
        jet = []
        for j in range(order+1):
            radius = error[j]*rad**degree/factorial(degree)
            radius += sum(abs(values[j+i])*rad**i/factorial(i) for i in range(1,degree))
            jet.append(values[j]+I([-1,1])*radius+tails[j])
        jets.append(jet)
    return jets


def tests(jets, alpha, beta, scale):
    """For late jets, F is unscaled and its derivatives are divided by exp(-eta*t).

    With z=exp(-eta*t), the returned gap, W and W' are divided by z.
    On compact cells set scale=1 and supply ordinary jets.
    """
    (X,x,xp,xpp), (T,f,fp,fpp) = jets
    n, d = scale*f+alpha*T, scale*x+beta*X
    np, dp = fp+alpha*f, xp+beta*x
    npp, dpp = fpp+alpha*fp, xpp+beta*xp
    wr, dw = np*d-n*dp, npp*d-n*dpp
    gap = (xp*X-scale*x*x)*T*T-(fp*T-scale*f*f)*X*X
    log_curvature = (n*npp-scale*np*np)*d*d-(d*dpp-scale*dp*dp)*n*n
    return X, T, d, gap, wr, dw, n, log_curvature


def compact(c, alpha, beta, rates, rx, rt):
    degree = 6
    table = jet_table(rates,rx,rt,3+degree)
    def point(t):
        tt = rational(t)
        return tests(compact_jet(table,[omitted_tail(i,tt,c,MODE_COUNT) for i in range(4)],tt,tt),
                     alpha,beta,I(1))
    def cover(a, b, which, check_log, depth=0):
        lo, hi = rational(a), rational(b)
        tails = [omitted_tail(i,lo,c,MODE_COUNT) for i in range(4)]
        X,T,d,gap,wr,dw,_,curv = tests(compact_jet(table,tails,lo,hi),alpha,beta,I(1))
        condition = {"rising":wr, "peak":-dw, "falling":-wr}[which]
        if X>0 and T>0 and d>0 and gap>0 and condition>0 and (not check_log or curv<0):
            return 1
        assert depth < 28, (a,b,which)
        m = (a+b)/2
        return cover(a,m,which,check_log,depth+1)+cover(m,b,which,check_log,depth+1)
    joins = list(map(Fraction, (".0025",".033",".036",".105",".2")))
    counts = [cover(a,b,test,b<=Fraction(".105"))
              for a,b,test in zip(joins,joins[1:],("rising","peak","falling","falling"))]
    print("PASS F_X,F_T,denominator and reverse-hazard gap positive on [0.0025,0.2].")
    print("PASS log-curvature numerator strictly negative on [0.0025,0.105].")
    print("Wronskian positive, derivative negative, Wronskian negative; interval counts",counts)
    for i, (ax,bx) in enumerate([(".03438558099586",".03438558099587"),
                                 (".10462124427262",".10462124427264")]):
        col = 4 if i==0 else 6
        left, right = point(Fraction(ax))[col], point(Fraction(bx))[col]
        assert left > 0 and right < 0
        print("PASS", ("only maximum","only zero")[i], "in", ax, bx, "endpoint signs",left,right)


def late(c, alpha, beta, rates, rx, rt):
    t, eta = I(1)/5, rates[0]
    table = jet_table(rates,rx,rt,3)
    z = hull(I(0),iv.exp(-eta*t))
    jets = [[omitted_tail(i,t,c+eta,MODE_COUNT) for i in range(4)] for _ in range(2)]
    for j,(rate,pair) in enumerate(table):
        factor = I(1) if j==0 else hull(I(0),iv.exp(-(rate-eta)*t))
        for values,coeff in zip(jets,pair):
            for i in range(4):
                values[i] += factor*coeff[i]
    for jet in jets:
        jet[0] = 1+z*jet[0]
    X,T,d,gap,wr,_,n,_ = tests(jets,alpha,beta,z)
    assert X>0 and T>0 and d>0 and gap>0 and wr<0 and n<0
    print("PASS t>=0.2, after division by exp(-eta*t): curvature numerator",gap,
          "Wronskian",wr)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    short_time()
    data = spectra()
    compact(*data)
    late(*data)
