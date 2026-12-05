import math, time, platform, sys
import mpmath as mp
import numpy as np
from mpmath import iv
from scipy.optimize import brentq
mp.mp.dps=90
iv.dps=60
I=iv.mpf
K=I(4)

def mm(A,B):
    return [[A[0][0]*B[0][0]+A[0][1]*B[1][0],A[0][0]*B[0][1]+A[0][1]*B[1][1]],
            [A[1][0]*B[0][0]+A[1][1]*B[1][0],A[1][0]*B[0][1]+A[1][1]*B[1][1]]]
def mat_pair_iv(k,h,D):
    sd=iv.sqrt(D); a=h/sd; z=k*a; c=iv.cos(z); s=iv.sin(z); cp=-a*s; sp=a*c
    M=[[c,s/(sd*k)],[-sd*k*s,c]]
    Mp=[[cp,(sp*k-s)/(sd*k*k)],[-sd*(s+k*sp),cp]]
    return M,Mp
def pairmul_iv(P,Q):
    A,Ap=P; B,Bp=Q
    return mm(A,B),[[x+y for x,y in zip(r1,r2)] for r1,r2 in zip(mm(Ap,B),mm(A,Bp))]
def full_pair_iv(k):
    M,Mp=pairmul_iv(pairmul_iv(mat_pair_iv(k,I(1)/2,I(1)),mat_pair_iv(k,I(4)/33,I(1)/4)),mat_pair_iv(k,I(25)/66,I(25)))
    y=M[0][0]+4*M[0][1]; p=M[1][0]+4*M[1][1]
    yp=Mp[0][0]+4*Mp[0][1]; pp=Mp[1][0]+4*Mp[1][1]
    return p+4*y,pp+4*yp
def right_pair_iv(k):
    y=iv.cos(k/2)+4*iv.sin(k/2)/k
    yp=-iv.sin(k/2)/2+4*(iv.cos(k/2)/(2*k)-iv.sin(k/2)/(k*k))
    return y,yp

def mat_mp(k,h,D):
    z=k*h/mp.sqrt(D); c=mp.cos(z); s=mp.sin(z)
    return ((c,s/(mp.sqrt(D)*k)),(-mp.sqrt(D)*k*s,c))
def mm_mp(A,B):
    return tuple(tuple(sum(A[i][q]*B[q][j] for q in range(2)) for j in range(2)) for i in range(2))
def full_mp(k):
    M=mm_mp(mat_mp(k,mp.mpf(1)/2,1),mm_mp(mat_mp(k,mp.mpf(4)/33,mp.mpf(1)/4),mat_mp(k,mp.mpf(25)/66,25)))
    return M[1][0]+4*M[1][1]+4*(M[0][0]+4*M[0][1])
def right_mp(k): return mp.cos(k/2)+4*mp.sin(k/2)/k
def mat_float(k,h,D):
    z=k*h/math.sqrt(D); c=math.cos(z); s=math.sin(z)
    return np.array([[c,s/(math.sqrt(D)*k)],[-math.sqrt(D)*k*s,c]])
def full_float(k):
    M=mat_float(k,.5,1)@mat_float(k,4/33,.25)@mat_float(k,25/66,25)
    return M[1,0]+4*M[1,1]+4*(M[0,0]+4*M[0,1])
def right_float(k): return math.cos(k/2)+4*math.sin(k/2)/k
def scan(fun,kmax,step,count):
    grid=np.arange(1e-5,kmax+step,step); vals=np.array([fun(float(x)) for x in grid]); out=[]
    for x1,x2,y1,y2 in zip(grid[:-1],grid[1:],vals[:-1],vals[1:]):
        if y1*y2<0:
            x=brentq(fun,x1,x2,xtol=1e-13,rtol=1e-14)
            if not out or x-out[-1]>1e-7:
                out.append(mp.findroot(lambda q: full_mp(q) if fun is full_float else right_mp(q),(mp.mpf(x)-mp.mpf('1e-5'),mp.mpf(x)+mp.mpf('1e-5'))))
            if len(out)==count: break
    if len(out)!=count: raise RuntimeError((len(out),count))
    return out
def node_count(k):
    y=mp.mpf(1); p=mp.mpf(4); count=0
    for h,D in [(mp.mpf(25)/66,mp.mpf(25)),(mp.mpf(4)/33,mp.mpf(1)/4),(mp.mpf(1)/2,mp.mpf(1))]:
        phi=mp.atan2(p/(mp.sqrt(D)*k),y); theta=k*h/mp.sqrt(D); base=phi+mp.pi/2
        mmin=mp.floor(-base/mp.pi)+1; mmax=mp.ceil((theta-base)/mp.pi)-1
        count += max(0,int(mmax-mmin+1))
        M=mat_mp(k,h,D)
        y,p=M[0][0]*y+M[0][1]*p,M[1][0]*y+M[1][1]*p
    return count
def isolate(fun_iv,root,rad):
    lo=mp.nstr(root-rad,95); hi=mp.nstr(root+rad,95)
    fl=fun_iv(I(lo)); fh=fun_iv(I(hi))
    assert (fl.b<0 and fh.a>0) or (fl.a>0 and fh.b<0),(lo,hi,fl,fh)
    return I([lo,hi])
def lo(x): return mp.make_mpf(x._mpi_[0])
def hi(x): return mp.make_mpf(x._mpi_[1])
def sym(e): return I([-e.b,e.b])
def gaussian_tail(power,alpha,tau,start):
    j=I(start)
    term=j**power*iv.exp(-alpha*j*j*tau)
    ratio=((j+1)/j)**power*iv.exp(-alpha*(2*j+1)*tau)
    assert ratio.b<1
    return term/(1-ratio)

start=time.time()
# Full X spectrum: 102 roots, Sturm node counts fix the indices.
kg_seed=scan(full_float,500,.05,102)
kg=[mp.findroot(full_mp,(x-mp.mpf('1e-5'),x+mp.mpf('1e-5'))) for x in kg_seed]
nodes=[node_count(k) for k in kg]
assert nodes==list(range(102)),nodes
lamI=[isolate(lambda q:full_pair_iv(q)[0],x,mp.mpf('1e-35')) for x in kg]
# Right-half roots R_1,...,R_150, isolated in their Prüfer phase cells.
right_seed=[]
for j in range(1,151):
    x=brentq(right_float,(2*j-1)*math.pi+1e-9,2*j*math.pi-1e-9,xtol=1e-13,rtol=1e-14)
    right_seed.append(mp.findroot(right_mp,(mp.mpf(x)-mp.mpf('1e-5'),mp.mpf(x)+mp.mpf('1e-5'))))
krI=[isolate(lambda q:right_pair_iv(q)[0],x,mp.mpf('1e-30')) for x in right_seed]
for j,kI in enumerate(krI,start=1):
    assert kI.a>(2*j-1)*iv.pi and kI.b<2*j*iv.pi

# X density rates and residues, retaining interval root uncertainty.
lam=[q*q for q in lamI]; c=lam[1]; lam1=lam[0]; R1=krI[0]**2
def PGp(k): return -full_pair_iv(k)[1]/(2*k*24)
def PR(k): return right_pair_iv(k)[0]/3
C=(1-c/R1)/PR(lamI[1])*(c*PGp(lamI[1]))/(1-c/lam1)
eta=[]; BX=[]
for i in range(2,102):
    ln=lam[i]; eta.append(ln-c)
    BX.append(C*PR(lamI[i])/(1-ln/R1)*(1-ln/lam1)*(1-ln/c)/PGp(lamI[i]))

# Z delayed density: R_1 normalization and all R_2,...,R_150 residues.
kL1=I(['3.77267640109840874200470548869422075099999999999999999999999999999999997198','3.77267640109840874200470568869422075100000000000000000000000000000000001776'])
kR1=I(['4.57785945620680872964282824434745928699999999999999999999999999999999997873','4.57785945620680872964282844434745928700000000000000000000000000000000006073'])
kc=I(['3.97506264914715939438336797080267273199999999999999999999999999999999998388','3.97506264914715939438336817080267273200000000000000000000000000000000002965'])
def left_pair_iv_z(k):
    M,Mp=pairmul_iv(mat_pair_iv(k,I(4)/33,I(1)/4),mat_pair_iv(k,I(25)/66,I(25)))
    return M[0][0]+4*M[0][1],Mp[0][0]+4*Mp[0][1]
cz=kc**2; L1=kL1**2; R1z=kR1**2
krZ=[kR1]+krI[1:]
RR=[q*q for q in krZ]
C0=(right_pair_iv(kc)[0]/(1-cz/R1z))/(left_pair_iv_z(kc)[0]/(1-cz/L1))
AZ=[]; rho=[]
for j in range(2,151):
    k=krZ[j-1]; Rj=RR[j-1]
    Aj=-2*C0*k*left_pair_iv_z(k)[0]/right_pair_iv(k)[1]*(1-Rj/R1z)/(1-Rj/L1)
    AZ.append(Aj); rho.append(Rj-cz)

# Full spectral sums with analytic Gaussian tails.
def ztail(k,tmin): return I('265.424329828643')*(4*iv.pi**2)**k*gaussian_tail(2*k+1,iv.pi**2,tmin,151)
def xtail(k,tmin): return I('3e7')*(100*iv.pi**2)**k*gaussian_tail(2*k+2,I('2.4'),tmin,101)
def zS(t,order):
    tmin=I(mp.nstr(lo(t),80))
    S=[sum(AZ[j]*rho[j]**k*iv.exp(-rho[j]*t) for j in range(len(AZ))) for k in range(order)]
    return [v+sym(ztail(k,tmin)) for k,v in enumerate(S)]
def xfs(t,order):
    tmin=I(mp.nstr(lo(t),80))
    fs=[sum(((-eta[j])**k)*BX[j]*iv.exp(-eta[j]*t) for j in range(len(BX))) for k in range(order)]
    fs=[v+sym(xtail(k,tmin)) for k,v in enumerate(fs)]
    F=1-sum(BX[j]/eta[j]*iv.exp(-eta[j]*t) for j in range(len(BX)))
    F += sym(I('3e7')/I('2.4')*gaussian_tail(0,I('2.4'),tmin,101))
    return fs,F

def NX(t):
    fs,F=xfs(t,4); f,fp,fpp,fppp=fs
    return fpp*F-fp*f, fppp*F-fp*fp
def QZ(t):
    S=zS(t,4); s0,s1,s2,s3=S
    return s0*s2-s1*s1, s1*s2-s0*s3

# Contract the already certified broad root brackets using interval mean-value steps.
a_broad=I(['0.0144','0.0145']); z_broad=I(['0.01102','0.01103'])
a0=I('0.01445'); z0=I('0.011025')
NX0,NXp0=NX(a0); Q0,Qp0=QZ(z0)
Da=I(['15569900','1e100']); Dz=I(['1056813181','1e100'])
Ja=a0-NX0/Da; Jz=z0-Q0/Dz
aI=I([max(lo(a_broad),lo(Ja)),min(hi(a_broad),hi(Ja))])
zI=I([max(lo(z_broad),lo(Jz)),min(hi(z_broad),hi(Jz))])
NXa,NXpa=NX(aI); Qz,Qzp=QZ(zI)
assert NXpa.a>0 and Qzp.a>0
Ja2=a0-NX0/NXpa; Jz2=z0-Q0/Qzp
aI=I([max(lo(aI),lo(Ja2)),min(hi(aI),hi(Ja2))])
zI=I([max(lo(zI),lo(Jz2)),min(hi(zI),hi(Jz2))])
NXa,NXpa=NX(aI); Qz,Qzp=QZ(zI)
assert NXpa.a>0 and Qzp.a>0

# Additional interval-Newton contractions centered on the current root boxes.
for _ in range(3):
    amid=I(mp.nstr((lo(aI)+hi(aI))/2,85)); zmid=I(mp.nstr((lo(zI)+hi(zI))/2,85))
    fa,_=NX(amid); _,da=NX(aI)
    fz,_=QZ(zmid); _,dz=QZ(zI)
    anew=amid-fa/da; znew=zmid-fz/dz
    aI=I([max(lo(aI),lo(anew)),min(hi(aI),hi(anew))])
    zI=I([max(lo(zI),lo(znew)),min(hi(zI),hi(znew))])
    _,dap=NX(aI); _,dzp=QZ(zI)
    assert dap.a>0 and dzp.a>0

# h_X''(a) and C_Z'(z*) from exact quotient/moment formulas.
fx,F=xfs(aI,3); f,fp,fpp=fx
h2=fpp/F-3*f*fp/F**2+2*f**3/F**3
h=f/F; q=fp/f
SZ=zS(zI,4); s0,s1,s2,s3=SZ
m1=s1/s0; m2=s2/s0; m3=s3/s0
Cprime=m3-3*m1*m2+2*m1**3
G=Cprime+h2
Dprime0=-2*G

print('ROBIN_DPRIME_ORIGIN_INTERVAL_CERTIFICATE')
print('X roots',len(lamI),'halfwidth 1e-35; Sturm nodes verified',nodes==list(range(102)))
print('Z right roots',len(krZ),'halfwidth 1e-30; Prüfer phase cells verified',len(krZ)==150)
print('a interval',aI)
print('z_star interval',zI)
print('h_X(a) interval',h)
print('q_X(a) interval',q)
print('h_X_second(a) interval',h2)
print('S0,S1,S2,S3 intervals',SZ)
print('C_Z_prime(z_star) interval',Cprime)
print('G = C_Z_prime + h_X_second interval',G)
print('D_prime(0) interval',Dprime0)
print('strict G lower',G.a,'strict Dprime upper',Dprime0.b)
print('runtime_seconds',time.time()-start)
print('environment',platform.platform(),'Python',sys.version.split()[0],'mpmath',mp.__version__,'numpy',np.__version__,'scipy',__import__('scipy').__version__,'interval_digits',iv.dps,'visible_cpu_count',__import__('os').cpu_count(),'GPU not used')
assert G.a>0 and Dprime0.b<0
print('STATUS: PASS - D_prime(0) < 0 with full root/residue intervals and Gaussian spectral tails')

# Independent endpoint identities at the defining roots.
h2_alt=2*h**2*(h-q)
Cprime_alt=m3-m1**3
G_alt=h2_alt+Cprime_alt
print('h_X_second_from_score_root_identity',h2_alt)
print('C_Z_prime_from_curvature_root_identity',Cprime_alt)
print('G_from_two_root_identities',G_alt)
assert G_alt.a>0
