"""Ball enclosures of the scaled Robin wall transforms, with no root solves.

The integration line passes through the optical saddle. Analytic Gaussian
moments are removed before interval quadrature. See the renewal history certificate.
"""
from fractions import Fraction
from functools import cache
from math import comb, factorial

from flint import acb, arb, ctx, fmpq

ctx.prec = 100
ZERO, ONE = arb(0), arb(1)
@cache
def rat(n, d=1):
    return arb(fmpq(n, d))

def box(a, b):
    return a.union(b)

def dec(s):
    f = Fraction(s)
    return rat(f.numerator, f.denominator)

def segment(a,b):
    return box(dec(a),dec(b))

DELTA, DX = rat(2,11), rat(7,22)
# Existing certified intervals, rounded outwards; no candidate root is used.
L = segment("14.2330872273","14.2330872276")
B = segment("4.57785945620680872","4.57785945620680874")**2
C = segment("15.80112306464483282","15.80112306464483284")
GROUND = segment("5.85153416378","5.85153416390")
STEP = 24
CUTOFF = 8
NODES = [(rat(j,STEP), (-(rat(j,STEP)**2)).exp()*(1 if j==0 else 2)
          /(arb.pi().sqrt()*STEP)) for j in range(STEP*CUTOFF+1)]

def gaussian_poly(power, order, parameter):
    """Gaussian average of (p/u)^power (p²-u²)^order, optionally times -2uiy."""
    coeff = {}
    for i in range(power+1):
        for j in range(order+1):
            n=i+order+j+parameter
            if n%2:
                continue
            k=n//2
            factor=Fraction((-1)**k*factorial(2*k),4**k*factorial(k))
            factor*=comb(power,i)*comb(order,j)*2**(order-j)*(-2)**parameter
            exponent=order-j-i+parameter
            coeff[exponent]=coeff.get(exponent,0)+factor
    return [(p,rat(c.numerator,c.denominator)) for p,c in coeff.items() if c]

POLYS = {(m,j,k):gaussian_poly(m,j,k) for m in (1,2) for j in range(4) for k in (0,1)}
def polynomial(m,j,k,u):
    return sum((v*u**p for p,v in POLYS[m,j,k]),ZERO)

def quadrature_error():
    # On each holomorphic boundary |Im y|=1/3 the proof bounds the
    # normalized non-Gaussian integrand by 10^4(12+|Re y|)^9.
    a, pi = rat(1,3),arb.pi()
    strip_norm=10**4*12**9*2*(a*a+rat(9,64)).exp()
    alias=2*strip_norm/((2*pi*a*STEP).exp()-1)
    # Bound the positive and negative omitted sums by the Gaussian integral.
    # log(12+x)^9 <= 9 log(12)+3x/4. Integrate its decreasing majorant.
    tail=2*10**4*12**9*arb(-CUTOFF**2+rat(3*CUTOFF,4)).exp()/(2*CUTOFF-rat(3,4))
    assert alias+tail < dec(".000001")
    return arb(0,dec(".000001"))

ERROR=quadrature_error()

def reflection(length, p, speed, real_decay):
    # speed=1/(Re q/u); this formulation includes the limiting face theta=0.
    if not speed>0 or length*real_decay>32:
        eps=(-length*real_decay).exp().upper()
        return acb(arb(0,eps),arb(0,eps))
    return (-length*p/speed).exp()

def levy_log(p,speed,decay):
    h=speed/p
    h2=h*h
    w=(1-rat(4,5)*h)/(1+rat(4,5)*h)
    v=(1-4*h)/(1+4*h)
    e1=reflection(rat(5,33),p,speed,decay)
    e2=reflection(rat(16,33),p,speed,decay)
    e3=reflection(ONE,p,speed,decay)
    x=w*e1
    n1=1-rat(9,11)*x
    v2=(x-rat(9,11))/n1*e2
    lz=(-rat(16,5)*h/(1+4*h)).log1p()+((B-L)*h2/(1+L*h2)).log1p()
    lz+=(-rat(9,11)*x).log1p()+v2.log1p()-(v*e3).log1p()
    return lz,h,h2,n1,v2,v*e3

def jets(theta,u,combined=False,parameter=False):
    power=2 if combined else 1
    d=DX+theta*DELTA if combined else theta*DELTA
    speed=d/(2*u)
    J=[polynomial(power,k,0,u) for k in range(4)]
    K=[polynomial(power,k,1,u) for k in range(3)] if parameter else []
    if d.is_zero():
        return J,K
    decay=(u.lower()/speed.upper()).lower()
    for y,weight in NODES:
        p=acb(u,y)
        lz,h,h2,n1,v2,ve3=levy_log(p,speed,decay)
        change=(theta*lz).expm1()
        if combined:
            ng=n1*(1+v2/3)*(1-(rat(1,3)+v2)/(1+v2/3)*ve3)
            xlaw=(1+GROUND*h2)*(1+C*h2)*(1+ve3)/((1+rat(4,5)*h)*(1+B*h2)*ng)
            change=(1+change)*xlaw-1
        gauss=weight*(p/u)**power
        vparam=acb(0,-2*u*y)
        kc=gauss*(change*vparam+(1+change)*theta*lz) if parameter else None
        jc=gauss*change
        centered=acb(-y*y,2*u*y)
        for j in range(4):
            J[j]+=jc.real
            jc*=centered
            if parameter and j<3:
                K[j]+=kc.real
                kc*=centered
    return [v+ERROR for v in J], [v+ERROR for v in K]

def signs(theta, u, combined=False, parameter=False):
    J,K=jets(theta,u,combined,parameter)
    if not J[0]>0:
        return None
    j=[x/J[0] for x in J]
    curvature=j[1]**2-j[2]
    third=j[3]-3*j[1]*j[2]+2*j[1]**3
    if not parameter:
        return curvature,third
    k=[x/J[0] for x in K]
    history=k[1]-j[1]*k[0]
    motion=2*j[1]*history-k[2]+j[2]*k[0]
    score=u**2+j[1]  # t times the score of the untilted density exp(-ct) f.
    return curvature,third,history,motion,score

# The shifted line handles the sector theta/sqrt(t) -> 0 without dividing by theta.
SHIFT=rat(7,10)
LATER_NODES=[(y,weight*acb(SHIFT**2,2*SHIFT*y).exp()) for y,weight in NODES]
def later_jets(beta,u):
    theta=2*beta*u/DELTA
    J=[polynomial(1,k,0,u) for k in range(3)]
    if beta.is_zero():
        return J
    decay=(u.lower()+SHIFT)/beta.upper()
    for y,weight in LATER_NODES:
        p=acb(u+SHIFT,y)
        lz=levy_log(p,beta,decay)[0]
        w=theta*lz/2
        # expm1(2w)/(2w)=exp(w) sinc(iw), including w=0.
        relative=w.exp()*(acb(0,1)*w).sinc()
        corr=weight*p*(2*beta/DELTA)*lz*relative
        h=p**2-u**2
        for k in range(3):
            J[k]+=corr.real
            corr*=h
    return [v+ERROR for v in J]

def later_cover(ba,bb,ua,ub,depth=0):
    beta=box(rat(ba.numerator,ba.denominator),rat(bb.numerator,bb.denominator))
    u=box(rat(ua.numerator,ua.denominator),rat(ub.numerator,ub.denominator))
    if (beta**2).lower()>T_GREEN or 2*beta.lower()*u.lower()>DELTA:
        return 0
    j,j1,j2=later_jets(beta,u)
    if j>0 and j*j2-j1**2>0:
        # At the fixed end time verify q_Z < -46.
        if (beta**2).upper()<T_GREEN or (u*u+(C+46)*beta**2)*j+j1<0:
            return 1
    assert depth<32,(ba,bb,ua,ub,j,j1,j2)
    if (bb-ba)*7>ub-ua:
        bm=(ba+bb)/2
        return later_cover(ba,bm,ua,ub,depth+1)+later_cover(bm,bb,ua,ub,depth+1)
    um=(ua+ub)/2
    return later_cover(ba,bb,ua,um,depth+1)+later_cover(ba,bb,um,ub,depth+1)

def optical():
    u=arb(4)
    z=4*u*u/(3*rat(1,2))
    def neglog(x):
        assert x<1
        return -(-x).log1p()
    e1=(-rat(5,33)*z).exp()
    e2=(-rat(16,33)*z).exp()
    e3=(-z).exp()
    log_z=(neglog(rat(16,5)/(z+4))+2*neglog(dec(".81")/z)+neglog(rat(9,11)*e1)
           +neglog(e2)+neglog(e3))
    log_x=(neglog(rat(4,5)/z)+sum(neglog(v/z**2) for v in (GROUND,C,B))
           +2*neglog(e3)+neglog(rat(9,11)*e1)+neglog(e2/3))
    gauss=(rat(4,3)**rat(1,4))*(1+3*arb(2).sqrt()/(arb.pi().sqrt()*u)+9/(4*u*u))
    gerror=3/(4*u*u)+gauss*(log_z+log_x).expm1()
    lg=neglog(gerror)
    assert 2*u*u-rat(3,2)-8*lg>0 and 6*u*u-5-48*lg>0
    print("PASS u>=4: logarithmic optical error bound",lg)

T_GREEN=dec(".0231")
def cover_region(kind,left,right,theta_left,theta_right):
    def visit(ta,tb,ua,ub,depth=0):
        tbox=box(rat(ta.numerator,ta.denominator),rat(tb.numerator,tb.denominator))
        ubox=box(rat(ua.numerator,ua.denominator),rat(ub.numerator,ub.denominator))
        combined=kind=="green"
        if combined and ubox.upper()<(DX+tbox.lower()*DELTA)/(2*T_GREEN.sqrt()):
            return 0
        vals=signs(tbox,ubox,combined,kind=="switch")
        accepted=False
        if vals is not None:
            curv,third=vals[:2]
            if kind=="green":
                accepted=third>0
            elif kind=="early":
                accepted=curv>0
            elif kind=="after":
                accepted=curv<0
            elif curv>0 or curv<0:
                accepted=True
            else:
                hist,motion,score=vals[2:]
                time=(tbox*DELTA/(2*ubox))**2
                score+=C*time
                accepted=(third>0 and dec("1.2")<hist and hist<2 and motion>1
                          and score>dec("-1.6") and score+hist+dec(".2")>dec(".1"))
        if accepted:
            return 1
        assert depth<32,(kind,ta,tb,ua,ub,vals)
        if (tb-ta) > (ub-ua)*2/ua:
            tm=(ta+tb)/2
            return visit(ta,tm,ua,ub,depth+1)+visit(tm,tb,ua,ub,depth+1)
        um=(ua+ub)/2
        return visit(ta,tb,ua,um,depth+1)+visit(ta,tb,um,ub,depth+1)
    return visit(theta_left,theta_right,Fraction(left),Fraction(right))

REGIONS=(("after",".65",".77"),("switch",".77",".92"),("early",".92","4"),
         ("green","1.04","4"))

def run_slab(args):
    name, a, b, left, right = args
    if name=="later":
        return later_cover(left*Fraction(".152"),right*Fraction(".152"),Fraction(0),Fraction(".65"))
    return cover_region(name,a,b,left,right)

def main():
    from concurrent.futures import ProcessPoolExecutor
    import argparse
    import os
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("region",nargs="?",choices=[r[0] for r in REGIONS]+["later"])
    parser.add_argument("--workers",type=int,default=min(8,os.cpu_count() or 1))
    args=parser.parse_args()
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    optical()
    regions=(*REGIONS,("later","0","0.0231"))
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for name,a,b in regions:
            if args.region and name!=args.region:
                continue
            pieces=[(name,a,b,Fraction(i,32),Fraction(i+1,32)) for i in range(32)]
            print("PASS",name,a,b,"accepted cells",sum(pool.map(run_slab,pieces)),flush=True)

if __name__=="__main__":
    main()
