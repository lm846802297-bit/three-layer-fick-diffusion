import numpy as np
from scipy.optimize import brentq

K=4.0

def mat(k,h,D):
    z=k*h/np.sqrt(D)
    c=np.cos(z); s=np.sin(z)
    return np.array([[c,s/(np.sqrt(D)*k)],[-np.sqrt(D)*k*s,c]])

def full(k):
    M=mat(k,.5,1.0)@mat(k,4/33,.25)@mat(k,25/66,25.0)
    return (M[1,0]+4*M[1,1])+4*(M[0,0]+4*M[0,1])

def right(k): return np.cos(k/2)+4*np.sin(k/2)/k

def roots(fun,count,kmax=700,step=.05):
    grid=np.arange(1e-5,kmax+step,step)
    vals=np.array([fun(float(x)) for x in grid])
    out=[]
    for i in range(len(grid)-1):
        if vals[i]*vals[i+1]<0:
            r=brentq(lambda x: float(fun(x)),grid[i],grid[i+1],xtol=1e-13,rtol=1e-14)
            if not out or r-out[-1]>1e-7: out.append(r)
            if len(out)==count: break
    if len(out)!=count: raise RuntimeError((len(out),count))
    return np.array(out)

N=101
kg=roots(full,N+1); kr=roots(right,N)
lam=kg**2; RR=kr**2
c=lam[1]; lam1=lam[0]; R1=RR[0]
L1=3.772676401098408742004705588694220751**2

def dfull(k):
    eps=1e-20
    return np.imag(full(k+1j*eps))/eps

def PR(k): return right(k)/3.0
def PGp(k): return -dfull(k)/(2*k*24.0)
C=((1-c/R1)/PR(np.sqrt(c))*(c*PGp(kg[1]))/(1-c/lam1))
eta=lam[2:]-c
B=[]
for i in range(2,N+1):
    ln=lam[i]
    b=C*PR(kg[i])/(1-ln/R1)*(1-ln/lam1)*(1-ln/c)/PGp(kg[i])
    B.append(b)
B=np.array(B)

def qvals(u):
    E=np.exp(-eta*u)
    S=[np.sum(B*eta**k*E) for k in range(5)]
    s0,s1,s2,s3,s4=S
    q=-s1/s0
    qp=s2/s0-(s1/s0)**2
    qpp=-s3/s0+3*s1*s2/s0**2-2*(s1/s0)**3
    qppp=s4/s0-4*s1*s3/s0**2-3*(s2/s0)**2+12*s1*s1*s2/s0**3-6*(s1/s0)**4
    return q,qp,qpp,qppp

grid=np.linspace(.0015,.0230992,5000)
vals=np.array([qvals(x) for x in grid])
q,qp,qpp,qppp=vals.T
logB2=qppp/qp-(qpp/qp)**2
MDp=qp+.5*logB2
MD=q+qpp/(2*qp)
mask=qp<0
print('roots qprime approx',grid[np.where(np.diff(np.sign(qp))!=0)[0]])
print('MDprime min,max on qprime<0',MDp[mask].min(),MDp[mask].max())
ix=np.argmin(MDp[mask]); gm=grid[mask][ix]
print('MDprime max point',grid[mask][np.argmax(MDp[mask])],MDp[mask].max())
print('MDprime min point',gm,MDp[mask].min())
for u in [.0015,.003,.005,.0075,.01,.012,.014,.016,.018,.020,.022,.0230]:
    qv,qpv,qppv,qpppv=qvals(u)
    lB2=qpppv/qpv-(qppv/qpv)**2
    print(u,'q',qv,'qp',qpv,'qpp',qppv,'qppp',qpppv,'logB2',lB2,'MDp',qpv+.5*lB2,'MD',qv+qppv/(2*qpv))
P=(qpp*qpp - qp*qppp - 2*qp**3)
print('P min,max',P[mask].min(),P[mask].max())
ip=np.argmin(P[mask]); print('P min point',grid[mask][ip],P[mask][ip])
ip2=np.argmax(MDp[mask]); print('P at MDp max',P[mask][ip2], 'qprime',qp[mask][ip2], 'qpp',qpp[mask][ip2], 'qppp',qppp[mask][ip2])

