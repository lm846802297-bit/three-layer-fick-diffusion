import math, time, platform, sys, csv, json
import mpmath as mp
import numpy as np
from scipy.optimize import brentq

mp.mp.dps = 60
N = int(sys.argv[1]) if len(sys.argv)>1 else 400

def mat(k,h,D):
    z=k*h/mp.sqrt(D); c,s=mp.cos(z),mp.sin(z)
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
            z=brentq(funf,x1,x2,xtol=1e-13,rtol=1e-14)
            if not out or z-out[-1]>1e-7: out.append(z)
            if len(out)==count: break
    if len(out)!=count: raise RuntimeError((len(out),count))
    return [mp.mpf(str(x)) for x in out]
def mat_pair(k,h,D):
    sd=mp.sqrt(D); z=k*h/sd; c,s=mp.cos(z),mp.sin(z)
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
rho=[RR[i]-c for i in range(1,N+1)]
sigma=[LL[i]-c for i in range(1,N+1)]
rho2=rho[0]
L1=mp.mpf("3.772676401098408742004705588694220751")**2
R1=RR[0]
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
    for rj,sj in zip(rho,sigma):
        fac *= (1-e/sj)/(1-e/rj)
    BT.append(bx*fac)

def q_edge(t):
    ex=[mp.exp(-e*t) for e in eta]
    f=mp.fsum(b*x for b,x in zip(BT,ex))
    fp=mp.fsum(-e*b*x for e,b,x in zip(eta,BT,ex))
    F=1-mp.fsum(b/e*x for b,e,x in zip(BT,eta,ex))
    I=mp.fsum(b*(mp.exp(-e*t)-mp.exp(-rho2*t))/(rho2-e) for b,e in zip(BT,eta))
    Ip=f-rho2*I
    Ipp=fp-rho2*Ip
    h=f/F
    A=-(fp/F-h*h)
    Q=Ipp/F-2*h*Ip/F+(h*h+A)*(I/F)
    return Q,f,F,h,A

times=["0.01103","0.014","0.016","0.017","0.0176533967815958445","0.018","0.020","0.0231","0.025","0.030"]
print("FIRST_EDGE_Q_RHO2_THETA1_DIAGNOSTIC")
print("modes",N,"rho2",mp.nstr(rho2,30),"eta2",mp.nstr(eta[0],30),"sigma2",mp.nstr(sigma[0],30))
for ts in times:
    t=mp.mpf(ts); Q,f,F,h,A=q_edge(t)
    M=-mp.exp(rho2*t)*Q/rho2
    lhs=mp.fsum(BT[i]*(mp.exp(-eta[i]*t)-mp.exp(-rho2*t))/(rho2-eta[i]) for i in range(N))/f
    rhs=(rho2+h+A/h)/((rho2+h)**2+A)
    print(ts,"Q",mp.nstr(Q,30),"M",mp.nstr(M,22),"Qratio",mp.nstr(lhs/rhs,22),"h",mp.nstr(h,22),"A",mp.nstr(A,22))
with open(f"robin_first_edge_q_spectral_N{N}.csv","w",newline="") as fcsv:
    w=csv.writer(fcsv); w.writerow(["index","k_global","lambda_global","eta","BX","k_right","R","rho","k_left","L","sigma","AZ","BT"])
    for i in range(N):
        w.writerow([i,mp.nstr(kg[i+2],30),mp.nstr(lam[i+2],30),mp.nstr(eta[i],30),mp.nstr(BX[i],30),mp.nstr(kr[i+1],30),mp.nstr(RR[i+1],30),mp.nstr(rho[i],30),mp.nstr(kl[i+1],30),mp.nstr(LL[i+1],30),mp.nstr(sigma[i],30),mp.nstr(AZ[i],30),mp.nstr(BT[i],30)])
constants={"N":N,"c":mp.nstr(c,40),"lambda1":mp.nstr(lam[0],40),"R1":mp.nstr(R1,40),"L1":mp.nstr(L1,40),"C_X_residue_prefactor":mp.nstr(C,40),"C_Z_residue_prefactor":mp.nstr(C0,40),"rho2":mp.nstr(rho2,40),"root_method":"double-precision sign scan + scipy brentq; residues evaluated at 60-digit mpmath precision"}
with open(f"robin_first_edge_q_constants_N{N}.json","w") as fj: json.dump(constants,fj,indent=2)
print("runtime_seconds",round(time.time()-start,3),"platform",platform.platform(),"python",sys.version.split()[0],"mpmath",mp.__version__,"numpy",np.__version__)
print("STATUS FINITE_MODE_DIAGNOSTIC_ONLY; roots are not interval certified")
