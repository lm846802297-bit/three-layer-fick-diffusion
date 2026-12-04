"""Continuous interval cover of the remaining optical/compact bridge.

Uses the CDF contour transfer with a fresh Gaussian trapezoid alias/tail bound
(STEP=24, CUTOFF=8). The common 2/t^2 curvature terms are cancelled
algebraically before interval evaluation.
"""
from fractions import Fraction as F
from math import factorial
from decimal import Decimal, getcontext
import time, platform, sys
from mpmath import iv
iv.dps=60
getcontext().prec=50

ZERO=iv.mpf(0); ONE=iv.mpf(1)
def rat(n,d=1):
    if isinstance(n,F): return iv.mpf(n.numerator)/n.denominator
    return iv.mpf(n)/d
def dec(s):
    q=F(str(s)); return rat(q.numerator,q.denominator)
def box(a,b=None):
    if b is None: return iv.mpf(a)
    return iv.mpf([a,b])

DX=rat(F(7,22)); DELTA=rat(F(2,11))
G=box('5.85153416378','5.85153416390')
B=box('4.57785945620680872','4.57785945620680874')**2
L=box('14.2330872273','14.2330872276')
L1=box('14.2330872273413945531881','14.2330872274923016092321')
R1=box('20.9567972007820985332003074125962705189067628747782692687681320121225473684',
      '20.9567972007820985332003092437400530016302547319096070077518468121225495962')
STEP=24; CUTOFF=8

# Fresh uniform trapezoid alias/tail proof from certify_interpolation.py.
a=rat(F(1,3))
strip_norm=10**4*12**9*2*iv.exp(a*a+rat(F(9,64)))
alias=2*strip_norm/(iv.exp(2*iv.pi*a*STEP)-1)
tail=2*10**4*12**9*iv.exp(-CUTOFF**2+rat(F(3*CUTOFF,4)))/(2*CUTOFF-rat(F(3,4)))
ERR=(alias+tail).b
assert ERR < iv.mpf('1e-6')
ERROR=iv.mpf([-ERR,ERR])

POLYS={
 0:[(0,ONE)],
 1:[(0,rat(F(-1,2)))],
 2:[(0,rat(F(3,4)),),(2,rat(-2))],
 3:[(0,rat(F(-15,8))),(2,rat(9))]
}
NODES=[]
for j in range(STEP*CUTOFF+1):
    y=rat(F(j,STEP))
    weight=iv.exp(-y*y)*(1 if j==0 else 2)/(iv.sqrt(iv.pi)*STEP)
    NODES.append((y,weight))

def reflection(length,p,speed,real_decay):
    if not (speed>0) or not (length*real_decay>32):
        return iv.exp(-length*p/speed)
    eps=iv.exp(-length*real_decay).b
    return iv.mpc(iv.mpf([-eps,eps]),iv.mpf([-eps,eps]))

def levy_log(p,speed,decay):
    h=speed/p; h2=h*h
    w=(1-rat(F(4,5))*h)/(1+rat(F(4,5))*h)
    v=(1-4*h)/(1+4*h)
    e1=reflection(rat(F(5,33)),p,speed,decay)
    e2=reflection(rat(F(16,33)),p,speed,decay)
    e3=reflection(ONE,p,speed,decay)
    x=w*e1; n1=1-rat(F(9,11))*x
    v2=(x-rat(F(9,11)))/n1*e2
    lz=iv.log(1-rat(F(16,5))*h/(1+4*h))
    lz+=iv.log(1+(B-L)*h2/(1+L*h2))
    lz+=iv.log(1-rat(F(9,11))*x)+iv.log(1+v2)-iv.log(1-v*e3)
    return lz,h,h2,n1,v2,v*e3

def cdf_factor(theta,p,speed,decay):
    lz,invq,invq2,n1,v2,ve3=levy_log(p,speed,decay)
    nfull=n1*(1+v2/3)*(1-(rat(F(1,3))+v2)/(1+v2/3)*ve3)
    xfactor=(1+G*invq2)*(1+ve3)/((1+rat(F(4,5))*invq)*(1+B*invq2)*nfull)
    return iv.exp(theta*lz)*xfactor

def moments(theta,u):
    d=DX+theta*DELTA
    speed=d/(2*u)
    decay=(u.a/speed.b)
    J=[sum((coef*u**p for p,coef in POLYS[k]),ZERO) for k in range(4)]
    for y,weight in NODES:
        p=iv.mpc(u,y)
        transfer=cdf_factor(theta,p,speed,decay)
        inc=weight*(transfer-1)
        H=iv.mpc(-y*y,2*u*y)
        for k in range(4):
            J[k]+=inc.real
            inc*=H
    return [v+ERROR for v in J]

def component_curvature(theta,t,lam):
    d=DX+theta*DELTA
    beta=d*d/4
    u=d/(2*iv.sqrt(t))
    J=moments(theta,u)
    if not (J[0]>0): raise ArithmeticError('J0 positivity unresolved')
    m=[v/J[0] for v in J]
    k2=m[2]-m[1]**2
    k3=m[3]-3*m[1]*m[2]+2*m[1]**3
    # a=t*ell', b=t^2*ell'', c=t^3*ell'''.
    aa=m[1]+iv.mpf('0.5')
    bb=k2+2*u*u-iv.mpf('0.5')
    cc=k3-6*u*u+1
    z=-t/(2*beta)+lam*t*t/beta+t*aa/beta
    zp=-1/(2*beta)+2*lam*t/beta+(2*aa+bb)/beta
    zpp=2*lam/beta+(2*aa+4*bb+cc)/(beta*t)
    if not (1+z>0): raise ArithmeticError('1+z positivity unresolved')
    phi=zpp/(1+z)-(zp/(1+z))**2
    return phi,z,zp,zpp

def curvature(t):
    phiT,zT,zTp,zTpp=component_curvature(1,t,L1)
    phiX,zX,zXp,zXpp=component_curvature(0,t,R1)
    return phiT-phiX

def Fbox(a,b):
    return iv.mpf([iv.mpf(a.numerator)/a.denominator,iv.mpf(b.numerator)/b.denominator])

def cover(a,b,depth=0,max_depth=24):
    I=Fbox(a,b)
    try:
        val=curvature(I)
        if val.b < 0:
            return {'boxes':1,'depth':depth,'margin':-val.b,'max_width':b-a,'max_upper':val.b}
    except (ArithmeticError,ValueError,ZeroDivisionError):
        pass
    if depth>=max_depth:
        raise RuntimeError(f'unresolved interval [{a},{b}] at depth {depth}')
    mid=(a+b)/2
    x=cover(a,mid,depth+1,max_depth)
    y=cover(mid,b,depth+1,max_depth)
    return {'boxes':x['boxes']+y['boxes'],'depth':max(x['depth'],y['depth']),
            'margin':min(x['margin'],y['margin']),'max_width':max(x['max_width'],y['max_width']),
            'max_upper':max(x['max_upper'],y['max_upper'])}

def main():
    start=F(1,6400); end=F(1,256)
    n0=32
    t0=time.time()
    results=[]
    for i in range(n0):
        a=start+(end-start)*i/n0
        b=start+(end-start)*(i+1)/n0
        results.append(cover(a,b))
    boxes=sum(x['boxes'] for x in results)
    margin=min(x['margin'] for x in results)
    width=max(x['max_width'] for x in results)
    depth=max(x['depth'] for x in results)
    upper=max(x['max_upper'] for x in results)
    print('CURVATURE_COMPACT_BRIDGE: PASS')
    print('domain',str(start),str(end))
    print('quadrature_STEP',STEP,'CUTOFF',CUTOFF,'nodes',len(NODES),'ERROR_upper',ERR)
    print('initial_panels',n0,'accepted_leaf_boxes',boxes,'max_depth',depth)
    print('maximum_leaf_width',width,'minimum_certified_margin',margin,'maximum_R_upper',upper)
    print('runtime',platform.platform(),'python',sys.version.split()[0],'mpmath_interval_digits',iv.dps)
    print('wall_seconds',time.time()-t0)
    assert upper<0 and boxes>=n0

if __name__=='__main__': main()
