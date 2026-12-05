import math,time,platform
import mpmath as mp
import numpy as np
from mpmath import iv
from scipy.optimize import brentq
mp.mp.dps=80; iv.dps=60; I=iv.mpf; N=100; RH=mp.mpf('1e-30')
def matp(k,h,D):
 sD=iv.sqrt(D); a=h/sD; z=k*a; C=iv.cos(z); S=iv.sin(z); Cp=-a*S; Sp=a*C
 return [[C,S/(sD*k)],[-sD*k*S,C]],[[Cp,(Sp*k-S)/(sD*k*k)],[-sD*(S+k*Sp),Cp]]
def mm(A,B): return [[A[0][0]*B[0][0]+A[0][1]*B[1][0],A[0][0]*B[0][1]+A[0][1]*B[1][1]],[A[1][0]*B[0][0]+A[1][1]*B[1][0],A[1][0]*B[0][1]+A[1][1]*B[1][1]]]
def madd(A,B): return [[A[i][j]+B[i][j] for j in range(2)] for i in range(2)]
def pmul(P,Q): A,Ap=P; B,Bp=Q; return mm(A,B),madd(mm(Ap,B),mm(A,Bp))
def fulliv(k):
 A,Ap=pmul(pmul(matp(k,I(1)/2,I(1)),matp(k,I(4)/33,I(1)/4)),matp(k,I(25)/66,I(25)))
 y,p=A[0][0]+4*A[0][1],A[1][0]+4*A[1][1]; yp,pp=Ap[0][0]+4*Ap[0][1],Ap[1][0]+4*Ap[1][1]
 return p+4*y,pp+4*yp
def rightiv(k): return iv.cos(k/2)+4/k*iv.sin(k/2),-iv.sin(k/2)/2+4*(iv.cos(k/2)/(2*k)-iv.sin(k/2)/(k*k))
def matmp(k,h,D):
 z=k*h/mp.sqrt(D); c,s=mp.cos(z),mp.sin(z); return [[c,s/(mp.sqrt(D)*k)],[-mp.sqrt(D)*k*s,c]]
def mmmp(A,B): return [[sum(A[i][q]*B[q][j] for q in range(2)) for j in range(2)] for i in range(2)]
def fullmp(k):
 M=mmmp(matmp(k,mp.mpf(1)/2,1),mmmp(matmp(k,mp.mpf(4)/33,mp.mpf(1)/4),matmp(k,mp.mpf(25)/66,25)))
 return M[1][0]+4*M[1][1]+4*(M[0][0]+4*M[0][1])
def matf(k,h,D):
 z=k*h/math.sqrt(D); c,s=math.cos(z),math.sin(z); return np.array([[c,s/(math.sqrt(D)*k)],[-math.sqrt(D)*k*s,c]])
def fullf(k):
 M=matf(k,.5,1)@matf(k,4/33,.25)@matf(k,25/66,25); return M[1,0]+4*M[1,1]+4*(M[0,0]+4*M[0,1])
def scan():
 grid=np.arange(1e-5,500.05,.05); vals=np.array([fullf(float(x)) for x in grid]); out=[]
 for a,b,fa,fb in zip(grid[:-1],grid[1:],vals[:-1],vals[1:]):
  if fa*fb<0:
   x=brentq(fullf,a,b,xtol=1e-13,rtol=1e-14)
   if not out or x-out[-1]>1e-7: out.append(x)
   if len(out)==N+2: break
 if len(out)!=N+2: raise RuntimeError(len(out))
 return out
def nodecount(kI):
 y,p=I(1),I(4); total=0
 for h,D in [(I(25)/66,I(25)),(I(4)/33,I(1)/4),(I(1)/2,I(1))]:
  sD=iv.sqrt(D); phi=iv.atan2(p/(sD*kI),y); theta=kI*h/sD
  km=(mp.mpf(kI.a)+mp.mpf(kI.b))/2; ym,pm,Dm,hm=mp.mpf(y.mid),mp.mpf(p.mid),mp.mpf(D.mid),mp.mpf(h.mid)
  phim=mp.atan2(pm/(mp.sqrt(Dm)*km),ym); thm=km*hm/mp.sqrt(Dm); low=(phim-mp.pi/2-thm)/mp.pi; high=(phim-mp.pi/2)/mp.pi
  for m in range(int(mp.floor(low))-1,int(mp.ceil(high))+2):
   z=phi-iv.pi/2-m*iv.pi
   if z.a>0 and z.b<theta.a: total+=1
   elif z.b<0 or z.a>theta.b: pass
   else: raise RuntimeError(('ambiguous Sturm',m,z))
  M=matp(kI,h,D)[0]; y,p=M[0][0]*y+M[0][1]*p,M[1][0]*y+M[1][1]*p
 return total
start=time.time(); seeds=scan(); roots=[mp.findroot(fullmp,(mp.mpf(x)-mp.mpf('1e-5'),mp.mpf(x)+mp.mpf('1e-5'))) for x in seeds]
kI=[]
for x in roots:
 lo=mp.nstr(x-RH,75); hi=mp.nstr(x+RH,75); fl=fulliv(I(lo))[0]; fh=fulliv(I(hi))[0]
 assert (fl.b<0 and fh.a>0) or (fl.a>0 and fh.b<0)
 kI.append(I([lo,hi]))
nodes=[nodecount(k) for k in kI]; assert nodes==list(range(N+2)),nodes
lam=[k*k for k in kI]; c,lam1=lam[1],lam[0]
kR1=I(['4.57785945620680872964282824434745928699999999999999999999999999999999997873','4.57785945620680872964282844434745928700000000000000000000000000000000006073']); R1=kR1*kR1
def PGp(k): return -fulliv(k)[1]/(2*k*24)
def PR(k): return rightiv(k)[0]/3
C=(1-c/R1)/PR(kI[1])*(c*PGp(kI[1]))/(1-c/lam1)
eta=[]; B=[]
for i in range(2,101):
 ln=lam[i]; eta.append(ln-c); B.append(C*PR(kI[i])/(1-ln/R1)*(1-ln/lam1)*(1-ln/c)/PGp(kI[i]))
assert B[0].a>0 and B[1].a>0
for i in range(len(eta)-1): assert eta[i+1].a>eta[i].b

t0=I('0.0231'); Cb=I('3e7'); Ce=100*iv.pi**2; ar=I('2.4')
def tailsum(power):
 j=101; term=I(j)**power*iv.exp(-ar*t0*j*j); ratio=(I(j+1)/j)**power*iv.exp(-ar*t0*(2*j+1)); assert ratio.b<1; return term/(1-ratio)
S=[]
for m in range(12):
 v=I(0)
 for e,b in zip(eta,B): v+=max(abs(b.a),abs(b.b))*max(abs(e.a),abs(e.b))**m*iv.exp(-e*t0)
 v+=Cb*Ce**m*tailsum(2*m+2); S.append(v.b*(1+mp.mpf('1e-40')))
M=8
def q2derbound(n):
 z=I(0)
 for k in range(n+1): z+=math.comb(n,k)*(I(S[k])*I(S[n-k+2])+I(S[k+1])*I(S[n-k+1]))
 return z.b*(1+mp.mpf('1e-40'))
rembound=q2derbound(M+1)
def box(lo,hi):
 center=(lo+hi)/2; rad=(hi-lo)/2; tc=I(mp.nstr(center,75)); fd=[I(0) for _ in range(M+4)]
 for e,b in zip(eta,B):
  ex=iv.exp(-e*tc); pw=I(1)
  for m in range(M+4):
   if m: pw*=-e
   fd[m]+=b*pw*ex
 for m in range(M+4):
  tail=Cb*Ce**m*tailsum(2*m+2); fd[m]+=I([-tail.b,tail.b])
 coeff=[]
 for n in range(M+1):
  ac=I(0)
  for k in range(n+1): ac+=(fd[k]*fd[n-k+2]-fd[k+1]*fd[n-k+1])/(mp.factorial(k)*mp.factorial(n-k))
  coeff.append(ac)
 h=I([-rad,rad]); poly=coeff[M]
 for n in range(M-1,-1,-1): poly=poly*h+coeff[n]
 rem=I(rembound)*I(mp.nstr(rad,75))**(M+1)/mp.factorial(M+1)
 return poly+I([-rem.b,rem.b]),rem
A=mp.mpf('0.0231'); Z=mp.mpf('0.025'); nb=1900; minlo=None; worst=None; maxrem=I(0)
for j in range(nb):
 lo=A+(Z-A)*j/nb; hi=A+(Z-A)*(j+1)/nb; val,rem=box(lo,hi)
 if val.a<=0: raise RuntimeError(('box fail',j,lo,hi,val,rem))
 if minlo is None or val.a<minlo: minlo=val.a; worst=(lo,hi,val,rem)
 if rem.b>maxrem.b: maxrem=rem
print('PASS Q2 bridge',A,Z,'boxes',nb,'roots',len(kI),'Sturm nodes 0..101')
print('Q2 derivative ninth bound',mp.nstr(rembound,20))
print('minimum lower bound',mp.nstr(minlo,30))
print('maximum remainder',mp.nstr(maxrem.b,20))
print('worst box',worst)
print('runtime',time.time()-start,platform.platform())
tpair=I('0.025')
lead_iv=B[0]*B[1]*(eta[1]-eta[0])**2*iv.exp(-(eta[0]+eta[1])*tpair)
def abs_upper_interval(x):
    u=max(abs(mp.mpf(x.a)),abs(mp.mpf(x.b)))
    return I(["0",mp.nstr(u,75)])
finite_pair=I(0)
for i in range(len(B)):
 for j in range(i+1,len(B)):
  if i==0 and j==1: continue
  term=(abs_upper_interval(B[i])*abs_upper_interval(B[j])
        *(eta[j]-eta[i])**2*iv.exp(-(eta[i]+eta[j])*tpair))
  finite_pair += term
def tail_moment(k):
 j=101; power=2+2*k
 term=I(j)**power*iv.exp(-I('2.4')*tpair*j*j)
 ratio=I(j+1)**power/I(j)**power*iv.exp(-I('2.4')*tpair*(2*j+1))
 assert ratio.b<1
 return I('3e7')*(I(100)*iv.pi**2)**k*term/(1-ratio)
T0,T2=tail_moment(0),tail_moment(2)
S0,S2=I(0),I(0)
for e,b in zip(eta,B):
 bb=abs_upper_interval(b)
 S0+=bb*iv.exp(-e*tpair)
 S2+=bb*e**2*iv.exp(-e*tpair)
S0+=T0; S2+=T2
tail_pair=2*(T2*S0+T0*S2)
ratio_upper=(finite_pair.b+tail_pair.b)/lead_iv.a*(1+mp.mpf('1e-40'))
print('FIRST_PAIR_DOMINANCE t0=0.025')
print('lead lower',mp.nstr(lead_iv.a,25))
print('finite competing pair upper',mp.nstr(finite_pair.b,25))
print('finite ratio upper',mp.nstr(finite_pair.b/lead_iv.a,20))
print('tail moments T0,T2',mp.nstr(T0.b,15),mp.nstr(T2.b,15))
print('tail pair upper',mp.nstr(tail_pair.b,20))
print('total E upper',mp.nstr(ratio_upper,20))
assert lead_iv.a>0 and ratio_upper<1
print('runtime',time.time()-start,platform.platform())
T1=tail_moment(1)
fI=I(0); fpI=I(0)
for e,b in zip(eta,B):
 ex=iv.exp(-e*t0)
 fI+=b*ex
 fpI-=e*b*ex
fI+=I([-T0.b,T0.b])
fpI+=I([-T1.b,T1.b])
qend=fpI/fI
assert fI.a>0 and qend.b<0
print('f_X(0.0231) enclosure',fI)
print("f_X'(0.0231) enclosure",fpI)
print('q_X(0.0231) enclosure',qend)
