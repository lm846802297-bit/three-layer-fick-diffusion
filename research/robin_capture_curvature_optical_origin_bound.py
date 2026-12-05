"""Exact-rational short-time bound for final capture curvature.

Bounds the optical main-path logarithmic derivatives through third order,
adds a uniform exponentially small reflected-path envelope, and evaluates
R=(log(h_T-alpha))''-(log(h_X+beta))'' after cancelling the common 2/t^2.
"""
from fractions import Fraction as F
from decimal import Decimal, getcontext
from math import comb, factorial
getcontext().prec=80

BMIN=F(49,1936)
SQRT_BMIN=F(7,44)
T0=F(1,6400)

def rising(x,m):
    v=F(1)
    for j in range(m): v*=x+j
    return v

def falling(x,m):
    v=F(1)
    for j in range(m): v*=x-j
    return v

def Cnk(n,k):
    a=F(n+1,2)
    return sum(F(comb(k,j))*falling(n,j)*rising(a,k-j)*F(1,16)**(k-j)*rising(F(n,2),k-j)
               for j in range(min(k,n)+1))

def Dnk(n,k):
    """Uniform bound for |r_n^(k)| on 0<t<=T0, beta>=BMIN."""
    total=F(0)
    for j in range(min(k,n)+1):
        r=k-j
        term=F(comb(k,j))*falling(n,j)*rising(F(n+1,2),r)*rising(F(n,2),r)
        term*=SQRT_BMIN**(-n)*BMIN**(-r)*T0**(n-j)
        total+=term
    return total

def interval_ops():
    def I(a,b=None):
        a=F(a); b=a if b is None else F(b); return a,b
    def add(x,y): return x[0]+y[0],x[1]+y[1]
    def neg(x): return -x[1],-x[0]
    def sub(x,y): return add(x,neg(y))
    def mul(x,y):
        v=(x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]); return min(v),max(v)
    def scale(x,c): return mul(x,I(c))
    def absup(x): return max(abs(x[0]),abs(x[1]))
    def powi(x,n):
        r=I(1)
        for _ in range(n): r=mul(r,x)
        return r
    def padd(a,b):
        n=max(len(a),len(b))
        return [add(a[i] if i<len(a) else I(0),b[i] if i<len(b) else I(0)) for i in range(n)]
    def pmul(a,b):
        out=[I(0) for _ in range(len(a)+len(b)-1)]
        for i,x in enumerate(a):
            for j,y in enumerate(b): out[i+j]=add(out[i+j],mul(x,y))
        return out
    return I,add,sub,mul,scale,absup,powi,padd,pmul

def coeff_bounds(order=16):
    I,add,sub,mul,scale,absup,powi,padd,pmul=interval_ops()
    ground=I("5.85153416378","5.85153416390")
    root_b=I("4.57785945620680872","4.57785945620680874")
    bcoef=mul(root_b,root_b)
    lcoef=I("14.2330872273","14.2330872276")
    logs=[[I(0)] for _ in range(order+1)]
    for n in range(1,order+1):
        lx=I(F((-1)**n,n)*F(4,5)**n)
        lz=I(F((-1)**n,n)*(F(4)**n-F(4,5)**n))
        if n%2==0:
            m=n//2; s=1 if m%2 else -1
            lx=add(lx,scale(sub(powi(ground,m),powi(bcoef,m)),F(s,m)))
            lz=add(lz,scale(sub(powi(bcoef,m),powi(lcoef,m)),F(s,m)))
        logs[n]=[lx,lz]
    co=[[I(1)]]
    for n in range(1,order+1):
        acc=[I(0)]
        for k in range(1,n+1):
            v=pmul(logs[k],co[n-k]); v=[scale(x,k) for x in v]
            acc=padd(acc,v)
        co.append([scale(x,F(1,n)) for x in acc])
    bounds={0:F(1)}
    for n in range(1,order+1):
        p=co[n]; degree=len(p)-1; bern=[]
        for k in range(degree+1):
            v=I(0)
            for j in range(k+1): v=add(v,scale(p[j],F(comb(k,j),comb(degree,j))))
            bern.append(v)
        bounds[n]=max(absup(x) for x in bern)
    return bounds

def cauchy_ratio(n0=32,k=3):
    # Ratio of successive coefficient-majorant terms 9*8^n*D_{n,k}.
    # Bound each summand's ratio uniformly for j<=k.
    return 8*T0/SQRT_BMIN*F(n0+1,n0+1-k)*F(n0+1,n0)**(2*k)

def derivative_sums(bounds,kmax=3):
    sums=[]
    for k in range(kmax+1):
        finite=sum((bounds[n]*Dnk(n,k) for n in range(1,17)),F(0))
        mid=sum((9*F(8)**n*Dnk(n,k) for n in range(17,32)),F(0))
        rho=cauchy_ratio(32,k)
        assert rho<F(1,2)
        first=9*F(8)**32*Dnk(32,k)
        tail=first/(1-rho)
        sums.append(finite+mid+tail)
    return sums

def exp_upper(x,N=500):
    return 1/sum((x**n/F(factorial(n)) for n in range(N+1)),F(0))

def reflected_unweighted_bounds(sums,kmax=3):
    # Every reflected path has length >= L1=5/33. For d>=7/22,
    # gamma=((d+L)^2-d^2)/4 >= 65/2178.
    gamma=F(65,2178)
    z=gamma/T0
    e=exp_upper(z,500)
    # |d^m exp(-gamma/t)/dt^m| <= 6*t^-m*(z+1)^m*exp(-z), m<=3.
    # Combining with shifted r_n derivatives and the archived exact path sum
    # M_path<1000; the first n1-reflection family has coefficient sum <9.
    Mref=F(1009)
    result=[]
    for k in range(kmax+1):
        total=F(0)
        for j in range(k+1):
            m=k-j
            # t^-m=(z/gamma)^m; monotonicity of z^m(z+1)^m exp(-z)
            # on z>=gamma/T0 holds since z>191.
            E=6*gamma**(-m)*z**m*(z+1)**m*e
            total+=F(comb(k,j))*E*sums[j]
        result.append(Mref*total)
    return result

def dec(x): return Decimal(x.numerator)/Decimal(x.denominator)

def main():
    cb=coeff_bounds(16)
    # c1 is exact at theta=0,1; all c_n>=2 use uniform Bernstein bounds.
    sums=derivative_sums(cb,3)
    ref=reflected_unweighted_bounds(sums,3)
    W0=sums[0]+ref[0]
    W2=sums[2]+ref[2]
    W3=sums[3]+ref[3]
    print('mainpath_W0_W1_W2_W3_bounds',*[dec(x) for x in sums])
    print('reflected_W0_W1_W2_W3_bounds',*[dec(x) for x in ref])

    # Endpoint-specific first derivatives.
    data=[
      {'name':'T','beta':F(1,16),'c1':F(-4),'lam_lo':F('14.2330872273413945531881'),
       'lam_hi':F('14.2330872274923016092321')},
      {'name':'X','beta':F(49,1936),'c1':F(-4,5),'lam_lo':F('20.9567972007820985332003074125962705189067628747782692687681320121225473684'),
       'lam_hi':F('20.9567972007820985332003092437400530016302547319096070077518468121225495962')}
    ]
    results={}
    for v in data:
        beta=v['beta']; c1=v['c1']
        # sqrt(beta) is rational at both endpoints.
        sqrtb=F(1,4) if v['name']=='T' else F(7,44)
        a=c1/sqrtb
        # r1 <= t/sqrt(beta), and |r1'-1/sqrt(beta)| <= t/beta^(3/2).
        Wabs=sums[0]+ref[0]
        deltaW1=abs(c1)*T0/(beta*sqrtb)
        # Add all n>=2 derivative contributions, then reflected paths.
        n_ge2=sum((cb[n]*Dnk(n,1) for n in range(2,17)),F(0))
        n_ge2+=sum((9*F(8)**n*Dnk(n,1) for n in range(17,32)),F(0))
        rho=cauchy_ratio(32,1)
        n_ge2+=9*F(8)**32*Dnk(32,1)/(1-rho)
        deltaW1+=n_ge2+ref[1]
        ell1_delta=(deltaW1+abs(a)*Wabs)/(1-Wabs)
        W1abs=abs(a)+deltaW1
        ell2=W2/(1-Wabs)+W1abs**2/(1-Wabs)**2
        ell3=(W3/(1-Wabs)+3*W1abs*W2/(1-Wabs)**2+2*W1abs**3/(1-Wabs)**3)
        results[v['name']]={'beta':beta,'sqrtb':sqrtb,'a':a,'lambda_lo':v['lam_lo'],'lambda_hi':v['lam_hi'],
                            'Wabs':Wabs,'deltaW1':deltaW1,'ell1_delta':ell1_delta,'W1abs':W1abs,
                            'ell2':ell2,'ell3':ell3}
        print(v['name'],'c1_over_sqrtbeta',dec(a),'W_abs',dec(Wabs),'delta_ell1',dec(ell1_delta),
              'ell1_abs',dec(abs(a)+ell1_delta),'ell2_abs',dec(ell2),'ell3_abs',dec(ell3))

    T=results['T']; X=results['X']
    # z=-t/(2 beta)+lambda*t^2/beta+t^2*ell'/beta.
    zT= T['beta']
    zT_abs=T0/(2*zT)+T['lambda_hi']*T0**2/zT+T0**2*(abs(T['a'])+T['ell1_delta'])/zT
    zX=X['beta']
    zX_abs=T0/(2*zX)+X['lambda_hi']*T0**2/zX+T0**2*(abs(X['a'])+X['ell1_delta'])/zX
    zTpp_hi=(2*T['lambda_hi']+2*(T['a']+T['ell1_delta'])+4*T0*T['ell2']+T0**2*T['ell3'])/zT
    zXpp_lo=(2*X['lambda_lo']+2*(X['a']-X['ell1_delta'])-4*T0*X['ell2']-T0**2*X['ell3'])/zX
    zXprime_abs=(F(1,2)/zX+2*X['lambda_hi']*T0/zX
                 +(2*T0*(abs(X['a'])+X['ell1_delta'])+T0**2*X['ell2'])/zX)
    assert zT_abs<1 and zX_abs<1
    assert zTpp_hi<0 and zXpp_lo>0
    phiT_hi=zTpp_hi/(1+zT_abs)
    phiX_lo=zXpp_lo/(1+zX_abs)-zXprime_abs**2/(1-zX_abs)**2
    R_hi=phiT_hi-phiX_lo
    print('zT_abs_upper',dec(zT_abs),'zX_abs_upper',dec(zX_abs))
    print('zT_second_upper',dec(zTpp_hi),'zX_second_lower',dec(zXpp_lo))
    print('zX_prime_abs_upper',dec(zXprime_abs))
    print('phiT_upper',dec(phiT_hi),'phiX_lower',dec(phiX_lo))
    print('FINAL_CURVATURE_UPPER_BOUND',dec(R_hi))
    assert R_hi<0

if __name__=='__main__': main()
