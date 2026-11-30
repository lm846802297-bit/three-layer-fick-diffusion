import math, time, platform, sys
import mpmath as mp
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad

mp.mp.dps=60
N=int(sys.argv[1]) if len(sys.argv)>1 else 400

def mat(k,h,D):
    z=k*h/mp.sqrt(D); c=mp.cos(z); s=mp.sin(z)
    return ((c,s/(mp.sqrt(D)*k)),(-mp.sqrt(D)*k*s,c))
def mm(A,B):
    return tuple(tuple(sum(A[i][q]*B[q][j] for q in range(2)) for j in range(2)) for i in range(2))
def full(k):
    M=mm(mat(k,mp.mpf(1)/2,1),mm(mat(k,mp.mpf(4)/33,mp.mpf(1)/4),mat(k,mp.mpf(25)/66,25)))
    y=M[0][0]+4*M[0][1]; p=M[1][0]+4*M[1][1]
    return p+4*y
def left(k):
    M=mm(mat(k,mp.mpf(4)/33,mp.mpf(1)/4),mat(k,mp.mpf(25)/66,25))
    return M[0][0]+4*M[0][1]
def right(k): return mp.cos(k/2)+4*mp.sin(k/2)/k

def matf(k,h,D):
    z=k*h/math.sqrt(D); c=math.cos(z); s=math.sin(z)
    return np.array([[c,s/(math.sqrt(D)*k)],[-math.sqrt(D)*k*s,c]])
def fullf(k):
    M=matf(k,.5,1)@matf(k,4/33,.25)@matf(k,25/66,25)
    return M[1,0]+4*M[1,1]+4*(M[0,0]+4*M[0,1])
def leftf(k):
    M=matf(k,4/33,.25)@matf(k,25/66,25)
    return M[0,0]+4*M[0,1]
def rightf(k): return math.cos(k/2)+4*math.sin(k/2)/k

def roots(funmp,funf,kmax,count):
    grid=np.arange(1e-5,kmax+.05,.05); vals=np.array([funf(float(x)) for x in grid]); out=[]
    for x1,x2,y1,y2 in zip(grid[:-1],grid[1:],vals[:-1],vals[1:]):
        if y1*y2<0:
            z=brentq(funf,x1,x2,xtol=1e-13,rtol=1e-14)
            if not out or z-out[-1]>1e-7: out.append(z)
            if len(out)==count: break
    if len(out)!=count: raise RuntimeError((len(out),count))
    return [mp.mpf(str(x)) for x in out]

def mat_pair(k,h,D):
    sd=mp.sqrt(D); z=k*h/sd; c=mp.cos(z); s=mp.sin(z)
    cp=-h/sd*s; sp=h/sd*c
    return ((c,s/(sd*k)),(-sd*k*s,c)),((cp,(sp*k-s)/(sd*k*k)),(-sd*(s+k*sp),cp))
def pairmul(P,Q):
    A,Ap=P; B,Bp=Q
    return mm(A,B),tuple(tuple(sum(Ap[i][q]*B[q][j]+A[i][q]*Bp[q][j] for q in range(2)) for j in range(2)) for i in range(2))
def left_pair(k):
    M,Mp=pairmul(mat_pair(k,mp.mpf(4)/33,mp.mpf(1)/4),mat_pair(k,mp.mpf(25)/66,25))
    return M[0][0]+4*M[0][1],Mp[0][0]+4*Mp[0][1]
def right_pair(k):
    y=right(k); yp=-mp.sin(k/2)/2+4*(mp.cos(k/2)/(2*k)-mp.sin(k/2)/(k*k))
    return y,yp

start=time.time()
kg=roots(full,fullf,7*N,N+2)
kr=roots(right,rightf,7*N,N+1)
kl=roots(left,leftf,18*N,N+1)
lam=[x*x for x in kg]; RR=[x*x for x in kr]; LL=[x*x for x in kl]
c=lam[1]; eta=[lam[i]-c for i in range(2,N+2)]
rho=[RR[i]-c for i in range(1,N+1)]; sigma=[LL[i]-c for i in range(1,N+1)]
rho2=rho[0]
L1=mp.mpf('3.772676401098408742004705588694220751')**2; R1=RR[0]
def PGp(k): return -mp.diff(full,k)/(2*k*24)
def PR(k): return right(k)/3
C=((1-c/R1)/PR(mp.sqrt(c))*(c*PGp(kg[1]))/(1-c/lam[0]))
BX=[]
for i in range(2,N+2):
    ln=lam[i]
    BX.append(C*PR(kg[i])/(1-ln/R1)*(1-ln/lam[0])*(1-ln/c)/PGp(kg[i]))
YLc=left_pair(mp.sqrt(c))[0]; YRc=right_pair(mp.sqrt(c))[0]
C0=(YRc/(1-c/R1))/(YLc/(1-c/L1))
AZ=[]
for j in range(1,N+1):
    k=kr[j]; Rj=RR[j]
    AZ.append(-2*C0*k*left_pair(k)[0]/right_pair(k)[1]*(1-Rj/R1)/(1-Rj/L1))
BT=[]
for e,bx in zip(eta,BX):
    fac=mp.mpf(1)
    for rj,sj in zip(rho,sigma): fac *= (1-e/sj)/(1-e/rj)
    BT.append(bx*fac)

def q_edge(t):
    ex=[mp.exp(-e*t) for e in eta]
    f=mp.fsum(b*x for b,x in zip(BT,ex))
    fp=mp.fsum(-e*b*x for e,b,x in zip(eta,BT,ex))
    fpp=mp.fsum(e*e*b*x for e,b,x in zip(eta,BT,ex))
    F=1-mp.fsum(b/e*x for b,e,x in zip(BT,eta,ex))
    I=mp.fsum(b*(mp.exp(-e*t)-mp.exp(-rho2*t))/(rho2-e) for b,e in zip(BT,eta))
    Ip=f-rho2*I; Ipp=fp-rho2*Ip
    h=f/F; A=-(fp/F-h*h)
    Q=Ipp/F-2*h*Ip/F+(h*h+A)*(I/F)
    return Q,f,F,fp,fpp,h,A

troot=mp.findroot(lambda x:q_edge(x)[0],(mp.mpf('.0176'),mp.mpf('.0178')))
Q,fT,FT,fpT,fppT,h,A=q_edge(troot)
qtheta=fpT/fT; Ctheta=qtheta*qtheta-fppT/fT
rrev=h-qtheta
Gamma=rrev*(h+(rho2-h)*rrev/(rho2+h))

earr=np.array([float(x) for x in eta]); bxarr=np.array([float(x) for x in BX])
azarr=np.array([float(x) for x in AZ]); rarr=np.array([float(x) for x in rho])
tt=float(troot); ff=float(fT)
def fxpack(u):
    ex=np.exp(-earr*u); fv=np.dot(bxarr,ex); fpv=np.dot(-earr*bxarr,ex); fppv=np.dot(earr**2*bxarr,ex)
    qv=fpv/fv; cx=qv*qv-fppv/fv
    return fv,qv,cx
def fzv(s): return float(np.dot(azarr,np.exp(-rarr*s)))
def ix_integrand(u):
    fv,qv,cx=fxpack(u); return fv*cx*fzv(tt-u)/ff

ulo=0.001; uhi=tt-0.001; nbins=2000
nodes,weights=np.polynomial.legendre.leggauss(8)
edges=np.linspace(ulo,uhi,nbins+1); mids=(edges[:-1]+edges[1:])/2; half=(edges[1:]-edges[:-1])/2
U=mids[:,None]+half[:,None]*nodes[None,:]
ex=np.exp(-earr[:,None,None]*U[None,:,:])
fv=np.tensordot(bxarr,ex,axes=(0,0)); fpv=np.tensordot(-earr*bxarr,ex,axes=(0,0)); fppv=np.tensordot(earr**2*bxarr,ex,axes=(0,0))
qx=fpv/fv; cx=qx*qx-fppv/fv
ez=np.exp(-rarr[:,None,None]*(tt-U)[None,:,:]); fzgrid=np.tensordot(azarr,ez,axes=(0,0))
dens=fv*fzgrid/ff
pbin=half*np.sum(dens*weights[None,:],axis=1)
ixbin=half*np.sum(dens*cx*weights[None,:],axis=1)
qlo=np.array([fxpack(x)[1] for x in edges[1:]])
qhi=np.array([fxpack(x)[1] for x in edges[:-1]])
tailP=np.cumsum(pbin[::-1])[::-1]; tailS1=np.cumsum((pbin*qhi)[::-1])[::-1]; tailS2=np.cumsum((pbin*qhi*qhi)[::-1])[::-1]
Pafter=np.r_[tailP[1:],0.0]; S1after=np.r_[tailS1[1:],0.0]; S2after=np.r_[tailS2[1:],0.0]
var_lower=np.sum(pbin*(qlo*qlo*Pafter-2*qlo*S1after+S2after))
ix_compact=float(np.sum(ixbin))
ix_left=quad(ix_integrand,0.0005,0.001,epsabs=1e-8,epsrel=2e-6,limit=100)[0]
ix_right=quad(ix_integrand,tt-0.001,tt-0.0005,epsabs=1e-8,epsrel=2e-6,limit=100)[0]
# Monotonicity-based diagnostic envelopes for the remaining optical endpoint tails.
fx05,qx05,cx05=fxpack(0.0005)
left_tail_envelope=0.0005*fx05*cx05*fzv(tt-0.0005)/ff
u_grid=np.linspace(tt-0.0005,tt,101)
fxcx_vals=[fxpack(float(u))[0]*fxpack(float(u))[2] for u in u_grid]
right_tail_envelope=0.0005*max(fxcx_vals)*fzv(0.0005)/ff

print('THETA1_FIRST_EDGE_VARIANCE_REDUCTION_EXPLORATION')
print('modes',N,'finite_product_tail_not_yet_interval_bounded')
print('rho2',mp.nstr(rho2,25),'eta2',mp.nstr(eta[0],25),'sigma2',mp.nstr(sigma[0],25))
print('t_first_edge_root',mp.nstr(troot,35),'Q_at_root',mp.nstr(Q,12))
print('fT',mp.nstr(fT,25),'FT',mp.nstr(FT,25),'h',mp.nstr(h,25),'qtheta',mp.nstr(qtheta,25))
print('Ctheta',mp.nstr(Ctheta,25),'Gamma',mp.nstr(Gamma,25),'Gamma_minus_Ctheta',mp.nstr(Gamma-Ctheta,25))
print('IX_compact_0.001_to_tminus0.001',ix_compact)
print('Var_q_lower_from_2000_bins',var_lower)
print('required_var_from_compact_IX_minus_Gamma',ix_compact-float(Gamma))
print('variance_margin_before_optical_tail',var_lower-(ix_compact-float(Gamma)))
print('IX_endpoint_strip_0.0005_to0.001',ix_left,ix_right,'sum',ix_left+ix_right)
print('optical_tail_envelope_below_0.0005',left_tail_envelope,right_tail_envelope,'sum',left_tail_envelope+right_tail_envelope)
print('IX_total_diagnostic_upper',ix_compact+ix_left+ix_right+left_tail_envelope+right_tail_envelope)
print('variance_margin_after_endpoint_envelopes',var_lower-(ix_compact+ix_left+ix_right+left_tail_envelope+right_tail_envelope-float(Gamma)))
print('compact_probability_mass',float(np.sum(pbin)))
print('bin_count',nbins,'Gauss_Legendre_order',len(nodes),'u_range',ulo,uhi)
print('runtime_seconds',time.time()-start,'platform',platform.platform(),'python',sys.version.split()[0],'mpmath',mp.__version__,'numpy',np.__version__)
