import math, time, platform, sys
import mpmath as mp
import numpy as np
from mpmath import iv
from scipy.optimize import brentq
mp.mp.dps=70
iv.dps=50
I=iv.mpf
K=I(4)
N_X=100
N_Z=49

def mm(A,B):
    return [[A[0][0]*B[0][0]+A[0][1]*B[1][0],A[0][0]*B[0][1]+A[0][1]*B[1][1]],
            [A[1][0]*B[0][0]+A[1][1]*B[1][0],A[1][0]*B[0][1]+A[1][1]*B[1][1]]]
def mat_iv(k,h,D):
    sd=iv.sqrt(D); z=k*h/sd; c=iv.cos(z); s=iv.sin(z)
    return [[c,s/(sd*k)],[-sd*k*s,c]]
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

def node_count(k):
    y=mp.mpf(1); p=mp.mpf(4); count=0
    for h,D in [(mp.mpf(25)/66,mp.mpf(25)),(mp.mpf(4)/33,mp.mpf(1)/4),(mp.mpf(1)/2,mp.mpf(1))]:
        phi=mp.atan2(p/(mp.sqrt(D)*k),y)
        theta=k*h/mp.sqrt(D)
        base=phi+mp.pi/2
        mmin=mp.floor(-base/mp.pi)+1
        mmax=mp.ceil((theta-base)/mp.pi)-1
        count += max(0,int(mmax-mmin+1))
        M=mat_mp(k,h,D)
        y,p=M[0][0]*y+M[0][1]*p,M[1][0]*y+M[1][1]*p
    return count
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
                out.append(mp.findroot(lambda q: full_mp(q) if fun is full_float else right_mp(q), (mp.mpf(x)-mp.mpf('1e-5'),mp.mpf(x)+mp.mpf('1e-5'))))
            if len(out)==count: break
    if len(out)!=count: raise RuntimeError((len(out),count))
    return out

def isolate(fun_iv,root,rad):
    lo=mp.nstr(root-rad,85); hi=mp.nstr(root+rad,85)
    fl=fun_iv(I(lo)); fh=fun_iv(I(hi))
    assert (fl.b<0 and fh.a>0) or (fl.a>0 and fh.b<0),(lo,hi,fl,fh)
    return I([lo,hi])
def lo(x): return mp.make_mpf(x._mpi_[0])
def hi(x): return mp.make_mpf(x._mpi_[1])
def absmax(x): return max(abs(lo(x)),abs(hi(x)))
def sym(e): return I([-e.b,e.b])

start=time.time()
# X global spectrum: 102 roots, each isolated with 1e-35 wave-number half-width.
kg_seed=scan(full_float,500,.05,102)
kg=[mp.findroot(full_mp,(x-mp.mpf('1e-5'),x+mp.mpf('1e-5'))) for x in kg_seed]
node_counts=[node_count(k) for k in kg]
assert node_counts==list(range(len(kg)))
lamI=[isolate(lambda q:full_pair_iv(q)[0],x,mp.mpf('1e-35')) for x in kg]
# Reuse the previously certified fixed L1 normalization and isolate right roots R1...R101.
kL1=I(['3.77267640109840874200470548869422075099999999999999999999999999999999997198','3.77267640109840874200470568869422075100000000000000000000000000000000001776'])
right_seed=[]
for j in range(1,151):
    x=brentq(right_float,(2*j-1)*math.pi+1e-9,2*j*math.pi-1e-9,xtol=1e-13,rtol=1e-14)
    right_seed.append(mp.findroot(right_mp,(mp.mpf(x)-mp.mpf('1e-5'),mp.mpf(x)+mp.mpf('1e-5'))))
krI=[isolate(lambda q:right_pair_iv(q)[0],x,mp.mpf('1e-30')) for x in right_seed]
for j,kI in enumerate(krI,start=1):
    assert kI.a>(2*j-1)*iv.pi and kI.b<2*j*iv.pi
# X density residues and rates, all interval-valued.
lam=[q*q for q in lamI]; c=lam[1]; lam1=lam[0]; R1=krI[0]**2

def PGp(k): return -full_pair_iv(k)[1]/(2*k*24)
def PR(k): return right_pair_iv(k)[0]/3
C=(1-c/R1)/PR(lamI[1])*(c*PGp(lamI[1]))/(1-c/lam1)
eta=[]; BX=[]
for i in range(2,102):
    ln=lam[i]; eta.append(ln-c)
    BX.append(C*PR(lamI[i])/(1-ln/R1)*(1-ln/lam1)*(1-ln/c)/PGp(lamI[i]))
# Z right-half residues, reuse certified L1,R1,lambda2 intervals from Q30.
kR1=I(['4.57785945620680872964282824434745928699999999999999999999999999999999997873','4.57785945620680872964282844434745928700000000000000000000000000000000006073'])
kc=I(['3.97506264914715939438336797080267273199999999999999999999999999999999998388','3.97506264914715939438336817080267273200000000000000000000000000000000002965'])
# Z left and right characteristic factors.
def left_pair_iv_z(k):
    M,Mp=pairmul_iv(mat_pair_iv(k,I(4)/33,I(1)/4),mat_pair_iv(k,I(25)/66,I(25)))
    return M[0][0]+4*M[0][1],Mp[0][0]+4*Mp[0][1]
cz=kc**2; L1=kL1**2; R1z=kR1**2
krZ=[kR1]
for j in range(2,151):
    x=right_seed[j-1]
    krZ.append(isolate(lambda q:right_pair_iv(q)[0],x,mp.mpf('1e-30')))
for j,kI in enumerate(krZ,start=1):
    assert kI.a>(2*j-1)*iv.pi and kI.b<2*j*iv.pi
RR=[q*q for q in krZ]
C0=(right_pair_iv(kc)[0]/(1-cz/R1z))/(left_pair_iv_z(kc)[0]/(1-cz/L1))
AZ=[]; rho=[]
for j in range(2,151):
    k=krZ[j-1]; Rj=RR[j-1]
    Aj=-2*C0*k*left_pair_iv_z(k)[0]/right_pair_iv(k)[1]*(1-Rj/R1z)/(1-Rj/L1)
    AZ.append(Aj); rho.append(Rj-cz)

# Interval spectral tails at the origin argument floors.
def gaussian_tail(power,alpha,tau,start):
    j=start
    term=I(j)**power*iv.exp(-alpha*I(j)**2*tau)
    ratio=(I(j+1)/j)**power*iv.exp(-alpha*(2*j+1)*tau)
    assert ratio.b<1
    return term/(1-ratio)
def ztail(k,tmin): return I('265.424329828643')*(4*iv.pi**2)**k*gaussian_tail(2*k+1,iv.pi**2,tmin,151)
def xtail(k,tmin): return I('3e7')*(100*iv.pi**2)**k*gaussian_tail(2*k+2,I('2.4'),tmin,101)
def add_tail(v,e): return v+sym(e)

def zS(t,order):
    tmin=I(mp.nstr(lo(t),70))
    S=[sum(AZ[j]*rho[j]**k*iv.exp(-rho[j]*t) for j in range(len(AZ))) for k in range(order)]
    for k in range(order): S[k]=add_tail(S[k],ztail(k,tmin))
    return S
def xfs(t,order):
    tmin=I(mp.nstr(lo(t),70))
    fs=[sum(((-eta[j])**k)*BX[j]*iv.exp(-eta[j]*t) for j in range(len(BX))) for k in range(order)]
    for k in range(order): fs[k]=add_tail(fs[k],xtail(k,tmin))
    F=1-sum(BX[j]/eta[j]*iv.exp(-eta[j]*t) for j in range(len(BX)))
    F=add_tail(F,I('3e7')/I('2.4')*gaussian_tail(0,I('2.4'),tmin,101))
    return fs,F

def NX(t):
    fs,F=xfs(t,4); f,fp,fpp,fppp=fs
    return fpp*F-fp*f, fppp*F-fp*fp
def QZ(t):
    S=zS(t,4); s0,s1,s2,s3=S
    return s0*s2-s1*s1, s1*s2-s0*s3

# Interval Newton contractions on the previously certified broad brackets.
a_broad=I(['0.0144','0.0145']); z_broad=I(['0.01102','0.01103'])
a0=I('0.01445'); z0=I('0.011025')
NX0,NXp0=NX(a0); Q0,Qp0=QZ(z0)
# Existing derivative lower bounds on the full broad brackets.
Da=I(['15569900','1e100']); Dz=I(['1056813181','1e100'])
Ja=a0-NX0/Da; Jz=z0-Q0/Dz
aI=I([max(lo(a_broad),lo(Ja)),min(hi(a_broad),hi(Ja))]); zI=I([max(lo(z_broad),lo(Jz)),min(hi(z_broad),hi(Jz))])
# The density tails were included in NX0/Q0; the root brackets are then refined by interval Newton.
# Evaluate derivative positivity on the contracted brackets.
NXa,NXpa=NX(aI); Qz,Qzp=QZ(zI)
assert NXpa.a>0 and Qzp.a>0
# A second interval-Newton step uses the local derivative enclosures.
Ja2=a0-NX0/NXpa; Jz2=z0-Q0/Qzp
aI=I([max(lo(aI),lo(Ja2)),min(hi(aI),hi(Ja2))])
zI=I([max(lo(zI),lo(Jz2)),min(hi(zI),hi(Jz2))])
NXa,NXpa=NX(aI); Qz,Qzp=QZ(zI)
assert NXpa.a>0 and Qzp.a>0

# Derivative polynomials for B(0) and Taylor remainder.
def c3(t):
 S=zS(t,6); m=[None]+[S[k]/S[0] for k in range(1,6)]
 return m[5]-5*m[1]*m[4]-10*m[2]*m[3]+20*m[1]**2*m[3]+30*m[1]*m[2]**2-60*m[1]**3*m[2]+24*m[1]**5
def c5(t):
 S=zS(t,8); m=[None]+[S[k]/S[0] for k in range(1,8)]
 return (720*m[1]**7-2520*m[1]**5*m[2]+840*m[1]**4*m[3]+m[1]**3*(2520*m[2]**2-210*m[4])+m[1]**2*(-1260*m[2]*m[3]+42*m[5])+m[1]*(-630*m[2]**3+210*m[2]*m[4]+140*m[3]**2-7*m[6])+210*m[2]**2*m[3]-21*m[2]*m[5]-35*m[3]*m[4]+m[7])
def h4(t):
 fs,F=xfs(t,5); r=[v/F for v in fs]; r0,r1,r2,r3,r4=r
 return r4-5*r0*r3-10*r1*r2+20*r0**2*r2+30*r0*r1**2-60*r0**3*r1+24*r0**5
def h6(t):
 fs,F=xfs(t,7); r=[v/F for v in fs]; r0,r1,r2,r3,r4,r5,r6=r
 return (720*r0**7-2520*r0**5*r1+840*r0**4*r2+r0**3*(2520*r1**2-210*r3)+r0**2*(-1260*r1*r2+42*r4)+r0*(-630*r1**3+210*r1*r3+140*r2**2-7*r5)+210*r1**2*r2-21*r1*r4-35*r2*r3+r6)
B0=-2*c3(zI)-2*h4(aI)
S=I(['0','0.0001'])
terms=[c5(zI-S),c5(zI+S),h6(aI+S),h6(aI-S)]
Mup=sum([abs(v).b for v in terms],I(0))
r0=I('0.0001')
Blower=B0.a-Mup*r0**2/2

print('FULL_CHARACTERISTIC_INTERVAL_PROPAGATION')
print('X characteristic roots',len(lamI),'halfwidths 1e-35; Sturm node counts',len(node_counts),'verified; residues interval-valued')
print('Z right roots',len(krZ),'phase-cell brackets verified; residues interval-valued')
print('X derived root interval',aI)
print('Z derived root interval',zI)
print('NX midpoint residual interval',NX0)
print('QZ midpoint residual interval',Q0)
print('NX derivative on contracted root interval',NXpa)
print('QZ derivative on contracted root interval',Qzp)
print('B0 full interval',B0)
print('M upper',Mup)
print('B lower on [0,1e-4]',Blower)
print('runtime',time.time()-start,'python',sys.version.split()[0],'mpmath',mp.__version__,'numpy',np.__version__,'scipy',__import__('scipy').__version__,'platform',platform.platform(),'cpu',__import__('os').cpu_count(),'GPU not used')
print('STATUS: characteristic root/residue interval propagation included for finite roots; analytic density tails included. Check if interval Newton contractions and tail formulas passed.')

# Taylor-box interval evaluation of D'' on the compact middle interval.
def c2(t):
    S=zS(t,5); m=[None]+[S[k]/S[0] for k in range(1,5)]
    return -m[4]+4*m[1]*m[3]+3*m[2]**2-12*m[1]**2*m[2]+6*m[1]**4
def c3(t):
    S=zS(t,6); m=[None]+[S[k]/S[0] for k in range(1,6)]
    return m[5]-5*m[1]*m[4]-10*m[2]*m[3]+20*m[1]**2*m[3]+30*m[1]*m[2]**2-60*m[1]**3*m[2]+24*m[1]**5
def c4(t):
    S=zS(t,7); m=[None]+[S[k]/S[0] for k in range(1,7)]
    return (120*m[1]**6-360*m[1]**4*m[2]+120*m[1]**3*m[3]+270*m[1]**2*m[2]**2-30*m[1]**2*m[4]-120*m[1]*m[2]*m[3]+6*m[1]*m[5]-30*m[2]**3+15*m[2]*m[4]+10*m[3]**2-m[6])
def h3(t):
    fs,F=xfs(t,4); r=[v/F for v in fs]; r0,r1,r2,r3=r
    return r3-4*r0*r2-3*r1**2+12*r0**2*r1-6*r0**4
def h4(t):
    fs,F=xfs(t,5); r=[v/F for v in fs]; r0,r1,r2,r3,r4=r
    return r4-5*r0*r3-10*r1*r2+20*r0**2*r2+30*r0*r1**2-60*r0**3*r1+24*r0**5
def h5(t):
    fs,F=xfs(t,6); r=[v/F for v in fs]; r0,r1,r2,r3,r4,r5=r
    return (r5-5*r0*r4-10*r1*r3-10*r2**2+20*r0**2*r3+60*r0*r1*r2+30*r1**3-60*r0**3*r2-90*r0**2*r1**2+120*r0**4*r1-24*r0**6)
def absup(v): return max(abs(lo(v)),abs(hi(v)))
def Dsecond_taylor(rbox):
    center=(lo(rbox)+hi(rbox))/2; rad=(hi(rbox)-lo(rbox))/2
    H=I([-rad,rad]); radI=I(mp.nstr(rad,70))
    tm_zm=zI-I(mp.nstr(center,70)); tm_zp=zI+I(mp.nstr(center,70))
    tm_xp=aI+I(mp.nstr(center,70)); tm_xm=aI-I(mp.nstr(center,70))
    # First-order Taylor centers, with second-derivative absolute remainders.
    zminus_box=tm_zm+I([-rad,rad]); zplus_box=tm_zp+I([-rad,rad])
    xplus_box=tm_xp+I([-rad,rad]); xminus_box=tm_xm+I([-rad,rad])
    cm=c2(tm_zm)-c3(tm_zm)*H
    cp=c2(tm_zp)+c3(tm_zp)*H
    xm=h3(tm_xp)+h4(tm_xp)*H
    xp=h3(tm_xm)-h4(tm_xm)*H
    Rz=I([0,absup(c4(zminus_box))*rad**2/2])+I([0,absup(c4(zplus_box))*rad**2/2])
    Rx=I([0,absup(h5(xplus_box))*rad**2/2])+I([0,absup(h5(xminus_box))*rad**2/2])
    return cm-cp-xm+xp+I([-hi(Rz+Rx),hi(Rz+Rx)])
segments=[(mp.mpf('0.006'),mp.mpf('0.00915'),mp.mpf('0.00005')),
          (mp.mpf('0.00915'),mp.mpf('0.0094'),mp.mpf('0.00002'))]
accepted=[]
for left,right,width in segments:
    n=int(mp.ceil((right-left)/width))
    for j in range(n):
        l=left+(right-left)*j/n; h=left+(right-left)*(j+1)/n
        val=Dsecond_taylor(I([mp.nstr(l,50),mp.nstr(h,50)]))
        lower=lo(val)
        print('BOX',mp.nstr(l,20),mp.nstr(h,20),'LOWER',mp.nstr(lower,35),flush=True)
        if lower<=0: raise RuntimeError(('failed box',l,h,val))
        accepted.append((l,h,lower))
    print('SEGMENT_PASS',mp.nstr(left,18),mp.nstr(right,18),'boxes',n,'segment_min_lower',mp.nstr(min(x[2] for x in accepted if x[0]>=left and x[1]<=right),25),flush=True)
print('MIDDLE_6E3_TO_94E3_PASS',len(accepted),'minimum_lower',mp.nstr(min(x[2] for x in accepted),35),'runtime',time.time()-start)
