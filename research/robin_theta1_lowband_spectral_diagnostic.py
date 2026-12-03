"""Finite-mode diagnostic for the theta=1 Robin spectral low-band reduction."""
import math, time, platform, sys
import mpmath as mp
import numpy as np
from scipy.optimize import brentq
mp.mp.dps = 60

def mat(k,h,D):
    z=k*h/mp.sqrt(D); c,s=mp.cos(z),mp.sin(z)
    return ((c,s/(mp.sqrt(D)*k)),(-mp.sqrt(D)*k*s,c))
def mm(A,B):
    return tuple(tuple(sum(A[i][q]*B[q][j] for q in range(2)) for j in range(2)) for i in range(2))
def full(k):
    M=mm(mat(k,mp.mpf(1)/2,1),mm(mat(k,mp.mpf(4)/33,mp.mpf(1)/4),mat(k,mp.mpf(25)/66,25)))
    return M[1][0]+4*M[1][1]+4*(M[0][0]+4*M[0][1])
def left(k):
    M=mm(mat(k,mp.mpf(4)/33,mp.mpf(1)/4),mat(k,mp.mpf(25)/66,25))
    return M[0][0]+4*M[0][1]
def right(k): return mp.cos(k/2)+4*mp.sin(k/2)/k
def matf(k,h,D):
    z=k*h/math.sqrt(D); c,s=math.cos(z),math.sin(z)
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
            x=brentq(funf,x1,x2,xtol=1e-13,rtol=1e-14)
            if not out or x-out[-1]>1e-7:
                out.append(mp.findroot(funmp,(mp.mpf(str(x))-mp.mpf('1e-5'),mp.mpf(str(x))+mp.mpf('1e-5'))))
            if len(out)==count: break
    if len(out)!=count: raise RuntimeError((len(out),count))
    return out
def mat_pair(k,h,D):
    sd=mp.sqrt(D); z=k*h/sd; c,s=mp.cos(z),mp.sin(z); cp,sp=-h/sd*s,h/sd*c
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

def build(N):
    kg=roots(full,fullf,7*N,N+2); kr=roots(right,rightf,7*N,N+1); kl=roots(left,leftf,18*N,N+1)
    lam=[x*x for x in kg]; RR=[x*x for x in kr]; LL=[x*x for x in kl]
    c=lam[1]; eta=[lam[i]-c for i in range(2,N+2)]
    rho=[RR[i]-c for i in range(1,N+1)]; sigma=[LL[i]-c for i in range(1,N+1)]
    L1=mp.mpf('3.772676401098408742004705588694220751')**2; R1=RR[0]
    PGp=lambda k:-mp.diff(full,k)/(2*k*24); PR=lambda k:right(k)/3
    C=((1-c/R1)/PR(mp.sqrt(c))*(c*PGp(kg[1]))/(1-c/lam[0]))
    BX=[]
    for i in range(2,N+2):
        ln=lam[i]
        BX.append(C*PR(kg[i])/(1-ln/R1)*(1-ln/lam[0])*(1-ln/c)/PGp(kg[i]))
    YLc=left_pair(mp.sqrt(c))[0]; YRc=right_pair(mp.sqrt(c))[0]
    C0=(YRc/(1-c/R1))/(YLc/(1-c/L1)); AZ=[]
    for j in range(1,N+1):
        k=kr[j]; Rj=RR[j]
        AZ.append(-2*C0*k*left_pair(k)[0]/right_pair(k)[1]*(1-Rj/R1)/(1-Rj/L1))
    BT=[]
    for e,bx in zip(eta,BX):
        fac=mp.mpf(1)
        for rj,sj in zip(rho,sigma): fac *= (1-e/sj)/(1-e/rj)
        BT.append(bx*fac)
    return tuple(np.array([float(x) for x in v]) for v in (eta,rho,sigma,BT))

def q_at_u(data,t,u=5000.):
    eta,rho,sigma,BT=data; e=BT*np.exp(-eta*t)
    f=e.sum(); fp=(-eta*e).sum(); F=1-(e/eta).sum(); h=f/F; A=h*h-fp/F
    x=(u-eta)*t; pp=np.ones_like(x); pn=np.ones_like(x)
    mpk=x>1e-7; mnk=x < -1e-7
    pp[mpk]=-np.expm1(-x[mpk])/x[mpk]; pn[mnk]=-np.expm1(x[mnk])/(-x[mnk])
    xp=x[~mpk]; pp[~mpk]=1-xp/2+xp**2/6-xp**3/24+xp**4/120
    xn=x[~mnk]; pn[~mnk]=1+xn/2+xn**2/6+xn**3/24+xn**4/120
    I=np.sum(np.where(x>=0,e*t*pp,BT*np.exp(-u*t)*t*pn))
    Ip=f-u*I; Ipp=fp-u*Ip
    return float((Ipp-2*h*Ip+(h*h+A)*I)/F)

def first_ten_bands(data,t,order=16):
    eta,rho,sigma,BT=data; e=BT*np.exp(-eta*t)
    f=e.sum(); fp=(-eta*e).sum(); F=1-(e/eta).sum(); h=f/F; A=h*h-fp/F
    nodes,weights=np.polynomial.legendre.leggauss(order)
    mid=(rho[:10]+sigma[:10])/2; half=(sigma[:10]-rho[:10])/2
    U=mid[:,None]+half[:,None]*nodes[None,:]; Uf=U.ravel()
    x=(Uf[None,:]-eta[:,None])*t
    pp=np.ones_like(x); pn=np.ones_like(x); mpk=x>1e-7; mnk=x < -1e-7
    pp[mpk]=-np.expm1(-x[mpk])/x[mpk]; pn[mnk]=-np.expm1(x[mnk])/(-x[mnk])
    xp=x[~mpk]; pp[~mpk]=1-xp/2+xp**2/6-xp**3/24+xp**4/120
    xn=x[~mnk]; pn[~mnk]=1+xn/2+xn**2/6+xn**3/24+xn**4/120
    terms=np.where(x>=0,e[:,None]*t*pp,BT[:,None]*np.exp(-Uf[None,:]*t)*t*pn)
    I=terms.sum(axis=0).reshape(U.shape); Ip=f-U*I; Ipp=fp-U*Ip
    Q=(Ipp-2*h*Ip+(h*h+A)*I)/F
    return half*np.sum((Q/U)*weights[None,:],axis=1)

def main():
    ts=np.linspace(.01103,.025,41)
    for N in (400,800):
        start=time.time(); data=build(N); rho=data[1]; sigma=data[2]
        rows=[]
        for t in ts:
            band=first_ten_bands(data,float(t),16)
            rows.append((t,float(band.sum()),float(band[0]),float(band[:2].sum()),q_at_u(data,float(t))))
        a=np.array(rows)
        print('N',N,'rho10',rho[9],'rho11',rho[10],'sigma10',sigma[9])
        for col,label in ((1,'first10_band_sum'),(4,'Q5000')):
            ix=int(np.argmin(a[:,col])); print('MIN',label,a[ix,col],'AT_T',a[ix,0])
        print('FIRST_GRID_POINT',*a[0]); print('LAST_GRID_POINT',*a[-1])
        print('BUILD_AND_GRID_SECONDS',time.time()-start)
    print('RUNTIME',platform.platform(),'Python',sys.version.split()[0],'mpmath',mp.__version__,'NumPy',np.__version__,'SciPy',__import__('scipy').__version__)
    print('STATUS FINITE_MODE_POINT_DIAGNOSTIC_ONLY')
if __name__=='__main__': main()
