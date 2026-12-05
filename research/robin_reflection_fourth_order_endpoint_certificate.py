import math
import mpmath as mp
from fractions import Fraction
mp.mp.dps=50
D=mp.mpf(2)/11
k=mp.mpf(4)
L=mp.mpf('14.24')
t=mp.mpf('0.0015')
fact=math.factorial

# H0(t)=1-a0*r(t)+b0*ell(t)-a0*b0*j(t), with the same integral
# representations and coefficients as the existing short-time reflection certificate.
Y,Z=mp.mpf(0),mp.mpf(0)
a=4/D**2
a0=mp.mpf('3.2')
b0=mp.mpf('6.73')

def expec1(poly):
    return sum(c*fact(n) for n,c in poly.items())
def add(*ps):
    d={}
    for p in ps:
        for n,v in p.items(): d[n]=d.get(n,0)+v
    return d
def mul(p,q):
    d={}
    for i,a1 in p.items():
        for j,b1 in q.items(): d[i+j]=d.get(i+j,0)+a1*b1
    return d
def scale(p,c):
    return {n:v*c for n,v in p.items()}
def bell4(u1,u2,u3,u4):
    return add(mul(mul(mul(u1,u1),u1),u1),
               scale(mul(mul(u1,u1),u2),6),
               scale(mul(u2,u2),3),scale(mul(u1,u3),4),u4)

# r(t): g=exp[-k(sqrt(D^2+4ty)-D)] and r=2t/D * E[g].
r1=2*k/D
r2=4*k/D**3
r3=24*k/D**5
r4=240*k/D**7
R2=2*r1**2+r2
R3=6*r1**3+6*r1*r2+6*r3
R4=24*r1**4+36*r1**2*r2+72*r2**2+96*r1*r3+24*r4
r3b=2/D*(t*R3+3*R2)
r4b=2/D*(t*R4+4*R3)

# ell(t): log-integrand u=-1/2 log(1+ayt)-L*a*y*t^2/(1+ayt).
A1={1:mp.mpf(5)/8*a,0:mp.mpf(3)/2*L}
A2={2:mp.mpf(7)/12*a*a,1:2*L*a}
A3={3:mp.mpf(9)/8*a**3,2:6*L*a*a}
A4={4:mp.mpf(33)/10*a**4,3:24*L*a**3}
E2=add(mul(A1,A1),A2)
E3=add(mul(mul(A1,A1),A1),scale(mul(A1,A2),3),A3)
E4=bell4(A1,A2,A3,A4)
ell2=expec1(E2)
ell3=expec1(E3)
ell4=expec1(E4)
ell3b=4/D**2*(t**2*ell3+6*t*expec1(A2)+6*expec1(A1))
ell4b=4/D**2*(t**2*ell4+8*t*ell3+12*ell2)

# j(t): double-integral log-integrand derivative bounds.
def p2_add(*ps):
    d={}
    for p in ps:
        for n,v in p.items(): d[n]=d.get(n,0)+v
    return d
def p2_mul(p,q):
    d={}
    for (i,j),a1 in p.items():
        for (m,n),b1 in q.items(): d[(i+m,j+n)]=d.get((i+m,j+n),0)+a1*b1
    return d
def p2_scale(p,c):
    return {n:v*c for n,v in p.items()}
def p2_expect(poly):
    return sum(v*fact(i)*fact(j) for (i,j),v in poly.items())

# sqrt term -k(d-D)
A1j={(1,0):2*k/D}; A2j={(2,0):4*k/D**3}
A3j={(3,0):24*k/D**5}; A4j={(4,0):240*k/D**7}
# -log(d^2), d^2=D^2+4ty
B1={(1,0):4/D**2}; B2={(2,0):16/D**4}
B3={(3,0):128/D**6}; B4={(4,0):1536/D**8}
# -1/2 log(1+4tz/d^2)
C1={(1,0):2/D**2,(0,1):2/D**2}
C2={(2,0):8/D**4,(1,1):16/D**4,(0,2):8/D**4}
C3={(3,0):64/D**6,(2,1):192/D**6,(1,2):192/D**6,(0,3):64/D**6}
C4={(4,0):384/D**8,(3,1):1536/D**8,(2,2):2304/D**8,(1,3):1536/D**8,(0,4):384/D**8}
# -4L t^2 z/(D^2+4t(y+z))
bD={(0,1):4*L/D**2}; aD={(1,0):4/D**2,(0,1):4/D**2}
D1=p2_scale(bD,2*t); D2=p2_scale(bD,2)
D3=p2_scale(p2_mul(aD,bD),6)
D4=p2_scale(p2_mul(p2_mul(aD,aD),bD),24)
U1=p2_add(A1j,B1,C1,D1)
U2=p2_add(A2j,B2,C2,D2)
U3=p2_add(A3j,B3,C3,D3)
U4=p2_add(A4j,B4,C4,D4)
J2=p2_add(p2_mul(U1,U1),U2)
J3=p2_add(p2_mul(p2_mul(U1,U1),U1),p2_scale(p2_mul(U1,U2),3),U3)
J4=bell4(U1,U2,U3,U4)
j1=p2_expect(U1); j2=p2_expect(J2); j3=p2_expect(J3); j4=p2_expect(J4)
j3b=8/D**3*(t**3*j3+9*t**2*j2+18*t*j1+6)/D**2
j4b=8/D**3*(t**3*j4+12*t**2*j3+36*t*j2+24*j1)/D**2

H1=mp.mpf('45.485344')
H2=mp.mpf('0.17414585996694214876033057851239669421487603305785')/mp.mpf('0.0015')**2
H3=a0*r3b+b0*ell3b+a0*b0*j3b
H4=a0*r4b+b0*ell4b+a0*b0*j4b
Hmin=mp.mpf('0.947006515192')
logH3=H3/Hmin+3*H2*H1/Hmin**2+2*H1**3/Hmin**3
logH4=H4/Hmin+4*H3*H1/Hmin**2+3*H2**2/Hmin**2+12*H2*H1**2/Hmin**3+6*H1**4/Hmin**4

# Bromwich J_n(A) constants: for A>=37, J_n(A)<=C_n/sqrt(A).
Cj=[]
for n in range(5):
    c1=2**(n/2)*math.sqrt(11*math.pi)
    c2=2**(n/2+1)*math.factorial(2*n+1)*11**(2*n+2)/37**(2*n+1.5)
    Cj.append(mp.mpf(c1+c2))
assert Cj[3]<28 and Cj[4]<119
# Use deliberately loose reflection coefficients. The old certificate gives
# eta_0<100, eta_1<10, eta_2<1. Higher orders follow by the factor
# qfac*(D0^2/4) per derivative and J_n/J_2.
D0=mp.mpf(1)/3
alpha=(D0**2-D**2)/4
qfac=mp.mpf('1.00128061')
gamma=D0**2/4
eta2_upper=mp.mpf(1)
eta3_from_eta2=eta2_upper*qfac*gamma*Cj[3]/64
eta4_from_eta2=eta2_upper*(qfac*gamma)**2*Cj[4]/64
assert eta3_from_eta2<mp.mpf('0.02')
assert eta4_from_eta2<mp.mpf('0.002')
eta=[mp.mpf(100),mp.mpf(10),mp.mpf(1),mp.mpf('0.02'),mp.mpf('0.002')]

exp_gap=mp.e**(-alpha/t)
U=[eta[n]*t**(-2*n)*exp_gap/Hmin for n in range(5)]
# Log-derivative bounds for f0=e^(ct)g_D(t)H0(t).
L1b=mp.mpf('0.011')/t**2
L2b=mp.mpf('0.0195')/t**3
L3b=3/t**3+3*D**2/(2*t**4)+logH3
L4b=9/t**4+6*D**2/t**5+logH4
v1=L1b
v2=L1b**2+L2b
v3=L1b**3+3*L1b*L2b+L3b
v4=L1b**4+6*L1b**2*L2b+3*L2b**2+4*L1b*L3b+L4b
E=[None]*5
E[0]=U[0]
E[1]=U[1]+v1*E[0]
E[2]=U[2]+2*v1*E[1]+v2*E[0]
E[3]=U[3]+3*v1*E[2]+3*v2*E[1]+v3*E[0]
E[4]=U[4]+4*v1*E[3]+6*v2*E[2]+4*v3*E[1]+v4*E[0]
logref4=E[4]/(1-E[0])+4*E[1]*E[3]/(1-E[0])**2+3*E[2]**2/(1-E[0])**2+12*E[1]**2*E[2]/(1-E[0])**3+6*E[1]**4/(1-E[0])**4
main=6*D**2/t**5-9/t**4
lower=main-logH4-logref4
assert alpha/8>t
assert lower>0
print('H0_derivative_bounds',mp.nstr(H1,20),mp.nstr(H2,20),mp.nstr(H3,20),mp.nstr(H4,20))
print('logH3_logH4_bounds',mp.nstr(logH3,25),mp.nstr(logH4,25))
print('J_n_constants',*[mp.nstr(x,12) for x in Cj])
print('eta3_eta4_from_eta2',mp.nstr(eta3_from_eta2,20),mp.nstr(eta4_from_eta2,20))
print('conservative_eta_bounds',*[mp.nstr(x,12) for x in eta])
print('time_cutoff',mp.nstr(t,20),'alpha',mp.nstr(alpha,20),'alpha_over_8',mp.nstr(alpha/8,20))
print('epsilon_derivative_bounds',*[mp.nstr(x,25) for x in E])
print('log_reflection_fourth_bound',mp.nstr(logref4,30))
print('main_CZ_second_lower',mp.nstr(main,30))
print('logH_fourth_bound',mp.nstr(logH4,30))
print('C_Z_second_lower',mp.nstr(lower,30))
print('STATUS: fourth-order reflection estimate and H0 derivative majorants; all inequalities are analytic integral bounds.')
