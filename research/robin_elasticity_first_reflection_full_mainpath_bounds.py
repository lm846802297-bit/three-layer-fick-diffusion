"""Exact-rational CDF reflection bounds including the main-path coefficient convolution."""
from fractions import Fraction as F
from decimal import Decimal, getcontext
from math import comb, factorial
getcontext().prec=80

def rising(x,m):
 v=F(1)
 for j in range(m):v*=x+j
 return v

def falling(x,m):
 v=F(1)
 for j in range(m):v*=x-j
 return v

def Cnk(n,k):
 alpha=F(n+1,2)
 return sum(F(comb(k,j))*falling(n,j)*rising(alpha,k-j)*F(1,16)**(k-j)*rising(F(n,2),k-j) for j in range(min(k,n)+1))

def dec(x):return Decimal(x.numerator)/Decimal(x.denominator)

def exp_upper(x,N=40):
 return 1/sum((x**n/F(factorial(n)) for n in range(N+1)),F(0))

def P(k,z):
 if k==0:return F(1)
 if k==1:return z
 if k==2:return z*z-2*z
 if k==3:return z**3-6*z*z+6*z
 return z**4-12*z**3+36*z*z-24*z

def mainpath_coeff_bounds(order=16):
 def I(a,b=None):
  a=F(a);b=a if b is None else F(b);return a,b
 def add(x,y):return x[0]+y[0],x[1]+y[1]
 def neg(x):return -x[1],-x[0]
 def sub(x,y):return add(x,neg(y))
 def mul(x,y):
  v=(x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]);return min(v),max(v)
 def scale(x,c):return mul(x,I(c))
 def absup(x):return max(abs(x[0]),abs(x[1]))
 def powi(x,n):
  r=I(1)
  for _ in range(n):r=mul(r,x)
  return r
 def padd(a,b):
  n=max(len(a),len(b));return [add(a[i] if i<len(a) else I(0),b[i] if i<len(b) else I(0)) for i in range(n)]
 def pmul(a,b):
  out=[I(0) for _ in range(len(a)+len(b)-1)]
  for i,x in enumerate(a):
   for j,y in enumerate(b):out[i+j]=add(out[i+j],mul(x,y))
  return out
 ground=I("5.85153416378","5.85153416390")
 root_b=I("4.57785945620680872","4.57785945620680874")
 bcoef=mul(root_b,root_b);lcoef=I("14.2330872273","14.2330872276")
 log_coeff=[[I(0)] for _ in range(order+1)]
 for n in range(1,order+1):
  # Full linear-factor contribution at every order.
  lx=I(F((-1)**n,n)*F(4,5)**n)
  lz=I(F((-1)**n,n)*(F(4)**n-F(4,5)**n))
  if n%2==0:
   m=n//2;sgn=1 if m%2 else -1
   lx=add(lx,scale(sub(powi(ground,m),powi(bcoef,m)),F(sgn,m)))
   lz=add(lz,scale(sub(powi(bcoef,m),powi(lcoef,m)),F(sgn,m)))
  log_coeff[n]=[lx,lz]
 coeff=[[I(1)]]
 for n in range(1,order+1):
  acc=[I(0)]
  for k in range(1,n+1):
   term=pmul(log_coeff[k],coeff[n-k]);term=[scale(v,k) for v in term];acc=padd(acc,term)
  coeff.append([scale(v,F(1,n)) for v in acc])
 c={0:F(1)}
 for n in range(1,order+1):
  power=coeff[n];degree=len(power)-1;bern=[]
  for k in range(degree+1):
   value=I(0)
   for j in range(k+1):value=add(value,scale(power[j],F(comb(k,j),comb(degree,j))))
   bern.append(value)
  c[n]=max(absup(v) for v in bern)
 return c

def main():
 c=mainpath_coeff_bounds(16)
 # w(h)=1+sum_{n>=1} 2*(-4/5)^n h^n; only absolute bounds are used.
 a=F(9,11)
 d={}
 for n in range(17):
  d[n]=a*sum((c[j]*(F(1) if n-j==0 else 2*F(4,5)**(n-j)) for j in range(n+1)),F(0))
 # On |h|=1/8, |R_theta|<9 and |a w|<=1; product Cauchy tail M=9.
 n0=32
 ratio_c=F(n0+1,n0-3)*F(n0+1,n0)**8
 ratio_tail=ratio_c/F(8)
 assert ratio_tail<F(1,5)
 wtilde=[]
 for k in range(4):
  finite=sum((d[n]*F(1,64)**n*Cnk(n,k) for n in range(1,17)),F(0))
  tail17_31=sum((9*F(1,8)**n*Cnk(n,k) for n in range(17,32)),F(0))
  first32=9*F(1,8)**32*Cnk(32,k)
  tail32=first32/(1-ratio_tail)
  total=(F(1) if k==0 else F(0))+finite+tail17_31+tail32
  wtilde.append(total)

 # First reflection: z(theta,u)=u^2[(1+L/d)^2-1], worst u=4.
 L=F(5,33);d0=F(7,22);delta=F(2,11);u2=F(16)
 boxes=10000
 maxima=[F(0) for _ in range(4)];argmax=[None for _ in range(4)]
 for i in range(boxes):
  ta=F(i,boxes);tb=F(i+1,boxes)
  da=d0+delta*ta;db=d0+delta*tb
  zlo=u2*(2*L/db+(L/db)**2)
  zhi=u2*(2*L/da+(L/da)**2)
  ex=exp_upper(zlo,40)
  for k in range(4):
   prod=sum((F(comb(k,j))*abs(P(k-j,zhi))*wtilde[j] for j in range(k+1)),F(0))
   bound=(1-ta)*ex*prod
   if bound>maxima[k]:maxima[k]=bound;argmax[k]=(ta,tb,zlo,zhi)

 # All m>=2 powers: |R_theta(h)*(9w/11)^m|<=9 on |h|=1/8.
 # Hence the coefficient majorant is 9*8^n for every m>=2.
 S=[]
 for k in range(4):
  finite=sum((9*F(1,8)**n*Cnk(n,k) for n in range(1,32)),F(0))
  first=9*F(1,8)**32*Cnk(32,k)
  tail=first/(1-ratio_tail)
  S.append((F(1) if k==0 else F(0))+finite+tail)
 M=max(S)
 dmax=F(1,2)
 z2=u2*(2*(2*L)/dmax+(2*L/dmax)**2)
 z3=u2*(2*(3*L)/dmax+(3*L/dmax)**2)
 delta_z=z3-z2
 ez2=exp_upper(z2,160);edelta=exp_upper(delta_z,200)
 ratio=(F(4,3)**6)*edelta
 m2=(z2+1)**3*ez2
 tail_m=F(2197)*F(3**6)*ez2*edelta/(1-ratio)
 pathsum=m2+tail_m
 higher=[F(104)*M*pathsum for _ in range(4)]

 # Combine CDF-level W jets: F/F0=1+W_main+W_reflected.
 Wmain=[
 F("0.066248699714906123020915276091357278059372711810098845182121393129551411446693305"),
 F("0.072476376765994368826287649810830325692533297214751611836612722828675071396020653"),
 F("0.014105007320815090217406575684116427208632760075486038648627929750472320218551965"),
 F("0.0060031031832121643222338341043695709173745872509901184530276136488767754007680910")]
 W=[Wmain[k]+maxima[k]+higher[k] for k in range(4)]
 w0,w1,w2,w3=W
 q2=w2/(1-w0)+w1*w1/(1-w0)**2
 q3=w3/(1-w0)+3*w1*w2/(1-w0)**2+2*w1**3/(1-w0)**3
 print("FULL_MAINPATH_CONVOLVED_N1_REFLECTION_ENCLOSURE: PASS")
 print("mainpath_coeff_bounds_1_16",[dec(c[n]) for n in range(1,17)])
 print("convolved_first_reflection_coefficients_0_16",[dec(d[n]) for n in range(17)])
 print("first_reflection_wtilde_bounds",*[dec(v) for v in wtilde])
 print("first_reflection_W_bounds",*[dec(v) for v in maxima])
 print("first_reflection_argmax",argmax)
 print("higher_m_ge2_W_bounds",*[dec(v) for v in higher])
 print("total_W_bounds",*[dec(v) for v in W])
 print("total_log_q2_q3",dec(q2),dec(q3))
 print("remaining_q2_q3_budget",dec(F("0.022")-q2),dec(F("0.013")-q3))
 assert q2<F("0.022") and q3<F("0.013")

if __name__=='__main__':main()
