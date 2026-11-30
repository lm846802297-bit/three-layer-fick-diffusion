import math, platform, sys
import mpmath as mp
from mpmath import iv
mp.mp.dps=90
iv.dps=70
I=iv.mpf

delta=I(2)/11
kappa=I(4)
t0=I('0.00148')
L1_upper=I('14.24')
c_upper=I('15.81')
b_upper=I('6.73')
a0=4*kappa/5
H0_lower=I('0.947006515192')

def p1_add(*ps):
    d={}
    for p in ps:
        for i,v in p.items(): d[i]=d.get(i,I(0))+v
    return {i:v for i,v in d.items() if v!=0}
def p1_mul(p,q):
    d={}
    for i,a in p.items():
        for j,b in q.items(): d[i+j]=d.get(i+j,I(0))+a*b
    return d
def p1_scale(p,c): return {i:v*c for i,v in p.items()}
def p1_expect(p): return sum(v*math.factorial(i) for i,v in p.items())
def bell2_1(u1,u2): return p1_add(p1_mul(u1,u1),u2)
def bell3_1(u1,u2,u3):
    return p1_add(p1_mul(p1_mul(u1,u1),u1),p1_scale(p1_mul(u1,u2),3),u3)
def bell4_1(u1,u2,u3,u4):
    return p1_add(p1_mul(p1_mul(p1_mul(u1,u1),u1),u1),
                  p1_scale(p1_mul(p1_mul(u1,u1),u2),6),
                  p1_scale(p1_mul(u2,u2),3),p1_scale(p1_mul(u1,u3),4),u4)

def p2_add(*ps):
    d={}
    for p in ps:
        for ij,v in p.items(): d[ij]=d.get(ij,I(0))+v
    return {ij:v for ij,v in d.items() if v!=0}
def p2_mul(p,q):
    d={}
    for (i,j),a in p.items():
        for (m,n),b in q.items(): d[(i+m,j+n)]=d.get((i+m,j+n),I(0))+a*b
    return d
def p2_scale(p,c): return {ij:v*c for ij,v in p.items()}
def p2_expect(p): return sum(v*math.factorial(i)*math.factorial(j) for (i,j),v in p.items())
def bell4_2(u1,u2,u3,u4):
    return p2_add(p2_mul(p2_mul(p2_mul(u1,u1),u1),u1),
                  p2_scale(p2_mul(p2_mul(u1,u1),u2),6),
                  p2_scale(p2_mul(u2,u2),3),p2_scale(p2_mul(u1,u3),4),u4)

def upper(x): return mp.make_mpf(x._mpi_[1])
def lower(x): return mp.make_mpf(x._mpi_[0])

# r(t)=2t/delta E[exp(-kappa(sqrt(delta^2+4tX)-delta))], X~Exp(1).
u1=2*kappa/delta
u2=4*kappa/delta**3
u3=24*kappa/delta**5
u4=240*kappa/delta**7
R2=2*(u1**2+u2)
R3=6*(u1**3+3*u1*u2+u3)
R4=24*(u1**4+6*u1**2*u2+3*u2**2+4*u1*u3+u4)
r3_bound=2/delta*(t0*R3+3*R2)
r4_bound=2/delta*(t0*R4+4*R3)

# ell(t)=4t^2/delta^2 E[F_ell], with F_ell<=1.
a=4/delta**2
phi1={1:I('0.5')*a+2*L1_upper*a*t0}
phi2={2:I('0.5')*a**2,1:2*L1_upper*a}
phi3={3:a**3,2:6*L1_upper*a**2}
phi4={4:3*a**4,3:24*L1_upper*a**3}
P1=phi1
P2=bell2_1(phi1,phi2)
P3=bell3_1(phi1,phi2,phi3)
P4=bell4_1(phi1,phi2,phi3,phi4)
ellmom1=p1_expect(P1)
ellmom2=p1_expect(P2)
ellmom3=p1_expect(P3)
ellmom4=p1_expect(P4)
ell3_bound=4/delta**2*(t0**2*ellmom3+6*t0*ellmom2+6*ellmom1)
ell4_bound=4/delta**2*(t0**2*ellmom4+8*t0*ellmom3+12*ellmom2)

# j(t)=8t^3/delta^3 E[G_j], G_j=delta^2 F_j<=1.
# U_n bound |d_t^n log G_j| by a positive polynomial in independent
# unit-exponential variables y,z.
U1={(1,0):2*kappa/delta+4/delta**2,
    (0,1):2/delta**2+8*L1_upper*t0/delta**2}
U2={(2,0):4*kappa/delta**3+24/delta**4,
    (1,1):16/delta**4,
    (0,2):8/delta**4,
    (0,1):8*L1_upper/delta**2}
U3={(3,0):24*kappa/delta**5+128/delta**6,
    (2,1):192/delta**6,
    (1,1):96*L1_upper/delta**4,
    (1,2):192/delta**6,
    (0,2):96*L1_upper/delta**4,
    (0,3):64/delta**6}
U4={(4,0):240*kappa/delta**7+1536/delta**8,
    (3,1):3072/delta**8,
    (2,2):4608/delta**8,
    (1,3):3072/delta**8,
    (0,4):768/delta**8,
    (2,1):1536*L1_upper/delta**6,
    (1,2):3072*L1_upper/delta**6,
    (0,3):1536*L1_upper/delta**6}
J1=U1
J2=p2_add(p2_mul(U1,U1),U2)
J3=p2_add(p2_mul(p2_mul(U1,U1),U1),p2_scale(p2_mul(U1,U2),3),U3)
J4=bell4_2(U1,U2,U3,U4)
jmom1=p2_expect(J1)
jmom2=p2_expect(J2)
jmom3=p2_expect(J3)
jmom4=p2_expect(J4)
j3_bound=8/delta**3*(t0**3*jmom3+9*t0**2*jmom2+18*t0*jmom1+6)
j4_bound=8/delta**3*(t0**3*jmom4+12*t0**2*jmom3+36*t0*jmom2+24*jmom1)

# H_0=1-a0*r+b0*ell-a0*b0*j.
H1_bound=a0*I(12)+b_upper+a0*b_upper*(2*t0/delta)
r2_bound=16*kappa/delta**2
ell2_bound=19/delta**2+28*L1_upper*t0/delta**2+4*L1_upper**2*t0**2/delta**2
Ay=2*kappa/delta+4/delta**2
Az=2/delta**2+8*L1_upper*t0/delta**2
EA=Ay+Az
EA2=2*Ay**2+2*Az**2+2*Ay*Az
EB=8*kappa/delta**3+80/delta**4+8*L1_upper/delta**2
assert abs(p2_expect(U1)-EA).b<I('1e-50')
assert abs(p2_expect(U2)-EB).b<I('1e-50')
j2_bound=48*t0/delta**3+48*t0**2*EA/delta**3+8*t0**3*(EA2+EB)/delta**3
H2_bound=a0*r2_bound+b_upper*ell2_bound+a0*b_upper*j2_bound
H3_bound=a0*r3_bound+b_upper*ell3_bound+a0*b_upper*j3_bound
H4_bound=a0*r4_bound+b_upper*ell4_bound+a0*b_upper*j4_bound
logH3_bound=H3_bound/H0_lower+3*H2_bound*H1_bound/H0_lower**2+2*H1_bound**3/H0_lower**3
logH4_bound=H4_bound/H0_lower+4*H3_bound*H1_bound/H0_lower**2+3*H2_bound**2/H0_lower**2+12*H1_bound**2*H2_bound/H0_lower**3+6*H1_bound**4/H0_lower**4

# J_n(A) lemma. Put c0=0.0985. The algebraic condition below proves
# Re sqrt(1+iv)-1 >= c0*v^2 (|v|<=1) and >=c0*sqrt(|v|) (|v|>=1).
c0=I('0.0985')
condition=8*c0+20*c0**2+16*c0**3+4*c0**4
assert condition.b<I(1)
Cn=[]
for n in range(5):
    cn=2**(I(n)/2)*iv.sqrt(iv.pi/c0)+2**(I(n)/2+2)*math.factorial(2*n+1)*c0**(-2*n-2)/I(37)**(2*n+I('1.5'))
    Cn.append(cn)
assert Cn[2].b<I('13.787')
assert Cn[3].b<I('27.118')
assert Cn[4].b<I('108.019')

# Retain J_0,J_1<=64/sqrt(A); use sharper c0-based constants for orders 2,3,4.
Jconst=[I(64),I(64),Cn[2],Cn[3],Cn[4]]
d0=I(1)/3
alpha=(d0**2-delta**2)/4
sigma0=d0**2/(4*t0**2)
Amin=d0**2/(2*t0)
qfac=1+c_upper/sigma0
ctfac=iv.exp(c_upper*t0)
gamma=d0**2/4
Cbase=32*d0/(delta*iv.sqrt(2*iv.pi))
eta=[I('3.001')*Cbase*qfac**n*ctfac*gamma**n*Jconst[n]/64 for n in range(5)]

# t^(-m)exp(-alpha/t) increases on (0,t0] for m<=8.
assert t0.b<(alpha/8).a
exp_gap=iv.exp(-alpha/t0)
Un=[eta[n]*t0**(-2*n)*exp_gap/I('0.94') for n in range(5)]

# Bounds for f_0^(n)/f_0 from log f_0=ct+log g_delta+log H_0.
L1=I('0.009')/t0**2
L2=I('0.019')/t0**3
logg3=3/t0**3+3*delta**2/(2*t0**4)
logg4=9/t0**4+6*delta**2/t0**5
L3=logg3+logH3_bound
L4=logg4+logH4_bound
V1=L1
V2=L1**2+L2
V3=L1**3+3*L1*L2+L3
V4=L1**4+6*L1**2*L2+3*L2**2+4*L1*L3+L4

# Differentiate f_ref=epsilon*f_0 and solve recursively for epsilon^(n).
E=[I(0)]*5
E[0]=Un[0]
E[1]=Un[1]+V1*E[0]
E[2]=Un[2]+2*V1*E[1]+V2*E[0]
E[3]=Un[3]+3*V1*E[2]+3*V2*E[1]+V3*E[0]
E[4]=Un[4]+4*V1*E[3]+6*V2*E[2]+4*V3*E[1]+V4*E[0]
logref4=E[4]/(1-E[0])+4*E[1]*E[3]/(1-E[0])**2+3*E[2]**2/(1-E[0])**2+12*E[1]**2*E[2]/(1-E[0])**3+6*E[1]**4/(1-E[0])**4

# C_Z=-(log f_Z)'', so C_Z''=-(log f_Z)''''.
main=6*delta**2/t0**5-9/t0**4
CZ2_lower=main-logH4_bound-logref4
assert Amin.a>I(37)
assert H0_lower.a>I('0.94')
assert H1_bound.b<I('45.486')
assert H2_bound.b<I('10549')
assert E[0].b<I('0.00018')
assert CZ2_lower.a>0

print('ROBIN_REFLECTION_FOURTH_ORDER_CERTIFICATE: PASS')
print('r3,r4 upper',mp.nstr(upper(r3_bound),25),mp.nstr(upper(r4_bound),25))
print('ell3,ell4 upper',mp.nstr(upper(ell3_bound),25),mp.nstr(upper(ell4_bound),25))
print('j3,j4 upper',mp.nstr(upper(j3_bound),25),mp.nstr(upper(j4_bound),25))
print('H0 lower',mp.nstr(lower(H0_lower),25))
print('H0 derivative upper H1..H4',*[mp.nstr(upper(x),25) for x in [H1_bound,H2_bound,H3_bound,H4_bound]])
print('logH3,logH4 upper',mp.nstr(upper(logH3_bound),25),mp.nstr(upper(logH4_bound),25))
print('J_n constants C2,C3,C4',*[mp.nstr(upper(Cn[n]),20) for n in [2,3,4]])
print('reflection eta0..eta4',*[mp.nstr(upper(x),25) for x in eta])
print('epsilon derivative upper bounds E0..E4',*[mp.nstr(upper(x),25) for x in E])
print('log reflection fourth derivative upper',mp.nstr(upper(logref4),30))
print('optical main C_Z_second lower',mp.nstr(lower(main),30))
print('logH fourth derivative upper',mp.nstr(upper(logH4_bound),30))
print('C_Z_second lower',mp.nstr(lower(CZ2_lower),30))
print('reflection exponent alpha',mp.nstr(lower(alpha),30),'A_min',mp.nstr(lower(Amin),30))
print('J lemma polynomial condition',mp.nstr(upper(condition),25))
print('runtime',platform.platform(),'Python',sys.version.split()[0],'mpmath',mp.__version__,'interval_digits',iv.dps)
