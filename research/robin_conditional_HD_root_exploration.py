import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad

def mat(k,h,D):
    z=k*h/np.sqrt(D); c=np.cos(z); s=np.sin(z)
    return np.array([[c,s/(np.sqrt(D)*k)],[-np.sqrt(D)*k*s,c]])
def full(k):
    M=mat(k,.5,1.0)@mat(k,4/33,.25)@mat(k,25/66,25.0)
    return M[1,0]+4*M[1,1]+4*(M[0,0]+4*M[0,1])
def right(k): return np.cos(k/2)+4*np.sin(k/2)/k
def roots(fun,count,kmax=700,step=.05):
    grid=np.arange(1e-5,kmax+step,step); vals=np.array([fun(float(x)) for x in grid]); out=[]
    for x1,x2,f1,f2 in zip(grid[:-1],grid[1:],vals[:-1],vals[1:]):
        if f1*f2<0:
            r=brentq(fun,x1,x2,xtol=1e-13,rtol=1e-14)
            if not out or r-out[-1]>1e-7: out.append(r)
            if len(out)==count: break
    if len(out)!=count: raise RuntimeError((len(out),count))
    return np.array(out)
N=101
kg=roots(full,N+1); kr=roots(right,N)
lam=kg**2; RR=kr**2; c=lam[1]; lam1=lam[0]; R1=RR[0]
L1=3.772676401098408742004705588694220751**2

def dfull(k):
    eps=1e-20
    return np.imag(full(k+1j*eps))/eps
def PGp(k): return -dfull(k)/(2*k*24.0)
def PR(k): return right(k)/3.0
C=((1-c/R1)/PR(np.sqrt(c))*(c*PGp(kg[1]))/(1-c/lam1))
eta=lam[2:]-c
BX=[]
for i in range(2,N+1):
    ln=lam[i]
    BX.append(C*PR(kg[i])/(1-ln/R1)*(1-ln/lam1)*(1-ln/c)/PGp(kg[i]))
BX=np.array(BX)

def left_y(k):
    M=mat(k,4/33,.25)@mat(k,25/66,25.0)
    return M[0,0]+4*M[0,1]
def right_yprime(k):
    return -.5*np.sin(k/2)+4*(.5*np.cos(k/2)/k-np.sin(k/2)/k**2)
YLc=left_y(np.sqrt(c)); YRc=right(np.sqrt(c))
C0=(YRc/(1-c/R1))/(YLc/(1-c/L1))
rho=RR[1:]-c
AZ=[]
for j in range(1,N):
    k=kr[j]; Rj=RR[j]
    AZ.append(-2*C0*k*left_y(k)/right_yprime(k)*(1-Rj/R1)/(1-Rj/L1))
AZ=np.array(AZ)

def sums_x(u):
    e=np.exp(-eta*u)
    S=[np.sum(BX*eta**m*e) for m in range(5)]
    s0,s1,s2,s3,s4=S
    q=-s1/s0; qp=s2/s0-(s1/s0)**2
    qpp=-s3/s0+3*s1*s2/s0**2-2*(s1/s0)**3
    qppp=s4/s0-4*s1*s3/s0**2-3*(s2/s0)**2+12*s1*s1*s2/s0**3-6*(s1/s0)**4
    return q,qp,qpp,qppp
def fx(u): return np.sum(BX*np.exp(-eta*u))
def fz(v): return np.sum(AZ*np.exp(-rho*v))
def fzp(v): return -np.sum(AZ*rho*np.exp(-rho*v))
def qz(v): return fzp(v)/fz(v)
def mu_and_den(t):
    lo=.0015; hi=t-lo
    den=quad(lambda u:fx(u)*fz(t-u),lo,hi,epsabs=1e-12,epsrel=2e-10,limit=300)[0]
    num=quad(lambda u:fx(u)*fzp(t-u),lo,hi,epsabs=1e-12,epsrel=2e-10,limit=300)[0]
    return num/den,den
def D(u,mu):
    q,qp,qpp,qppp=sums_x(u)
    return qpp+2*(q-mu)*qp
def H(u,t,mu,den):
    lo=.0015
    i0=quad(lambda x:fx(x)*fz(t-x),lo,u,epsabs=1e-12,epsrel=2e-10,limit=300)[0]
    i1=quad(lambda x:fx(x)*fzp(t-x),lo,u,epsabs=1e-12,epsrel=2e-10,limit=300)[0]
    return (mu*i0-i1)/den
zstar=.0110231554306793
print('X eta2,B2; Z rho2,A2',eta[0],BX[0],rho[0],AZ[0])
for ts in [.0115,.012,.014,.016,.018,.020,.022,.023]:
    t=ts; mu,den=mu_and_den(t)
    u_mu=brentq(lambda u:sums_x(u)[0]-mu,.0015,min(t-.0015,.02309))
    d=brentq(lambda u:D(u,mu),.0015,u_mu)
    ccut=t-zstar
    Hd=H(d,t,mu,den)
    Hleft=H(.0015+1e-6,t,mu,den)
    Ha=H(ccut,t,mu,den) if ccut>.0015 and ccut<t-.0015 else np.nan
    print(f't={t:.5f} mu={mu:.8g} u_mu={u_mu:.7g} c={ccut:.7g} d={d:.7g} H(left)={Hleft:.5g} H(d)={Hd:.5g} H(c)={Ha:.5g}')
    print(' qZ(t)',qz(t),'mu-qZ',mu-qz(t))
    print(' R(u_mu)',qz(t-u_mu),'Rminusmu',qz(t-u_mu)-mu)
    q2=quad(lambda u: fx(u)*fz(t-u)*(qz(t-u)-mu)*(sums_x(u)[1]+(sums_x(u)[0]-mu)**2),.0015,t-.0015,epsabs=1e-9,epsrel=2e-8,limit=300)[0]/den
    print('  qTpp via covariance',q2)
    ED=quad(lambda u: fx(u)*fz(t-u)*(sums_x(u)[3]+2*(sums_x(u)[0]-mu)*sums_x(u)[1]),.0015,t-.0015,epsabs=1e-8,epsrel=2e-8,limit=300)[0]/den
    print('  E[D]',ED)
    ug=np.linspace(.0016,t-.0016,60)
    tau=np.array([H(u,t,mu,den)/(fx(u)*fz(t-u)/den) for u in ug])
    print('  tau range/min diff',tau.min(),tau.max(),np.min(np.diff(tau)))
    ub=brentq(lambda u:qz(t-u)-mu,max(ccut,.0015+1e-8),t-.0015-1e-8)
    def W(u):
        qq,qp,_,_=sums_x(u); return qp+(qq-mu)**2
    wg=np.linspace(.0015+1e-6,t-.0015-1e-6,100)
    wv=np.array([W(u) for u in wg]); wr=[]
    for aa,bb,fa,fb in zip(wg[:-1],wg[1:],wv[:-1],wv[1:]):
        if fa*fb<0: wr.append(brentq(W,aa,bb))
    print('  u_b',ub,'Wroots',wr,'W(u_b)',W(ub),'Droot',d)
    grid=np.linspace(.0015+1e-6,t-.0015-1e-6,80)
    hv=np.array([H(x,t,mu,den) for x in grid])
    hr=[]
    for a,b,fa,fb in zip(grid[:-1],grid[1:],hv[:-1],hv[1:]):
        if fa*fb<0: hr.append(brentq(lambda u:H(u,t,mu,den),a,b))
    print('  H roots',hr)

