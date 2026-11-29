import math, platform
import mpmath as mp
import numpy as np
from scipy.optimize import brentq
mp.mp.dps=60
K=mp.mpf(4)
W1,W2,WR=mp.mpf(25)/66,mp.mpf(4)/33,mp.mpf(1)/2
D1,D2,DR=mp.mpf(25),mp.mpf(1)/4,mp.mpf(1)
N=100

def mat(k,h,D):
    z=k*h/mp.sqrt(D); c,s=mp.cos(z),mp.sin(z)
    return ((c,s/(mp.sqrt(D)*k)),(-mp.sqrt(D)*k*s,c))
def mm(A,B):
    return tuple(tuple(sum(A[i][q]*B[q][j] for q in range(2)) for j in range(2)) for i in range(2))
def full(k):
    M=mm(mat(k,WR,DR),mm(mat(k,W2,D2),mat(k,W1,D1)))
    y=M[0][0]+4*M[0][1]; p=M[1][0]+4*M[1][1]
    return p+4*y
def right(k):
    return mp.cos(k/2)+4*mp.sin(k/2)/k
def matf(k,h,D):
    z=k*h/math.sqrt(D); c,s=math.cos(z),math.sin(z)
    return np.array([[c,s/(math.sqrt(D)*k)],[-math.sqrt(D)*k*s,c]])
def fullf(k):
    M=matf(k,.5,1)@matf(k,4/33,.25)@matf(k,25/66,25)
    y=M[0,0]+4*M[0,1]; p=M[1,0]+4*M[1,1]
    return p+4*y
def rightf(k):
    return math.cos(k/2)+4*math.sin(k/2)/k
def roots(fun,kmax,step,count):
    grid=np.arange(1e-5,kmax+step,step)
    vals=np.array([fun(float(x)) for x in grid])
    out=[]
    for a,b,fa,fb in zip(grid[:-1],grid[1:],vals[:-1],vals[1:]):
        if fa*fb<0:
            x=brentq(fun,a,b,xtol=1e-13,rtol=1e-14)
            if not out or x-out[-1]>1e-7: out.append(x)
            if len(out)==count: break
    if len(out)!=count: raise RuntimeError((len(out),count))
    return out
kg0=roots(fullf,700,.05,N+2)
kr0=[brentq(rightf,(2*j-1)*math.pi+1e-9,2*j*math.pi-1e-9,xtol=1e-13,rtol=1e-14) for j in range(1,N+2)]
kg=[mp.findroot(full,(mp.mpf(x)-mp.mpf('1e-5'),mp.mpf(x)+mp.mpf('1e-5'))) for x in kg0]
kr=[mp.findroot(right,(mp.mpf(x)-mp.mpf('1e-5'),mp.mpf(x)+mp.mpf('1e-5'))) for x in kr0]
lam=[x*x for x in kg]; RR=[x*x for x in kr]
c=lam[1]; lam1=lam[0]; R1=RR[0]
def PGp(k): return -mp.diff(full,k)/(2*k*24)
def PR(k): return right(k)/3
C=(1-c/R1)/PR(mp.sqrt(c))*(c*PGp(kg[1]))/(1-c/lam1)
eta=[]; B=[]
for i in range(2,N+2):
    ln=lam[i]; e=ln-c
    b=C*PR(kg[i])/(1-ln/R1)*(1-ln/lam1)*(1-ln/c)/PGp(kg[i])
    eta.append(e); B.append(b)
def vals(t,n=N):
    t=mp.mpf(str(t)); ex=[mp.exp(-eta[i]*t) for i in range(n)]
    f=mp.fsum(B[i]*ex[i] for i in range(n))
    f1=mp.fsum(-eta[i]*B[i]*ex[i] for i in range(n))
    f2=mp.fsum(eta[i]**2*B[i]*ex[i] for i in range(n))
    f3=mp.fsum(-eta[i]**3*B[i]*ex[i] for i in range(n))
    F=1-mp.fsum(B[i]/eta[i]*ex[i] for i in range(n))
    q=f1/f; qp=f2/f-q*q; qpp=f3/f-3*f1*f2/f**2+2*q**3
    h=f/F; r=h-q
    hp=-h*r
    Bq=qp+r*(h+r)
    hpp=h*Bq
    rp=hp-qp
    Bqp=qpp+(h+2*r)*rp+r*hp
    hppp=h*(Bqp-r*Bq)
    A=-hp; Ap=-hpp; App=-hppp
    P=4*Ap**2-3*A*App
    S=3*Ap**2-2*A*App
    alpha=t**3*A/(mp.mpf(49)/968)
    return [h,A,Ap,App,P,S,alpha,q,qp,qpp]
print('N',N,'c',mp.nstr(c,16),'eta2',mp.nstr(eta[0],16),'rho2',mp.nstr(RR[1]-c,16),'eta3',mp.nstr(eta[1],16))
for ts in ['0.0015','0.002','0.003','0.005','0.0075','0.01','0.012','0.014','0.016','0.02','0.0231','0.025','0.03','0.035','0.05','0.07','0.1','0.15','0.2','0.3','0.5','1.0']:
    z=vals(ts)
    print(ts, 'P/A2=',mp.nstr(z[4]/z[1]**2,12), 'S/A2=',mp.nstr(z[5]/z[1]**2,12), 'alpha=',mp.nstr(z[6],12), 'A=',mp.nstr(z[1],10))
tgrid=np.geomspace(.0015,1,800)
pv=[]; sv=[]; av=[]
for t in tgrid:
    z=vals(t); pv.append(float(z[4]/z[1]**2)); sv.append(float(z[5]/z[1]**2)); av.append(float((3*z[1]+mp.mpf(str(t))*z[2])/z[1]))
for name,arr in [('P/A2',pv),('S/A2',sv),('3A+tAp over A',av)]:
    changes=[]
    for i in range(len(arr)-1):
        if arr[i]*arr[i+1]<0: changes.append((float(tgrid[i]),float(tgrid[i+1]),arr[i],arr[i+1]))
    print(name,'min',min(arr),'max',max(arr),'signchanges',changes)

def hfun(t):
    t=mp.mpf(t)
    ex=[mp.exp(-eta[i]*t) for i in range(N)]
    f=mp.fsum(B[i]*ex[i] for i in range(N))
    F=1-mp.fsum(B[i]/eta[i]*ex[i] for i in range(N))
    return f/F

print("DIRECT_MPMATH_DERIVATIVE_CHECK")
for ts in ["0.005","0.01","0.02","0.05"]:
    t=mp.mpf(ts)
    h1=mp.diff(hfun,t,1); h2=mp.diff(hfun,t,2); h3=mp.diff(hfun,t,3)
    A=-h1; Ap=-h2; App=-h3
    P=4*Ap**2-3*A*App; S=3*Ap**2-2*A*App
    z=vals(ts)
    print(ts,"relerr_A",mp.nstr((A-z[1])/A,8),
          "relerr_Ap",mp.nstr((Ap-z[2])/Ap,8),
          "relerr_App",mp.nstr((App-z[3])/App,8),
          "P/A2",mp.nstr(P/A**2,12),
          "S/A2",mp.nstr(S/A**2,12))
