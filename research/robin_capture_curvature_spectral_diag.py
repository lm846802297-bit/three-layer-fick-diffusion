import math, time, platform, sys
import mpmath as mp
import numpy as np
from scipy.optimize import brentq
mp.mp.dps=60
K=mp.mpf(4)
def mat(k,h,D):
 z=k*h/mp.sqrt(D); c,s=mp.cos(z),mp.sin(z)
 return ((c,s/(mp.sqrt(D)*k)),(-mp.sqrt(D)*k*s,c))
def mm(A,B): return tuple(tuple(sum(A[i][q]*B[q][j] for q in range(2)) for j in range(2)) for i in range(2))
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
def cdfjets(t,eta,B):
 ex=[mp.exp(-eta[i]*t) for i in range(len(eta))]
 f=mp.fsum(B[i]*ex[i] for i in range(len(eta)))
 fp=mp.fsum(-eta[i]*B[i]*ex[i] for i in range(len(eta)))
 fpp=mp.fsum(eta[i]**2*B[i]*ex[i] for i in range(len(eta)))
 F=1-mp.fsum(B[i]/eta[i]*ex[i] for i in range(len(eta)))
 h=f/F; hp=fp/F-h*h; hpp=fpp/F-3*h*fp/F+2*h**3
 return F,f,h,hp,hpp
def curvature(t,eta,BX,BT,alpha,beta):
 FX,fx,hx,hxp,hxpp=cdfjets(t,eta,BX)
 FT,ft,ht,htp,htpp=cdfjets(t,eta,BT)
 if ht<=alpha: return None,(FX,FT,hx,ht)
 Delta=hxp-htp
 R=htpp/(ht-alpha)-htp**2/(ht-alpha)**2-hxpp/(hx+beta)+hxp**2/(hx+beta)**2
 return -Delta+R,(Delta,R,hx,ht,hxp,htp,hxpp,htpp)
def main(N=800):
 start=time.time(); eta,BX,BT=build(N)
 a=mp.mpf('14.2330872274168480812101'); c=mp.mpf('15.80112306464483283'); b=mp.mpf('20.9567972008113169075642')
 alpha=c-a; beta=b-c
 print('N',N,'alpha',alpha,'beta',beta,'eta2',eta[0],'eta3',eta[1]); print('ENV',platform.platform(),'Python',sys.version.split()[0],'mpmath',mp.__version__,'numpy',np.__version__,'scipy',__import__('scipy').__version__,'cpu_count',__import__('os').cpu_count())
 for t in [mp.mpf(x) for x in ['0.001','0.005','0.01','0.02','0.025','0.03','0.04','0.05','0.075','0.1','0.14','0.2','0.3','0.5','1.0']]:
  C,info=curvature(t,eta,BX,BT,alpha,beta)
  print('t',mp.nstr(t,7),'C',mp.nstr(C,14) if C is not None else 'outside', 'info',tuple(mp.nstr(v,8) for v in info[2:4]) if C is not None else tuple(mp.nstr(v,8) for v in info))
 lo,hi=mp.mpf('.10'),mp.mpf('.14')
 f=lambda t:cdfjets(t,eta,BT)[2]-alpha
 print('hT endpoints',f(lo),f(hi))
 if f(lo)*f(hi)<0:
  ts=mp.findroot(f,mp.mpf('.104')); print('tstar',mp.nstr(ts,30))
  for x in ['0.025','0.04','0.06','0.08','0.09','0.095','0.10','0.102','0.103','0.104','0.1045']:
   cc,ii=curvature(mp.mpf(x),eta,BX,BT,alpha,beta); print('C_SAMPLE',x,mp.nstr(cc,20) if cc is not None else 'outside')
 print('seconds',time.time()-start)
if __name__=='__main__': main(int(sys.argv[1]) if len(sys.argv)>1 else 800)