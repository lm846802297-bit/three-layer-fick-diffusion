"""CDF contour-moment support for compact-band curvature diagnostics.

The 1.3e-10 raw-moment radius is valid on u<=4, as proved in
ROBIN_ELASTICITY_FOURTH_MOMENT_REDUCTION.md.
"""
from fractions import Fraction as F
from mpmath import iv
iv.dps=60
ZERO=iv.mpf(0); ONE=iv.mpf(1)
def rat(x):
    if isinstance(x,F): return iv.mpf(x.numerator)/x.denominator
    return iv.mpf(x)
def box(a,b=None): return iv.mpf(a) if b is None else iv.mpf([a,b])
DX=rat(F(7,22)); DELTA=rat(F(2,11))
G=box('5.85153416378','5.85153416390')
B=box('4.57785945620680872','4.57785945620680874')**2
L=box('14.2330872273','14.2330872276')
L1=box('14.2330872273413945531881','14.2330872274923016092321')
R1=box('20.9567972007820985332003074125962705189067628747782692687681320121225473684','20.9567972007820985332003092437400530016302547319096070077518468121225495962')
STEP=32; CUTOFF=8
ERROR_RADIUS=iv.mpf('1.3e-10'); ERROR=iv.mpf([-ERROR_RADIUS,ERROR_RADIUS])
POLYS={0:[(0,ONE)],1:[(0,rat(F(-1,2)))],2:[(0,rat(F(3,4))),(2,rat(-2))],3:[(0,rat(F(-15,8))),(2,rat(9))],4:[(0,rat(F(105,16))),(2,rat(-45)),(4,rat(12))]}
NODES=[]
for j in range(STEP*CUTOFF+1):
    y=rat(F(j,STEP)); w=iv.exp(-y*y)*(1 if j==0 else 2)/(iv.sqrt(iv.pi)*STEP); NODES.append((y,w))
def reflection(length,p,speed,decay):
    if not (speed>0) or not (length*decay>32): return iv.exp(-length*p/speed)
    eps=iv.exp(-length*decay).b
    return iv.mpc(iv.mpf([-eps,eps]),iv.mpf([-eps,eps]))
def levy_log(p,speed,decay):
    h=speed/p; h2=h*h; w=(1-rat(F(4,5))*h)/(1+rat(F(4,5))*h); v=(1-4*h)/(1+4*h)
    e1=reflection(rat(F(5,33)),p,speed,decay); e2=reflection(rat(F(16,33)),p,speed,decay); e3=reflection(ONE,p,speed,decay)
    x=w*e1; n1=1-rat(F(9,11))*x; v2=(x-rat(F(9,11)))/n1*e2
    lz=iv.log(1-rat(F(16,5))*h/(1+4*h))+iv.log(1+(B-L)*h2/(1+L*h2))
    lz+=iv.log(1-rat(F(9,11))*x)+iv.log(1+v2)-iv.log(1-v*e3)
    return lz,h,h2,n1,v2,v*e3
def cdf_factor(theta,p,speed,decay):
    lz,iq,iq2,n1,v2,ve3=levy_log(p,speed,decay)
    nf=n1*(1+v2/3)*(1-(rat(F(1,3))+v2)/(1+v2/3)*ve3)
    xf=(1+G*iq2)*(1+ve3)/((1+rat(F(4,5))*iq)*(1+B*iq2)*nf)
    return iv.exp(theta*lz)*xf
def moments_u(theta,u):
    d=DX+theta*DELTA; speed=d/(2*u); decay=u.a/speed.b
    J=[sum((coef*u**p for p,coef in POLYS[k]),ZERO) for k in range(5)]
    for y,w in NODES:
        p=iv.mpc(u,y); inc=w*(cdf_factor(theta,p,speed,decay)-1); H=iv.mpc(-y*y,2*u*y)
        for k in range(5): J[k]+=inc.real; inc*=H
    return [v+ERROR for v in J]
