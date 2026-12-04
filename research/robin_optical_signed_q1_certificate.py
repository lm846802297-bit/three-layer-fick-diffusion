"""Exact-rational signed first-log-derivative bounds for both optical endpoints."""
from fractions import Fraction as F
from decimal import Decimal, getcontext
from math import comb
import json, hashlib, platform, sys
from pathlib import Path
getcontext().prec=80

def rising(x,m):
    v=F(1)
    for j in range(m): v*=x+j
    return v

def falling(x,m):
    v=F(1)
    for j in range(m): v*=x-j
    return v

def Cnk(n,k):
    alpha=F(n+1,2)
    return sum(F(comb(k,j))*falling(n,j)*rising(alpha,k-j)*F(1,16)**(k-j)*rising(F(n,2),k-j) for j in range(min(k,n)+1))

def I(a,b=None):
    a=F(a); b=a if b is None else F(b); return a,b

def add(x,y): return x[0]+y[0],x[1]+y[1]
def neg(x): return -x[1],-x[0]
def sub(x,y): return add(x,neg(y))
def mul(x,y):
    v=(x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]); return min(v),max(v)
def scale(x,c): return mul(x,I(c))
def powi(x,n):
    r=I(1)
    for _ in range(n): r=mul(r,x)
    return r
def padd(a,b):
    n=max(len(a),len(b)); return [add(a[i] if i<len(a) else I(0),b[i] if i<len(b) else I(0)) for i in range(n)]
def pmul(a,b):
    out=[I(0) for _ in range(len(a)+len(b)-1)]
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]=add(out[i+j],mul(x,y))
    return out

def coeff_bounds(theta,order=16):
    G=I('5.85153416378','5.85153416390')
    rb=I('4.57785945620680872','4.57785945620680874')
    B=mul(rb,rb); L=I('14.2330872273','14.2330872276')
    logs=[]
    for n in range(order+1):
        if n==0: logs.append(I(0)); continue
        lx=I(F((-1)**n,n)*F(4,5)**n)
        lz=I(F((-1)**n,n)*(F(4)**n-F(4,5)**n))
        if n%2==0:
            m=n//2; s=1 if m%2 else -1
            lx=add(lx,scale(sub(powi(G,m),powi(B,m)),F(s,m)))
            lz=add(lz,scale(sub(powi(B,m),powi(L,m)),F(s,m)))
        logs.append(add(lx,scale(lz,theta)))
    coeff=[I(1)]
    for n in range(1,order+1):
        acc=I(0)
        for k in range(1,n+1): acc=add(acc,scale(mul(logs[k],coeff[n-k]),k))
        coeff.append(scale(acc,F(1,n)))
    return {n:max(abs(coeff[n][0]),abs(coeff[n][1])) for n in range(1,order+1)}

def dec(x): return Decimal(x.numerator)/Decimal(x.denominator)

# Archived uniform CDF-level reflected-path bounds for u>=4. Each W_k is t^k
# times the kth derivative of the reflected CDF correction. The path envelope
# is proportional to (z+1)^3 exp(-z); z0=50176/1089>46, so z(z+1)^3 exp(-z)
# decreases. Therefore u^2 W_1,ref is bounded by 16 times its u=4 envelope.
Wref0=F('0.000046777447320217181451998739529550681437296762803636682102880655665058725964749079')
Wref1=F('0.000059373407790879052237421489104010557640492562485356764730396051321781002084693243')
W0main=F('0.066167117791777348185648790119564894550483453675959064525440193195866685167943405')
W0=W0main+Wref0
reflection_u2_tWprime=16*Wref1
C11=Cnk(1,1)
rho=F(33,29)*F(34,33)**4*F(33,32)**4/F(8)
assert rho < F(182,1000)

rows=[]
for name,theta,beta,sqrtb,c1 in [
    ('T',1,F(1,16),F(1,4),F(-4)),
    ('X',0,F(49,1936),F(7,44),F(-4,5))]:
    cb=coeff_bounds(theta,16)
    x=sqrtb/F(16) # t/sqrt(beta)=sqrt(beta)/u^2 at u=4
    finite=sum((cb[n]*x**n*Cnk(n,1) for n in range(2,17)),F(0))
    mid=sum((9*F(1,8)**n*Cnk(n,1)*(x/F(1,64))**n for n in range(17,32)),F(0))
    first=9*F(1,8)**32*Cnk(32,1)*(x/F(1,64))**32
    tail=first/(1-rho)
    remainder_main=16*(finite+mid+tail)
    R1=remainder_main+reflection_u2_tWprime
    N=abs(c1)*sqrtb
    A_min=(-N-R1)/(1-W0)
    A_max=(-N*F(15,16)+R1)/(1+W0)
    assert A_max < 0
    rows.append({'endpoint':name,'theta':theta,'beta':str(beta),'sqrt_beta':str(sqrtb),'c1':str(c1),
        'coefficient_abs_bounds_n1_to16':[str(cb[n]) for n in range(1,17)],
        'mainpath_n_ge2_u2_tWprime_bound':str(dec(remainder_main)),
        'reflected_u2_tWprime_bound':str(dec(reflection_u2_tWprime)),
        'leading_N':str(dec(N)),'A_interval':[str(dec(A_min)),str(dec(A_max))]})

result={'status':'PASS_SIGNED_OPTICAL_FIRST_LOG_JET','domain':'u>=4; endpoints theta=0 and theta=1',
 'definition':'A_theta=u^2*t*(log(1+W_theta))\'',
 'W0_upper':str(dec(W0)),'C11':str(C11),'Cauchy_tail_ratio_upper':str(dec(rho)),
 'reflected_u2_tWprime_upper':str(dec(reflection_u2_tWprime)),
 'reflection_envelope_z0':str(F(16)*((1+2*F(16,33))**2-1)),
 'endpoints':rows,
 'runtime':{'python':sys.version.split()[0],'platform':platform.platform(),'arithmetic':'fractions.Fraction exact rational; Decimal 80-digit display','gpu':'not used'},
 'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
print(json.dumps(result,indent=2))
Path('optical_signed_q1_certificate_clean_output.json').write_text(json.dumps(result,indent=2)+'\n')
