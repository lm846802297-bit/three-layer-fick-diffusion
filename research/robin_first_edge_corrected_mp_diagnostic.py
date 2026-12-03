from mpmath import mp
from scipy.optimize import brentq
from math import comb, factorial
from fractions import Fraction
import platform, sys, time
mp.dps = 70

DX=mp.mpf(7)/22
DELTA=mp.mpf(2)/11
L=mp.mpf('14.2330872273')
B=mp.mpf('4.57785945620680873')**2
C=mp.mpf('15.80112306464483283')
GROUND=mp.mpf('5.85153416384')
K=mp.mpf('10.173970188204540885')
R2=K*K
EDGE_RATE=R2-C
STEP=mp.mpf(1)/24
CUTOFF=8
NODES=[]
for j in range(24*CUTOFF+1):
    y=mp.mpf(j)/24
    w=mp.exp(-y*y)*(1 if j==0 else 2)/(mp.sqrt(mp.pi)*24)
    NODES.append((y,w))

def gaussian_poly(power, order, parameter):
    coeff={}
    for i in range(power+1):
        for j in range(order+1):
            n=i+order+j+parameter
            if n%2: continue
            k=n//2
            fac=Fraction((-1)**k*factorial(2*k),4**k*factorial(k))
            fac*=comb(power,i)*comb(order,j)*2**(order-j)*(-2)**parameter
            exp=order-j-i+parameter
            coeff[exp]=coeff.get(exp,Fraction(0))+fac
    return [(p,mp.mpf(c.numerator)/c.denominator) for p,c in coeff.items() if c]

def poly(power, order, parameter, u):
    return sum(v*u**p for p,v in gaussian_poly(power,order,parameter))

def levy_log(p,speed,decay):
    h=speed/p; h2=h*h
    w=(1-mp.mpf(4)/5*h)/(1+mp.mpf(4)/5*h)
    v=(1-4*h)/(1+4*h)
    if mp.mpf(5)/33*decay>32: e1=mp.mpc(0)
    else: e1=mp.exp(-mp.mpf(5)/33*p/speed)
    if mp.mpf(16)/33*decay>32: e2=mp.mpc(0)
    else: e2=mp.exp(-mp.mpf(16)/33*p/speed)
    if decay>32: e3=mp.mpc(0)
    else: e3=mp.exp(-p/speed)
    x=w*e1
    n1=1-mp.mpf(9)/11*x
    v2=(x-mp.mpf(9)/11)/n1*e2
    lz=mp.log1p(-mp.mpf(16)/5*h/(1+4*h))+mp.log1p((B-L)*h2/(1+L*h2))
    lz+=mp.log1p(-mp.mpf(9)/11*x)+mp.log1p(v2)-mp.log1p(v*e3)
    return lz,h,h2,n1,v2,v*e3

def cdf_factor(theta,p,beta,decay):
    lz,h,h2,n1,v2,ve3=levy_log(p,beta,decay)
    nfull=n1*(1+v2/3)*(1-(mp.mpf(1)/3+v2)/(1+v2/3)*ve3)
    xf=(1+GROUND*h2)*(1+ve3)/((1+mp.mpf(4)/5*h)*(1+B*h2)*nfull)
    return mp.exp(theta*lz)*xf,lz

def moments(theta,u,parameter=False):
    beta=(DX+theta*DELTA)/(2*u)
    t=beta**2
    decay=u/beta
    a=[poly(0,k,0,u) for k in range(4)]
    b=[mp.mpf(0)]*4
    da=[mp.mpf(0)]*3; db=[mp.mpf(0)]*3
    for y,weight in NODES:
        p=mp.mpc(u,y)
        centered=mp.mpc(-y*y,2*u*y)
        factor,lz=cdf_factor(theta,p,beta,decay)
        denominator=p*p+R2*t
        one_minus=EDGE_RATE*t/denominator
        ia=weight*(factor-1)
        ib=weight*factor*one_minus
        if parameter:
            score=lz-DELTA*mp.mpc(0,y)/beta
            ida=weight*factor*score
            idb=ib*score
        for k in range(4):
            a[k]+=mp.re(ia); b[k]+=mp.re(ib)
            ia*=centered; ib*=centered
            if parameter and k<3:
                da[k]+=mp.re(ida); db[k]+=mp.re(idb)
                ida*=centered; idb*=centered
    return a,b,da,db

def normalized(theta,u,parameter=False):
    a,b,da,db=moments(theta,u,parameter)
    j=[x/a[0] for x in a]; m=[x/a[0] for x in b]
    first=m[1]-j[1]*m[0]
    second=m[2]-2*j[1]*first-j[2]*m[0]
    third=m[3]-3*j[1]*second-3*j[2]*first-j[3]*m[0]
    if not parameter: return second,third
    jd=[(da[k]-j[k]*da[0])/a[0] for k in range(3)]
    md=[(db[k]-m[k]*da[0])/a[0] for k in range(3)]
    fd=md[1]-jd[1]*m[0]-j[1]*md[0]
    sd=md[2]-2*(jd[1]*first+j[1]*fd)-jd[2]*m[0]-j[2]*md[0]
    return second,third,sd

def taylor_S(theta,t):
    beta=mp.sqrt(t)
    u=(DX+theta*DELTA)/(2*beta)
    shift=max(mp.mpf(0),2*beta+mp.mpf(1)/3-u)
    decay=(u+shift)/beta
    aa=[mp.mpf(0)]*3; bb=[mp.mpf(0)]*3
    for y,w in NODES:
        p=mp.mpc(u+shift,y)
        factor,lz=cdf_factor(theta,p,beta,decay)
        wa=w*mp.exp(shift**2+2*shift*1j*y)*factor
        one_minus=EDGE_RATE*t/(p*p+R2*t)
        wb=wa*one_minus
        h=p*p-u*u
        for k in range(3):
            aa[k]+=mp.re(wa); bb[k]+=mp.re(wb)
            wa*=h; wb*=h
    return bb[2]/aa[0]-bb[0]*aa[2]/aa[0]**2-2*aa[1]*(aa[0]*bb[1]-aa[1]*bb[0])/aa[0]**3, shift

if __name__=='__main__':
    for theta, bracket in [(mp.mpf(0),['.010687','.010689']),(mp.mpf(1),['.017690','.017692'])]:
        print('THETA',theta)
        for ts in bracket:
            t=mp.mpf(ts)
            u=(DX+theta*DELTA)/(2*mp.sqrt(t))
            st=time.time()
            vals=normalized(theta,u,True)
            print('t',ts,'u',mp.nstr(u,20),'S=-Q',mp.nstr(vals[0],30),'dlogtS',mp.nstr(vals[1],30),'dthetaS',mp.nstr(vals[2],30),'seconds',time.time()-st)
    print('R2',mp.nstr(R2,30),'EDGE_RATE',mp.nstr(EDGE_RATE,30))
    print('runtime',sys.version.split()[0],platform.platform())
    print('PARAMETER_GRID_DIAGNOSTIC corrected transfer')
    roots=[]
    for i in range(21):
        th=mp.mpf(i)/20
        guess=mp.mpf('.010687')+th*mp.mpf('.007004')
        def qfun(tt):
            uu=(DX+th*DELTA)/(2*mp.sqrt(tt))
            return normalized(th,uu,True)[0]
        root=mp.mpf(str(brentq(lambda z: float(qfun(mp.mpf(str(z)))),float(guess-mp.mpf('.0003')),float(guess+mp.mpf('.0003')),xtol=1e-14)))
        uu=(DX+th*DELTA)/(2*mp.sqrt(root))
        q,qt,qth=normalized(th,uu,True)
        roots.append((th,root,qt,qth))
        print(mp.nstr(th,4),mp.nstr(root,18),mp.nstr(qt,12),mp.nstr(qth,12))
    print('root range',mp.nstr(min(x[1] for x in roots),18),mp.nstr(max(x[1] for x in roots),18))
    print('min dlogtS',mp.nstr(min(x[2] for x in roots),18))
    print('max dthetaS',mp.nstr(max(x[3] for x in roots),18))
    print('MOMENTS_VS_TAYLOR_SIGN_CONVENTION')
    for th,tt in [(mp.mpf(0),mp.mpf('.03')),(mp.mpf(1),mp.mpf('.03')),(mp.mpf(1),mp.mpf('.14'))]:
        uu=(DX+th*DELTA)/(2*mp.sqrt(tt))
        sm=normalized(th,uu,False)[0]
        st,sh=taylor_S(th,tt)
        print('theta',th,'t',tt,'shift',mp.nstr(sh,12),'moments',mp.nstr(sm,22),'taylor',mp.nstr(st,22),'diff',mp.nstr(sm-st,8))
