from fractions import Fraction
from flint import arb, acb, ctx
import math, time, platform, sys, os
ctx.prec=240

def Q(s):
 q=Fraction(str(s)); return arb(q.numerator)/q.denominator
ZERO,ONE=Q(0),Q(1)
DX,DELTA=Q('7/22'),Q('2/11')
L=arb('14.23308722745','0.00000000015')
B=arb('4.57785945620680873','0.00000000000000001')**2
GROUND=arb('5.85153416384','0.00000000006')
STEP,CUTOFF=32,8
ERR=Q('0.00000000013')
POLYS={0:[(0,ONE)],1:[(0,Q('-1/2'))],2:[(0,Q('3/4')),(2,Q(-2))],3:[(0,Q('-15/8')),(2,Q(9))],4:[(0,Q('105/16')),(2,Q(-45)),(4,Q(12))]}
NODES=[]
for j in range(STEP*CUTOFF+1):
 y=Q(Fraction(j,STEP)); w=(-y*y).exp()*(1 if j==0 else 2)/(arb.pi().sqrt()*STEP); NODES.append((y,w))

def reflection(length,p,speed,decay):
 if not (speed>0) or not (length*decay>32): return (-length*p/speed).exp()
 e=(-length*decay).exp().upper()
 return acb(arb(0,e),arb(0,e))

def levy_log(p,speed,decay):
 h=speed/p; h2=h*h; w=(1-Q('4/5')*h)/(1+Q('4/5')*h); v=(1-4*h)/(1+4*h)
 e1=reflection(Q('5/33'),p,speed,decay); e2=reflection(Q('16/33'),p,speed,decay); e3=reflection(ONE,p,speed,decay)
 x=w*e1; n1=1-Q('9/11')*x; v2=(x-Q('9/11'))/n1*e2
 lz=(1-Q('16/5')*h/(1+4*h)).log()+(1+(B-L)*h2/(1+L*h2)).log()+(1-Q('9/11')*x).log()+(1+v2).log()-(1-v*e3).log()
 return lz,h,h2,n1,v2,v*e3

def cdf_factor(theta,p,beta,decay):
 lz,iq,iq2,n1,v2,ve3=levy_log(p,beta,decay)
 nf=n1*(1+v2/3)*(1-(Q('1/3')+v2)/(1+v2/3)*ve3)
 xf=(1+GROUND*iq2)*(1+ve3)/((1+Q('4/5')*iq)*(1+B*iq2)*nf)
 return (theta*lz).exp()*xf

def moments(theta,u):
 speed=(DX+theta*DELTA)/(2*u); decay=u.lower()/speed.upper()
 J=[sum((c*u**p for p,c in POLYS[k]),ZERO) for k in range(5)]
 for y,w in NODES:
  p=acb(u,y); inc=w*(cdf_factor(theta,p,speed,decay)-1); z=acb(-y*y,2*u*y)
  for k in range(5): J[k]+=inc.real; inc*=z
 return [v+arb(0,ERR) for v in J]

def k3(theta,t):
 d=DX+theta*DELTA; u=d/(2*t.sqrt()); J=moments(theta,u); m=[v/J[0] for v in J]
 assert J[0].lower()>0,J[0]
 return m[3]-3*m[1]*m[2]+2*m[1]**3

def gap(t): return k3(ONE,t)-k3(ZERO,t)

def A(theta,t):
 d=DX+theta*DELTA; u=d/(2*t.sqrt()); J=moments(theta,u); m=[v/J[0] for v in J]
 k2=m[2]-m[1]**2
 assert J[0].lower()>0 and k2.upper()<0,(J[0],k2)
 return -k2/(t*t)

def Delta(t): return A(ONE,t)-A(ZERO)

def run(sa,sb,n):
 a,b=Fraction(sa),Fraction(sb); minlo=None; maxhi=None; worst=None; start=time.time()
 for j in range(n):
  lo=a+(b-a)*j/n; hi=a+(b-a)*(j+1)/n; mid=(lo+hi)/2; rad=(hi-lo)/2
  g=gap(arb(str(float(mid)),str(float(rad))))
  gl,gu=g.lower(),g.upper()
  if minlo is None or gl<minlo: minlo=gl; worst=(str(lo),str(hi),str(g))
  if maxhi is None or gu>maxhi: maxhi=gu
  if gl<=0: raise RuntimeError(('FAIL',j,lo,hi,g))
 print('PASS_CHUNK',sa,sb,n,'min_lower',minlo,'max_upper',maxhi,'worst',worst,'seconds',time.time()-start,flush=True)

if __name__=='__main__':
 print('python',sys.version.split()[0],'python-flint',__import__('flint').__version__,'precision_bits',ctx.prec,'platform',platform.platform(),flush=True)
 run(os.environ.get('TSTART','.025'),os.environ.get('TEND','.0295'),int(os.environ.get('NBOX','90')))
 dend=Delta(arb('0.070')); print('DELTA_AT_0.070',dend); print('DELTA_ENDPOINT_LOWER',dend.lower()); print('DELTA_ENDPOINT_UPPER',dend.upper())
