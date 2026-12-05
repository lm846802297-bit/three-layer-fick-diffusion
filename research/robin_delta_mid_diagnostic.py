import math, time, platform, sys
import mpmath as mp
import numpy as np
from scipy.optimize import brentq
mp.mp.dps = 60
K = mp.mpf(4)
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
def fmat(k,h,D):
 z=k*h/math.sqrt(D); c,s=math.cos(z),math.sin(z)
 return np.array([[c,s/(math.sqrt(D)*k)],[-math.sqrt(D)*k*s,c]])
def fullf(k):
 M=fmat(k,.5,1)@fmat(k,4/33,.25)@fmat(k,25/66,25)
 return M[1,0]+4*M[1,1]+4*(M[0,0]+4*M[0,1])
def leftf(k):
 M=fmat(k,4/33,.25)@fmat(k,25/66,25)
 return M[0,0]+4*M[0,1]
def rightf(k): return math.cos(k/2)+4*math.sin(k/2)/k
def roots(fun_mp,fun_float,count,kmax,step=.05):
 grid=np.arange(1e-5,kmax+step,step); vals=np.array([fun_float(float(x)) for x in grid]); out=[]
 for x1,x2,y1,y2 in zip(grid[:-1],grid[1:],vals[:-1],vals[1:]):
  if y1*y2<0:
   x=brentq(fun_float,x1,x2,xtol=1e-13,rtol=1e-14)
   if not out or x-float(out[-1])>1e-7:
    out.append(mp.findroot(fun_mp,(mp.mpf(str(x))-mp.mpf('1e-5'),mp.mpf(str(x))+mp.mpf('1e-5'))))
   if len(out)==count: break
 if len(out)!=count: raise RuntimeError((len(out),count))
 return out
def build(N):
 kg=roots(full,fullf,N+2,7*N); kl=roots(left,leftf,N+1,18*N); kr=roots(right,rightf,N+1,7*N)
 lam=[x*x for x in kg]; LL=[x*x for x in kl]; RR=[x*x for x in kr]
 c=lam[1]; lam1=lam[0]; R1=RR[0]
 def PGp(k): return -mp.diff(full,k)/(2*k*24)
 def PR(k): return right(k)/3
 C=((1-c/R1)/PR(mp.sqrt(c))*(c*PGp(kg[1]))/(1-c/lam1))
 eta=[]; BX=[]
 for i in range(2,N+2):
  ln=lam[i]; e=ln-c
  b=(C*PR(kg[i])/(1-ln/R1)*(1-ln/lam1)*(1-ln/c)/PGp(kg[i]))
  eta.append(e); BX.append(b)
 rho=[RR[j]-c for j in range(1,N+1)]; sigma=[LL[j]-c for j in range(1,N+1)]
 BT=[]
 for e,bx in zip(eta,BX):
  fac=mp.mpf(1)
  for rj,sj in zip(rho,sigma): fac *= (1-e/sj)/(1-e/rj)
  BT.append(bx*fac)
 return eta,BX,BT
def hprime(t,eta,coeff):
 ex=[mp.exp(-eta[i]*t) for i in range(len(eta))]
 f=mp.fsum(coeff[i]*ex[i] for i in range(len(eta)))
 fp=mp.fsum(-eta[i]*coeff[i]*ex[i] for i in range(len(eta)))
 F=1-mp.fsum(coeff[i]/eta[i]*ex[i] for i in range(len(eta)))
 h=f/F
 return fp/F-h*h
def run():
 start=time.time(); times=[mp.mpf(x) for x in ('0.025','0.0255','0.03','0.04','0.05','0.075','0.10','0.12','0.14')]
 print('DIAGNOSTIC finite-mode T-residue product; not interval certified')
 print('python',sys.version.split()[0],'mpmath',mp.__version__,'numpy',np.__version__,'cpu',platform.processor())
 for N in (400,600,800):
  t0=time.time(); eta,BX,BT=build(N); vals=[]
  for t in times: vals.append(hprime(t,eta,BX)-hprime(t,eta,BT))
  print('N',N,'setup_seconds',round(time.time()-t0,3),'eta2',mp.nstr(eta[0],16),'eta3',mp.nstr(eta[1],16))
  for t,d in zip(times,vals): print(mp.nstr(t,6),mp.nstr(d,24))
 print('TOTAL_SECONDS',round(time.time()-start,3))
if __name__=='__main__': run()
