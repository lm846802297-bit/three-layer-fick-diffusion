import json, math, platform, os
import mpmath as mp
import numpy as np
import scipy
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
    return tuple(tuple(sum(A[i][q]*B[q][j] for q in range(2))
                       for j in range(2)) for i in range(2))

def full(k):
    M=mm(mat(k,WR,DR),mm(mat(k,W2,D2),mat(k,W1,D1)))
    y=M[0][0]+4*M[0][1]; p=M[1][0]+4*M[1][1]
    return p+4*y

def right(k):
    return mp.cos(k/2)+4*mp.sin(k/2)/k

def matf(k,h,D):
    z=k*h/math.sqrt(D); c,s=math.cos(z),math.sin(z)
    return np.array([[c,s/(math.sqrt(D)*k)],
                     [-math.sqrt(D)*k*s,c]])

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
            if not out or x-out[-1]>1e-7:
                out.append(x)
            if len(out)==count:
                break
    if len(out)!=count:
        raise RuntimeError((len(out),count))
    return out

kg0=roots(fullf,700,.05,N+2)
kr0=[brentq(rightf,(2*j-1)*math.pi+1e-9,
            2*j*math.pi-1e-9,xtol=1e-13,rtol=1e-14)
     for j in range(1,N+2)]
kg=[mp.findroot(full,(mp.mpf(x)-mp.mpf('1e-5'),
                      mp.mpf(x)+mp.mpf('1e-5'))) for x in kg0]
kr=[mp.findroot(right,(mp.mpf(x)-mp.mpf('1e-5'),
                       mp.mpf(x)+mp.mpf('1e-5'))) for x in kr0]
lam=[x*x for x in kg]; RR=[x*x for x in kr]
c=lam[1]; lam1=lam[0]; R1=RR[0]

def PGp(k):
    return -mp.diff(full,k)/(2*k*24)

def PR(k):
    return right(k)/3

C=(1-c/R1)/PR(mp.sqrt(c))*(c*PGp(kg[1]))/(1-c/lam1)
eta=[]; B=[]
for i in range(2,N+2):
    ln=lam[i]; e=ln-c
    b=C*PR(kg[i])/(1-ln/R1)*(1-ln/lam1)*(1-ln/c)/PGp(kg[i])
    eta.append(e); B.append(b)

def evals(t,n=N):
    t=mp.mpf(t)
    ex=[mp.exp(-eta[i]*t) for i in range(n)]
    f=mp.fsum(B[i]*ex[i] for i in range(n))
    f1=mp.fsum(-eta[i]*B[i]*ex[i] for i in range(n))
    f2=mp.fsum(eta[i]**2*B[i]*ex[i] for i in range(n))
    f3=mp.fsum(-eta[i]**3*B[i]*ex[i] for i in range(n))
    F=1-mp.fsum(B[i]/eta[i]*ex[i] for i in range(n))
    q=f1/f
    qp=f2/f-q*q
    qpp=f3/f-3*f1*f2/f**2+2*q**3
    h=f/F
    hpp=f2/F-3*f*f1/F**2+2*f**3/F**3
    return dict(f=f,F=F,f1=f1,f2=f2,f3=f3,
                q=q,qp=qp,qpp=qpp,h=h,hpp=hpp)

q=lambda t: evals(t)['q']
qp=lambda t: evals(t)['qp']
qpp=lambda t: evals(t)['qpp']
roots_found={}
for name,fun,guess in [
    ("density_mode",q,("0.010","0.012")),
    ("score_minimum",qp,("0.022","0.024")),
    ("score_curvature_zero",qpp,("0.031","0.032"))
]:
    rr=mp.findroot(fun,tuple(map(mp.mpf,guess)))
    roots_found[name]=mp.nstr(rr,40)

sample_times=[
    "0.0015","0.003","0.005","0.0075","0.010","0.012",
    "0.014","0.016","0.020","0.025","0.035","0.050",
    "0.070","0.100","0.150","0.200","0.300","0.500","1.000"
]
rows={t:{k:mp.nstr(evals(t)[k],20)
         for k in ("q","qp","qpp","h","hpp")}
      for t in sample_times}
grid=np.geomspace(.0015,1,800)
vals=[evals(str(x)) for x in grid]
def sign_changes(arr):
    return [(float(grid[i]),float(grid[i+1]),
             float(arr[i]),float(arr[i+1]))
            for i in range(len(arr)-1) if arr[i]*arr[i+1]<0]
qp_values=[float(v["qp"]) for v in vals]
qpp_values=[float(v["qpp"]) for v in vals]
result={
 "status":"exploratory_only_not_interval_certified",
 "benchmark":{"w1":"25/66","D1":"25","w2":"4/33",
              "D2":"1/4","right_width":"1/2",
              "D_right":"1","kappa":"4"},
 "modes":N,
 "precision_digits":mp.mp.dps,
 "root_data":{"c":mp.nstr(c,30),"eta2":mp.nstr(eta[0],30),
              "B2":mp.nstr(B[0],30),"B3":mp.nstr(B[1],30)},
 "roots":roots_found,
 "samples":rows,
 "scan":{"interval":["0.0015","1"],"log_grid_points":800,
         "qprime_sign_changes":sign_changes(qp_values),
         "qsecond_sign_changes":sign_changes(qpp_values),
         "minimum_qsecond_where_qprime_negative":
           min((float(v["qpp"]),float(grid[i]))
               for i,v in enumerate(vals) if float(v["qp"])<0)},
 "runtime":{"python":platform.python_version(),"mpmath":mp.__version__,
            "numpy":np.__version__,"scipy":scipy.__version__,
            "platform":platform.platform(),"cpu_count":os.cpu_count(),
            "gpu":"not used"}
}
print(json.dumps(result,indent=2))
