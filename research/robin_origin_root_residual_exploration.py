import math
import mpmath as mp
import numpy as np
from scipy.optimize import brentq

mp.mp.dps = 80

def mat(k,h,D):
    z=k*h/mp.sqrt(D); c=mp.cos(z); s=mp.sin(z)
    return ((c,s/(mp.sqrt(D)*k)),(-mp.sqrt(D)*k*s,c))

def mm(A,B):
    return tuple(tuple(sum(A[i][q]*B[q][j] for q in range(2))
                       for j in range(2)) for i in range(2))

def full(k):
    M=mm(mat(k,mp.mpf(1)/2,1),
         mm(mat(k,mp.mpf(4)/33,mp.mpf(1)/4),
            mat(k,mp.mpf(25)/66,25)))
    return M[1][0]+4*M[1][1]+4*(M[0][0]+4*M[0][1])

def right(k):
    return mp.cos(k/2)+4*mp.sin(k/2)/k

def matf(k,h,D):
    z=k*h/math.sqrt(D); c=math.cos(z); s=math.sin(z)
    return np.array([[c,s/(math.sqrt(D)*k)],[-math.sqrt(D)*k*s,c]])

def fullf(k):
    M=matf(k,.5,1)@matf(k,4/33,.25)@matf(k,25/66,25)
    return M[1,0]+4*M[1,1]+4*(M[0,0]+4*M[0,1])

def roots(ff,fm,count,kmax=700,step=.05):
    grid=np.arange(1e-5,kmax+step,step)
    vals=np.array([ff(float(x)) for x in grid]); out=[]
    for x1,x2,y1,y2 in zip(grid[:-1],grid[1:],vals[:-1],vals[1:]):
        if y1*y2<0:
            x=brentq(ff,x1,x2,xtol=1e-13,rtol=1e-14)
            if not out or x-out[-1]>1e-7:
                out.append(mp.findroot(fm,(mp.mpf(x)-mp.mpf('1e-5'),
                                           mp.mpf(x)+mp.mpf('1e-5'))))
            if len(out)==count: break
    if len(out)!=count: raise RuntimeError(len(out))
    return out

kg=roots(fullf,full,102)
kr=roots(lambda x: math.cos(x/2)+4*math.sin(x/2)/x,right,101)
lam=[x*x for x in kg]; RR=[x*x for x in kr]
c=lam[1]; R1=RR[0]
def PGp(k): return -mp.diff(full,k)/(2*k*24)
def PR(k): return right(k)/3
C=((1-c/R1)/PR(mp.sqrt(c))*(c*PGp(kg[1]))/
   (1-c/(mp.mpf("3.772676401098408742004705588694220751")**2)))
eta=[]; BX=[]
for i in range(2,102):
    ln=lam[i]; e=ln-c
    b=C*PR(kg[i])/(1-ln/R1)*(1-ln/(mp.mpf("3.772676401098408742004705588694220751")**2))*(1-ln/c)/PGp(kg[i])
    eta.append(e); BX.append(b)

def xvals(t):
    ex=[mp.exp(-eta[i]*t) for i in range(100)]
    f=mp.fsum(BX[i]*ex[i] for i in range(100))
    fp=mp.fsum(-eta[i]*BX[i]*ex[i] for i in range(100))
    fpp=mp.fsum(eta[i]**2*BX[i]*ex[i] for i in range(100))
    fppp=mp.fsum(-eta[i]**3*BX[i]*ex[i] for i in range(100))
    F=1-mp.fsum(BX[i]/eta[i]*ex[i] for i in range(100))
    return f,F,fp,fpp,fppp

def NX(t):
    f,F,fp,fpp,fppp=xvals(t)
    return fpp*F-fp*f, fppp*F-fp**2

def mat_pair(k,h,D):
    sd=mp.sqrt(D); z=k*h/sd
    c0,s0=mp.cos(z),mp.sin(z)
    cp,sp=-h/sd*s0,h/sd*c0
    return ((c0,s0/(sd*k)),(-sd*k*s0,c0)),((cp,(sp*k-s0)/(sd*k*k)),(-sd*(s0+k*sp),cp))

def pairmul(P,Q):
    A,Ap=P; B,Bp=Q
    return mm(A,B),tuple(tuple(sum(Ap[i][q]*B[q][j]+A[i][q]*Bp[q][j]
                                  for q in range(2)) for j in range(2))
                         for i in range(2))

def leftpair(k):
    M,_=pairmul(mat_pair(k,mp.mpf(4)/33,mp.mpf(1)/4),
                mat_pair(k,mp.mpf(25)/66,25))
    return M[0][0]+4*M[0][1]

def rightpair(k):
    y=right(k)
    yp=-mp.sin(k/2)/2+4*(mp.cos(k/2)/(2*k)-mp.sin(k/2)/k**2)
    return y,yp

L1=mp.mpf("3.772676401098408742004705588694220751")**2
C0=(rightpair(mp.sqrt(c))[0]/(1-c/R1))/(leftpair(mp.sqrt(c))/(1-c/L1))
AZ=[]; rho=[]
for j in range(2,102):
    k=kr[j-1]; Rj=RR[j-1]
    Aj=-2*C0*k*leftpair(k)/rightpair(k)[1]*(1-Rj/R1)/(1-Rj/L1)
    AZ.append(Aj); rho.append(Rj-c)

def zvals(t):
    S=[mp.fsum(AZ[i]*rho[i]**m*mp.exp(-rho[i]*t)
               for i in range(100)) for m in range(4)]
    Q=S[0]*S[2]-S[1]**2
    Qp=S[1]*S[2]-S[0]*S[3]
    return Q,Qp

a=mp.findroot(lambda t:NX(t)[0],(mp.mpf('.0144'),mp.mpf('.0145')))
z=mp.findroot(lambda t:zvals(t)[0],(mp.mpf('.01102'),mp.mpf('.01103')))
for name,x,fun,lower in [
    ("X",mp.mpf(".01445"),NX,mp.mpf("15569900")),
    ("Z",mp.mpf(".011025"),zvals,mp.mpf("1056813181"))]:
    v,d=fun(x)
    print(name,"midpoint",mp.nstr(x,30))
    print(name,"residual",mp.nstr(v,50))
    print(name,"derivative",mp.nstr(d,50))
    print(name,"old_certified_derivative_lower",mp.nstr(lower,20))
    print(name,"MVT_radius_diagnostic",mp.nstr(abs(v)/lower,40))
print("X_100_mode_root",mp.nstr(a,60))
print("Z_100_mode_root",mp.nstr(z,60))
print("aligned_time_100_mode",mp.nstr(a+z,60))
print("STATUS exploratory finite-mode point evaluation; not interval Newton")
