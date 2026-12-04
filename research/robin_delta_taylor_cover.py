from fractions import Fraction
import time, sys, platform
from flint import acb, arb, ctx
from certify_interpolation import (
    B,C,DELTA,DX,GROUND,NODES,ONE,ZERO,box,dec,levy_log,rat,
)
ctx.prec=100
# Reuse the outward full-transfer contour radius from the archived kernel.
TAYLOR_ERROR=dec('1e-6')

def cdf_factor(theta,p,beta,decay):
    log_z,inv_q,inv_q2,n1,y2,y3=levy_log(p,beta,decay)
    n_full=n1*(1+y2/3)*(1-(rat(1,3)+y2)/(1+y2/3)*y3)
    # Both X spectral pole factors are required in the combined X+Z_theta law.
    x_factor=(1+GROUND*inv_q2)*(1+C*inv_q2)*(1+y3)/((1+rat(4,5)*inv_q)*(1+B*inv_q2)*n_full)
    return (theta*log_z).exp()*x_factor

def taylor_cdf_moments(theta,ta,tb):
    t0=dec((ta+tb)/2)
    radius=dec((tb-ta)/(ta+tb))
    time_step=arb(0,radius)
    beta=t0.sqrt()
    u=(DX+theta*DELTA)/(2*beta)
    shift=ZERO.max(2*beta+rat(1,3)-u)
    coeff=[[ZERO]*3 for _ in range(3)]
    errors=[ZERO]*3
    decay=((u+shift)/beta).lower()
    for y,weight in NODES:
        p=acb(u+shift,y)
        h=p*p-u*u
        transfer=cdf_factor(theta,p,beta,decay)
        weight_a=weight*acb(shift**2,2*shift*y).exp()*transfer
        w=abs(time_step*h).upper()
        remainder=w**3*w.exp()/6
        error_a=abs(weight_a)*remainder
        powers=(ONE,h,h*h/2)
        for k in range(3):
            for i,coef in enumerate(powers):
                coeff[k][i]+=(weight_a*coef).real
            errors[k]+=error_a
            weight_a*=h
            error_a*=abs(h)
    monomials=(ONE,time_step,box(ZERO,radius*radius))
    moments=[]
    for row,error in zip(coeff,errors):
        moments.append(sum((c*m for c,m in zip(row,monomials)),ZERO)+arb(0,(error+TAYLOR_ERROR).upper()))
    return moments,t0

def delta_taylor_box(ta,tb):
    mx,t0=taylor_cdf_moments(ZERO,ta,tb)
    mt,_=taylor_cdf_moments(ONE,ta,tb)
    def kappa(m):
        assert m[0]>0
        j1=m[1]/m[0]
        j2=m[2]/m[0]
        return j1*j1-j2
    kx,kt=kappa(mx),kappa(mt)
    assert t0>0 and kx>0 and kt>0
    return (kt-kx)/(t0*t0),kx,kt

def cover(a,b,depth=0):
    value,kx,kt=delta_taylor_box(a,b)
    if value>0:
        return [(a,b,value.lower(),depth)]
    if depth>=24:
        raise RuntimeError(('unresolved',str(a),str(b),str(value),str(kx),str(kt)))
    m=(a+b)/2
    return cover(a,m,depth+1)+cover(m,b,depth+1)

def run():
    start=time.time()
    # Rational initial slabs: relative width below 2.5 percent.
    edges=[Fraction(1,40)]
    x=edges[0]
    while x<Fraction(7,50):
        x=min(Fraction(7,50),x*Fraction(102,100))
        edges.append(x)
    out=[]
    for a,b in zip(edges[:-1],edges[1:]):
        out.extend(cover(a,b))
    min_lower=min(x[2] for x in out)
    assert len(out)==87 and min_lower>dec('1.8')
    print('ROBIN_DELTA_CDF_TAYLOR_COVER: PASS')
    print('domain [0.025,0.14] exact rational endpoints 1/40, 7/50')
    print("quantity Delta(t)=h_X'(t)-h_T'(t)=A_T(t)-A_X(t)")
    print('theta endpoints 0 and 1; CDF power-zero contour moments J0,J1,J2')
    print('TAYLOR_ERROR',TAYLOR_ERROR,'time Taylor order 2, outward remainder order 3')
    print('accepted_boxes',len(out),'unresolved',0,'max_depth',max(x[3] for x in out))
    print('minimum_lower',min_lower)
    print('seconds',round(time.time()-start,3))
    print('runtime',platform.platform(),'Python',sys.version.split()[0],'python-flint',__import__('flint').__version__,'bits',ctx.prec,'nodes',len(NODES),'cpu_count',__import__('os').cpu_count())
    for a,b,lower,depth in out:
        print('BOX',format(float(a),'.10f'),format(float(b),'.10f'),'Delta_lower',lower,'depth',depth)
    print('STATUS: PASS - Delta(t)>1.8 for every t in [0.025,0.14]')
    return out
if __name__=='__main__': run()
