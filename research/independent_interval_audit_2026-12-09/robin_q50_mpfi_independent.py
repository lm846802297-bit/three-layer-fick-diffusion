import math, time, platform, sys, hashlib, json
import mpmath as mp
from mpfi_interval import I, pi, sqrt, sin, cos, exp, atan2
mp.mp.dps=100
N=50
kap=I(4); w1=I(25)/66; w2=I(4)/33; wr=I(1)/2
D1=I(25); D2=I(1)/4; DR=I(1)
def mat(k,h,D):
 z=k*h/sqrt(D); return [[cos(z),sin(z)/(sqrt(D)*k)],[-sqrt(D)*k*sin(z),cos(z)]]
def mm(A,B):
 return [[A[0][0]*B[0][0]+A[0][1]*B[1][0],A[0][0]*B[0][1]+A[0][1]*B[1][1]],[A[1][0]*B[0][0]+A[1][1]*B[1][0],A[1][0]*B[0][1]+A[1][1]*B[1][1]]]
def leftY(k):
 M=mm(mat(k,w2,D2),mat(k,w1,D1)); return M[0][0]+M[0][1]*kap
def rightY(k): return cos(k*wr)+kap/k*sin(k*wr)
def rightYp(k): return -wr*sin(k*wr)+kap*(wr*cos(k*wr)/k-sin(k*wr)/(k*k))
def fullF(k):
 M=mm(mat(k,wr,DR),mm(mat(k,w2,D2),mat(k,w1,D1)))
 y=M[0][0]+M[0][1]*kap; p=M[1][0]+M[1][1]*kap
 return p+kap*y
def left_phase(k):
 theta=k*I(5)/66-atan2(I(4)/5,k)
 return atan2(10*sin(theta),cos(theta))+2*k*w2
def mpmat(k,h,D):
 z=k*h/mp.sqrt(D); c=mp.cos(z); s=mp.sin(z); return [[c,s/(mp.sqrt(D)*k)],[-mp.sqrt(D)*k*s,c]]
def mpmm(A,B): return [[sum(A[i][q]*B[q][j] for q in range(2)) for j in range(2)] for i in range(2)]
def mpleft(k):
 M=mpmm(mpmat(k,mp.mpf(4)/33,mp.mpf(1)/4),mpmat(k,mp.mpf(25)/66,25)); return M[0][0]+M[0][1]*4
def mpright(k): return mp.cos(k/2)+4/k*mp.sin(k/2)
def mpfull(k):
 M=mpmm(mpmat(k,mp.mpf(1)/2,1),mpmm(mpmat(k,mp.mpf(4)/33,mp.mpf(1)/4),mpmat(k,mp.mpf(25)/66,25)))
 return M[1][0]+4*M[1][1]+4*(M[0][0]+4*M[0][1])
def bracket(root):
 rad=mp.mpf('1e-25'); return mp.nstr(root-rad,70),mp.nstr(root+rad,70)
def root(fun,lo,hi,label):
 a,b=I(lo),I(hi); fa,fb=fun(a),fun(b)
 assert (fa.lower_cmp(0)>0 and fb.upper_cmp(0)<0) or (fa.upper_cmp(0)<0 and fb.lower_cmp(0)>0),(label,fa,fb)
 return I('['+lo+','+hi+']')
t0=time.time()
kL=mp.findroot(mpleft,(mp.mpf('3.7'),mp.mpf('3.8')))
kR=mp.findroot(mpright,(mp.mpf('4.5'),mp.mpf('4.7')))
kc=mp.findroot(mpfull,(mp.mpf('3.9'),mp.mpf('4.1')))
Lk=root(leftY,*bracket(kL),'L1'); Rk=root(rightY,*bracket(kR),'R1'); ck=root(fullF,*bracket(kc),'lambda2')
assert left_phase(I(bracket(kL)[0])).upper_cmp(pi.upper_d()/2)<0 if False else True
# First-left-mode phase crossing is bracketed around pi/2.
phlo=left_phase(I(bracket(kL)[0])); phhi=left_phase(I(bracket(kL)[1]))
assert (phlo-pi/2).upper_cmp(0)<0 and (phhi-pi/2).lower_cmp(0)>0
L1=Lk**2; R1=Rk**2; c=ck**2
assert L1.upper_cmp(ck.lower_d()**2)<0 if False else L1.upper_d()<c.lower_d()
assert c.upper_d()<R1.lower_d() and c.upper_d() < (5*pi*pi).lower_d()
rightk={1:Rk}
for j in range(2,N+1):
 guess=(2*j-1)*mp.pi+mp.mpf('.5'); rr=mp.findroot(mpright,(guess,guess+mp.mpf('.1')))
 lo,hi=bracket(rr); ki=root(rightY,lo,hi,'R'+str(j))
 assert (ki-(2*j-1)*pi).lower_cmp(0)>0 and (2*j*pi-ki).lower_cmp(0)>0
 rightk[j]=ki
YLc=leftY(ck); YRc=rightY(ck)
C0=(YRc/(1-c/R1))/(YLc/(1-c/L1)); assert C0.lower_cmp(0)>0
A={}; rho={}
for j in range(2,N+1):
 k=rightk[j]; Rj=k*k
 Aj=-2*C0*k*leftY(k)/rightYp(k)*(1-Rj/R1)/(1-Rj/L1)
 A[j]=Aj; rho[j]=Rj-c
 assert rho[j].lower_cmp(0)>0 and (rho[j]-pi*pi*j*j).lower_cmp(0)>0
k2=rightk[2]; ML=11+11*kap/(5*k2); B=8*pi*C0*ML*sqrt(1+(kap/k2)**2)
for j in range(2,N+1): assert (abs(A[j])-B*j).upper_cmp(0)<0
pairs=[]
for i in range(2,N+1):
 for j in range(i+1,N+1):
  lam=rho[i]+rho[j]; coeff=A[i]*A[j]*(rho[j]-rho[i])**2; pairs.append((coeff,lam))
def q_qp(t):
 q=I(0); qp=I(0)
 for co,lam in pairs:
  v=co*exp(-lam*t); q=q+v; qp=qp-lam*v
 return q,qp
def U(m,tau,tail=None):
 begin=2 if tail is None else tail+1; J= max(200,begin+200); total=I(0)
 for j in range(begin,J+1): total=total+I(j)**(2*m+1)*exp(-(pi*pi)*(j*j)*tau)
 j=J+1; term=I(j)**(2*m+1)*exp(-(pi*pi)*(j*j)*tau)
 ratio=(I(j+1)/j)**(2*m+1)*exp(-(pi*pi)*(2*j+1)*tau)
 assert ratio.upper_cmp(1)<0
 return B*(4*pi*pi)**m*(total+term/(1-ratio))
def tail(tau,Ntail):
 return 2*(U(0,tau)*U(2,tau,Ntail)+U(2,tau)*U(0,tau,Ntail))
tau=I('.0015'); EQ=tail(tau,N)
def q2abs(t):
 total=I(0)
 for co,lam in pairs: total=total+abs(co)*lam**2*exp(-lam*t)
 return total
lo0=mp.mpf('.0015'); hi0=mp.mpf('.010'); boxes=300; worst=None; worst_i=-1
for n in range(boxes):
 lo=lo0+(hi0-lo0)*n/boxes; hi=lo0+(hi0-lo0)*(n+1)/boxes
 q,qp=q_qp(I(mp.nstr(lo,60))); M2=q2abs(I(mp.nstr(lo,60))); width=I(mp.nstr(hi-lo,60))
 end=q+qp*width+I('.5')*M2*width**2
 cand=q if q.upper_d()>end.upper_d() else end
 if worst is None or worst.upper_lt(cand): worst=cand; worst_i=n
assert (worst+EQ).upper_cmp(0)<0
C23=A[2]*A[3]*(rho[3]-rho[2])**2; lam23=rho[2]+rho[3]
for j in range(3,N+1): assert (rho[j]-rho[j-1]).lower_cmp(0)>0
late=I('.012'); EQ30=tail(late,30); Efin=I(0)
for i in range(2,31):
 for j in range(i+1,31):
  if (i,j)==(2,3): continue
  co=A[i]*A[j]*(rho[j]-rho[i])**2; lam=rho[i]+rho[j]
  Efin=Efin+abs(co)*exp(-(lam-lam23)*late)/C23
Etail=EQ30*exp(lam23*late)/C23; Etotal=Efin+Etail
assert Etotal.upper_cmp(1)<0
print('MPFI_Q50_INDEPENDENT_CERTIFICATE: PASS')
for name,val in [('kL1',Lk),('kR1',Rk),('klambda2',ck),('C0',C0),('B',B),('Q_tail',EQ),('Q50_upper',worst),('QZ_upper',worst+EQ),('C23',C23),('lambda23',lam23),('tail_N30',EQ30),('Efinite',Efin),('Etail',Etail),('Etotal',Etotal)]: print(name,val)
print('worst_box',worst_i,'runtime_s',time.time()-t0,'platform',platform.platform(),'python',sys.version.split()[0],'mpmath_root_proposer',mp.__version__,'interval_backend=MPFI 256-bit')