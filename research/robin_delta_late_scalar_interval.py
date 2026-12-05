"""Interval certificate for the reverse-hazard gap on t >= 0.07.

Uses the exact scalar criterion D(epsilon) from the archived reverse-hazard
reduction. X roots/residues and Z half-spectrum roots/residues are enclosed
with outward mpmath.iv arithmetic. The X infinite tail is reused from the
certified 0.0015 spectral-tail envelope; the Z tail uses |A_j| <= 266 j and
pi^2 j^2 <= rho_j <= 4 pi^2 j^2.
"""
import math, time, platform, sys
import mpmath as mp
from mpmath import iv
import numpy as np
from scipy.optimize import brentq

mp.mp.dps = 90
iv.dps = 80
I = iv.mpf
K = mp.mpf(4)

# Frozen exact benchmark.
w1, w2, wr = I(25)/66, I(4)/33, I(1)/2
D1, D2, DR = I(25), I(1)/4, I(1)
kap = I(4)

# Matrix transfer and its k derivative.
def mat_pair(k, h, D):
    sd = iv.sqrt(D); a = h/sd; z = k*a
    C, S = iv.cos(z), iv.sin(z)
    Cp, Sp = -a*S, a*C
    return ([[C, S/(sd*k)], [-sd*k*S, C]],
            [[Cp, (Sp*k-S)/(sd*k*k)], [-sd*(S+k*Sp), Cp]])

def mm(A, B):
    return [[A[0][0]*B[0][0]+A[0][1]*B[1][0], A[0][0]*B[0][1]+A[0][1]*B[1][1]],
            [A[1][0]*B[0][0]+A[1][1]*B[1][0], A[1][0]*B[0][1]+A[1][1]*B[1][1]]]

def madd(A, B):
    return [[A[i][j]+B[i][j] for j in range(2)] for i in range(2)]

def pairmul(P, Q):
    A, Ap = P; B, Bp = Q
    return mm(A, B), madd(mm(Ap, B), mm(A, Bp))

def full_pair(k):
    A, Ap = pairmul(pairmul(mat_pair(k, wr, DR), mat_pair(k, w2, D2)), mat_pair(k, w1, D1))
    y, p = A[0][0]+kap*A[0][1], A[1][0]+kap*A[1][1]
    yp, pp = Ap[0][0]+kap*Ap[0][1], Ap[1][0]+kap*Ap[1][1]
    return p+kap*y, pp+kap*yp

def left_pair(k):
    A, Ap = pairmul(mat_pair(k, w2, D2), mat_pair(k, w1, D1))
    y, yp = A[0][0]+kap*A[0][1], Ap[0][0]+kap*Ap[0][1]
    return y, yp

def right_pair(k):
    y = iv.cos(k/2)+kap/k*iv.sin(k/2)
    yp = -iv.sin(k/2)/2+kap*(iv.cos(k/2)/(2*k)-iv.sin(k/2)/(k*k))
    return y, yp

# Point functions for root seeds.
def mat_mp(k, h, D):
    z=k*h/mp.sqrt(D); c,s=mp.cos(z),mp.sin(z)
    return [[c,s/(mp.sqrt(D)*k)],[-mp.sqrt(D)*k*s,c]]

def mm_mp(A,B):
    return [[sum(A[i][q]*B[q][j] for q in range(2)) for j in range(2)] for i in range(2)]

def full_mp(k):
    M=mm_mp(mat_mp(k,mp.mpf(1)/2,1),mm_mp(mat_mp(k,mp.mpf(4)/33,mp.mpf(1)/4),mat_mp(k,mp.mpf(25)/66,25)))
    return M[1][0]+4*M[1][1]+4*(M[0][0]+4*M[0][1])

def left_mp(k):
    M=mm_mp(mat_mp(k,mp.mpf(4)/33,mp.mpf(1)/4),mat_mp(k,mp.mpf(25)/66,25))
    return M[0][0]+4*M[0][1]

def right_mp(k):
    return mp.cos(k/2)+4*mp.sin(k/2)/k

def mat_float(k,h,D):
    z=k*h/math.sqrt(D); c,s=math.cos(z),math.sin(z)
    return np.array([[c,s/(math.sqrt(D)*k)],[-math.sqrt(D)*k*s,c]])

def full_float(k):
    M=mat_float(k,.5,1)@mat_float(k,4/33,.25)@mat_float(k,25/66,25)
    return M[1,0]+4*M[1,1]+4*(M[0,0]+4*M[0,1])

def left_float(k):
    M=mat_float(k,4/33,.25)@mat_float(k,25/66,25)
    return M[0,0]+4*M[0,1]

def right_float(k):
    return math.cos(k/2)+4*math.sin(k/2)/k

def scan(fun, kmax, step, count):
    grid=np.arange(1e-5,kmax+step,step); vals=np.array([fun(float(x)) for x in grid]); out=[]
    for a,b,fa,fb in zip(grid[:-1],grid[1:],vals[:-1],vals[1:]):
        if fa*fb<0:
            x=brentq(fun,a,b,xtol=1e-13,rtol=1e-14)
            if not out or x-out[-1]>1e-7: out.append(x)
            if len(out)==count: break
    if len(out)!=count: raise RuntimeError((len(out),count,kmax))
    return out

def isolate(fun_iv, root, rad=mp.mpf('1e-30')):
    lo=mp.nstr(root-rad,80); hi=mp.nstr(root+rad,80)
    fl,fh=fun_iv(I(lo)),fun_iv(I(hi))
    assert (fl.b<0 and fh.a>0) or (fl.a>0 and fh.b<0), (lo,hi,fl,fh)
    return I([lo,hi])

# Interval Sturm-Pruefer count for a sequence of layers.
def node_count(kI, specs):
    y,p=I(1),I(4); total=0
    for h,D in specs:
        sd=iv.sqrt(D); phi=iv.atan2(p/(sd*kI),y); theta=kI*h/sd
        km=(mp.mpf(kI.a)+mp.mpf(kI.b))/2
        ym,pm,Dm,hm=mp.mpf(y.mid),mp.mpf(p.mid),mp.mpf(D.mid),mp.mpf(h.mid)
        phim=mp.atan2(pm/(mp.sqrt(Dm)*km),ym); thm=km*hm/mp.sqrt(Dm)
        low=(phim-mp.pi/2-thm)/mp.pi; high=(phim-mp.pi/2)/mp.pi
        for m in range(int(mp.floor(low))-1,int(mp.ceil(high))+2):
            z=phi-iv.pi/2-m*iv.pi
            if z.a>0 and z.b<theta.a: total+=1
            elif z.b<0 or z.a>theta.b: pass
            else: raise RuntimeError(('ambiguous Prüfer zero',m,z,theta))
        M=mat_pair(kI,h,D)[0]
        y,p=M[0][0]*y+M[0][1]*p,M[1][0]*y+M[1][1]*p
    return total

start=time.time()
# X: first 82 global roots, residues B_i for i=2,...,80.
kg_seed=scan(full_float,500,.05,82)
kg_mp=[mp.findroot(full_mp,(mp.mpf(x)-mp.mpf('1e-5'),mp.mpf(x)+mp.mpf('1e-5'))) for x in kg_seed]
kg=[isolate(lambda x:full_pair(x)[0],x) for x in kg_mp]
assert [node_count(k,[(w1,D1),(w2,D2),(wr,DR)]) for k in kg]==list(range(82))
lam=[k*k for k in kg]; lam1,c=lam[0],lam[1]
# Right R1 is reused from the existing Q30 root certificate.
kR1=I(['4.57785945620680872964282824434745928699999999999999999999999999999999997873',
       '4.57785945620680872964282844434745928700000000000000000000000000000000006073'])
R1=kR1*kR1

def PGp(k): return -full_pair(k)[1]/(2*k*24)
def PR(k): return right_pair(k)[0]/3
C=(1-c/R1)/PR(kg[1])*(c*PGp(kg[1]))/(1-c/lam1)
eta=[]; BX=[]
for i in range(2,81):
    ln=lam[i]; e=ln-c
    b=C*PR(kg[i])/(1-ln/R1)*(1-ln/lam1)*(1-ln/c)/PGp(kg[i])
    eta.append(e); BX.append(b)

# Z: 20 right and left half-spectrum roots, enough at epsilon=0.035.
N_Z=20
def right_phase_mp(k):
    return k/2-mp.atan(mp.mpf(4)/k)

def left_phase_mp(k):
    aa=mp.mpf(5)*k/66-mp.atan(mp.mpf(4)/(5*k))
    sn,cs=mp.sin(aa),mp.cos(aa)
    shift=mp.atan(9*sn*cs/(cs*cs+10*sn*sn))
    return aa+shift+8*k/33

kr_mp=[]; kl_mp=[]
for j in range(1,N_Z+2):
    target=(mp.mpf(j)-mp.mpf('0.5'))*mp.pi
    kr_mp.append(brentq(lambda x: float(right_phase_mp(mp.mpf(x))-target), (2*j-1)*math.pi, 2*j*math.pi, xtol=1e-13, rtol=1e-14))
    kl_mp.append(brentq(lambda x: float(left_phase_mp(mp.mpf(x))-target), 1e-5, 18*N_Z, xtol=1e-13, rtol=1e-14))
kr_mp=[mp.findroot(right_mp,(mp.mpf(x)-mp.mpf('1e-5'),mp.mpf(x)+mp.mpf('1e-5'))) for x in kr_mp]
kl_mp=[mp.findroot(left_mp,(mp.mpf(x)-mp.mpf('1e-5'),mp.mpf(x)+mp.mpf('1e-5'))) for x in kl_mp]
kr=[isolate(lambda x:right_pair(x)[0],x) for x in kr_mp]
kl=[isolate(lambda x:left_pair(x)[0],x) for x in kl_mp]
for j,k in enumerate(kr, start=1):
    target=(I(j)-I('0.5'))*iv.pi
    phase=k/2-iv.atan2(kap,k)
    assert phase.a<target.b and phase.b>target.a
for j,k in enumerate(kl, start=1):
    target=(I(j)-I('0.5'))*iv.pi
    aa=5*k/66-iv.atan2(I(4),5*k)
    sn,cs=iv.sin(aa),iv.cos(aa)
    phase=aa+iv.atan2(9*sn*cs,cs*cs+10*sn*sn)+8*k/33
    assert phase.a<target.b and phase.b>target.a
RR=[k*k for k in kr]; LL=[k*k for k in kl]
# C0 and Z residues.
C0=(right_pair(kg[1])[0]/(1-c/R1))/(left_pair(kg[1])[0]/(1-c/LL[0]))
AZ=[]; rho=[]
for j in range(1,N_Z+1):
    kj=kr[j]; Rj=RR[j]
    Aj=-2*C0*kj*left_pair(kj)[0]/right_pair(kj)[1]*(1-Rj/R1)/(1-Rj/LL[0])
    AZ.append(Aj); rho.append(Rj-c)

# Certified X tails reused from the 80-digit N_X certificate at tau=0.0015.
a=I('0.0015'); eps=I('0.035'); twoeps=I('0.070')
T0=I('3e-49'); T1=I('2e-42'); T2=I('1.3e-35'); FTAIL=I('4e-54')

# Generic X density/CDF values with outward tail radii.
def xjets(t):
    ex=[iv.exp(-eta[i]*t) for i in range(len(eta))]
    f=sum((BX[i]*ex[i] for i in range(len(eta))),I(0))
    fp=sum((-eta[i]*BX[i]*ex[i] for i in range(len(eta))),I(0))
    fpp=sum((eta[i]**2*BX[i]*ex[i] for i in range(len(eta))),I(0))
    F=I(1)-sum((BX[i]/eta[i]*ex[i] for i in range(len(eta))),I(0))
    return f+I([-T0.b,T0.b]),F+I([-FTAIL.b,FTAIL.b]),fp+I([-T1.b,T1.b]),fpp+I([-T2.b,T2.b])

def psi(t):
    f,F,fp,_=xjets(t)
    assert F.a>0
    return fp/F

# Isolate the unique minimum of psi_X using N_X signs and the archived N_X'>0 box.
u_lo=I('0.0144307'); u_hi=I('0.0144308')
def NX(t):
    f,F,fp,fpp=xjets(t)
    return fpp*F-fp*f
assert NX(I('0.0144307')).b<0
assert NX(I('0.0144308')).a>0
# N_X' > 1.55e7 on [0.0144,0.0145] is reused from the certified source.
u0=I(['0.0144307','0.0144308'])
psi0=psi(u0)

# Z tail: |A_j| <= 266 j, pi^2 j^2 <= rho_j <= 4 pi^2 j^2.
def gaussian_tail(power, start, tau):
    j=I(start)
    term=j**power*iv.exp(-iv.pi**2*tau*j*j)
    ratio=((j+1)/j)**power*iv.exp(-iv.pi**2*tau*(2*j+1))
    assert ratio.b<1
    return term/(1-ratio)
ZTAIL0=I(266)*gaussian_tail(1,N_Z+1,eps)
ZTAIL1=I(266)*(4*iv.pi**2)*gaussian_tail(3,N_Z+1,eps)
S0=sum((AZ[j]*iv.exp(-rho[j]*eps) for j in range(N_Z)),I(0))+I([-ZTAIL0.b,ZTAIL0.b])
S1=sum((AZ[j]*rho[j]*iv.exp(-rho[j]*eps) for j in range(N_Z)),I(0))+I([-ZTAIL1.b,ZTAIL1.b])
assert S0.a>0
M=S1/S0  # M=-ell_Z(epsilon)
assert M.a>0
rho2=rho[0]

# Exact exponential integrals of the X spectral expansion.
def exp_int(lamv, lo, hi):
    return (iv.exp(lamv*hi)-iv.exp(lamv*lo))/lamv

def integral_F_exp(lamv, lo, hi):
    out=exp_int(lamv,lo,hi)
    for b,e in zip(BX,eta):
        out -= b/e*(iv.exp((lamv-e)*hi)-iv.exp((lamv-e)*lo))/(lamv-e)
    # omitted X tail in F, uniformly bounded by FTAIL at lo >= 0.0015
    err=(hi-lo)*iv.exp(lamv*hi)*FTAIL
    return out+I([-err.b,err.b])

def integral_fp_exp(lamv, lo, hi):
    out=I(0)
    for b,e in zip(BX,eta):
        out -= b*e*(iv.exp((lamv-e)*hi)-iv.exp((lamv-e)*lo))/(lamv-e)
    err=(hi-lo)*iv.exp(lamv*hi)*T1
    return out+I([-err.b,err.b])

# Positive lobe lower bound.
psi_eps=psi(eps); psi_2eps=psi(twoeps)
score_gain=psi_2eps-psi_eps
assert score_gain.a>0
IP=integral_F_exp(rho2,a,eps)
assert IP.a>0
positive_lower=(score_gain*IP).a

# Negative lobe upper bound on [0,u0]. On [a,u0] integrate exactly; on [0,a]
# use integration by parts and monotonicity of F_X.
IN_fp=integral_fp_exp(M,a,u_hi)
IN_F=integral_F_exp(M,a,u_hi)
IN_comp=IN_fp-psi0.a*IN_F  # psi0.a is a lower bound on the negative minimum
assert IN_comp.b>0
f_a,F_a,_,_=xjets(a)
Nopt=iv.exp(M*u_hi)*(f_a.b+abs(psi0.a)*u_hi*F_a.b)
negative_upper=IN_comp.b+Nopt.b
D_lower=positive_lower-negative_upper

print('ROBIN_LATE_SCALAR_D_CERTIFICATE')
print('runtime',time.time()-start,'python',sys.version.split()[0],'mpmath',mp.__version__,'numpy',np.__version__,'scipy',__import__('scipy').__version__,'platform',platform.platform())
print('X roots',len(kg),'X residues',len(BX),'Z right/left roots',len(kr),len(kl),'Pruefer indices verified')
print('u0 bracket',u0)
print('psi_X(u0) enclosure',psi0)
print('rho2 enclosure',rho2)
print('ell_Z(epsilon)=-M enclosure',-M)
print('M enclosure',M)
print('psi_X(epsilon)',psi_eps)
print('psi_X(2epsilon)',psi_2eps)
print('score gain',score_gain)
print('positive integral IP',IP)
print('positive lobe lower',positive_lower)
print('negative compact integral upper',IN_comp.b)
print('f_X(a),F_X(a)',f_a,F_a)
print('optical negative-tail upper',Nopt.b)
print('negative lobe total upper',negative_upper)
print('D(epsilon) certified lower',D_lower)
assert D_lower>0
print('PASS: Delta(t) >= f_Z(t)/F_T(t) * D_lower > 0 for all t >=',2*float(eps.a))
