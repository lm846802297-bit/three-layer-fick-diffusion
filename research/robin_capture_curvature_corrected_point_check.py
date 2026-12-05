from fractions import Fraction
import platform, sys, time
import mpmath as mp
from mpmath import iv
mp.mp.dps=60
iv.dps=60
def rat(n,d=1):
    if isinstance(n,Fraction): return iv.mpf(n.numerator)/n.denominator
    return iv.mpf(n)/d
def dec(s):
    q=Fraction(str(s)); return rat(q.numerator,q.denominator)
def box(a,b): return iv.mpf([a,b])
ZERO,ONE=rat(0),rat(1)
DX,DELTA=rat(7,22),rat(2,11)
L=box('14.2330872273','14.2330872276')
B=box('4.57785945620680872','4.57785945620680874')**2
C=box('15.80112306464483282','15.80112306464483284')
GROUND=box('5.85153416378','5.85153416390')
ALEFT=box('14.2330872273413945531881','14.2330872274923016092321')
BRIGHT=box('20.9567972007197597184400','20.9567972009028740966884')
ALPHA=C-ALEFT
BETA=BRIGHT-C
STEP,CUTOFF=32,8
ERR=box('-1.3e-10','1.3e-10')
POLYS={0:[(0,ONE)],1:[(0,rat(-1,2))],2:[(0,rat(3,4)),(2,rat(-2))],3:[(0,rat(-15,8)),(2,rat(9))],4:[(0,rat(105,16)),(2,rat(-45)),(4,rat(12))]}
NODES=[]
for j in range(STEP*CUTOFF+1):
    y=rat(j,STEP)
    w=iv.exp(-y*y)*(1 if j==0 else 2)/(iv.sqrt(iv.pi)*STEP)
    NODES.append((y,w))
def polynomial(k,u): return sum((c*u**p for p,c in POLYS[k]),ZERO)
def reflection(length,p,speed,decay):
    if not speed>0 or length*decay>32:
        eps=iv.exp(-length*decay).b
        return iv.mpc(box(-eps,eps),box(-eps,eps))
    return iv.exp(-length*p/speed)
def levy_log(p,speed,decay):
    h=speed/p; h2=h*h
    w=(1-rat(4,5)*h)/(1+rat(4,5)*h)
    v=(1-4*h)/(1+4*h)
    e1=reflection(rat(5,33),p,speed,decay)
    e2=reflection(rat(16,33),p,speed,decay)
    e3=reflection(ONE,p,speed,decay)
    x=w*e1; n1=1-rat(9,11)*x; v2=(x-rat(9,11))/n1*e2
    lz=iv.log(1-rat(16,5)*h/(1+4*h))+iv.log(1+(B-L)*h2/(1+L*h2))
    lz+=iv.log(1-rat(9,11)*x)+iv.log(1+v2)-iv.log(1-v*e3)
    return lz,h,h2,n1,v2,v*e3
def cdf_factor(theta,p,speed,decay):
    lz,invq,invq2,n1,v2,ve3=levy_log(p,speed,decay)
    nfull=n1*(1+v2/3)*(1-(rat(1,3)+v2)/(1+v2/3)*ve3)
    # Correct CDF-normalized optical transfer: no extra (1+c*h^2) factor.
    xfactor=(1+GROUND*invq2)*(1+ve3)/((1+rat(4,5)*invq)*(1+B*invq2)*nfull)
    return iv.exp(theta*lz)*xfactor
def moments(theta,t):
    d=DX+theta*DELTA; u=d/(2*iv.sqrt(t)); speed=iv.sqrt(t)
    decay=u.a/speed.b
    J=[polynomial(k,u) for k in range(5)]
    for y,weight in NODES:
        p=iv.mpc(u,y); transfer=cdf_factor(theta,p,speed,decay)
        inc=weight*(transfer-1); H=iv.mpc(-y*y,2*u*y)
        for k in range(5):
            J[k]+=inc.real; inc*=H
    return [v+ERR for v in J],u
def jets(theta,t):
    J,u=moments(theta,t); m=[x/J[0] for x in J]
    k1=m[1]; k2=m[2]-m[1]**2
    k3=m[3]-3*m[1]*m[2]+2*m[1]**3
    h=C+(u*u+k1)/t
    hp=k2/t**2
    hpp=k3/t**3
    return h,hp,hpp
def curvature(t):
    hx,hxp,hxpp=jets(0,t); ht,htp,htpp=jets(1,t)
    gap=ht-ALPHA; Delta=hxp-htp
    R=htpp/gap-(htp/gap)**2-hxpp/(hx+BETA)+(hxp/(hx+BETA))**2
    return Delta,R,R-Delta,gap
def threshold_gap(t):
    return jets(1,dec(str(t)))[0]-ALPHA
def main():
    print('runtime',platform.platform(),'python',sys.version.split()[0],'mpmath',mp.__version__,'iv_digits',iv.dps,'nodes',len(NODES))
    lo,hi=0.11,0.12
    gl,gh=threshold_gap(lo),threshold_gap(hi)
    assert gl.a>0 and gh.b<0
    for _ in range(32):
        mid=(lo+hi)/2; gm=threshold_gap(mid)
        if gm.a>0: lo=mid
        elif gm.b<0: hi=mid
        else:
            lo=mid-1e-8; hi=mid+1e-8
            break
    print('t_star_bracket',format(lo,'.12f'),format(hi,'.12f'))
    print('left_gap',threshold_gap(lo)); print('right_gap',threshold_gap(hi))
    times=['.025','.03','.04','.05','.06','.07','.08','.09','.095','.10','.102','.103','.104']
    for ts in times:
        Delta,R,Curv,gap=curvature(dec(ts))
        assert R.b<0 and Curv.b<0,(ts,R,Curv)
        print('POINT',ts,'Delta_lower',Delta.a,'R_upper',R.b,'log_curvature_upper',Curv.b,'threshold_gap_lower',gap.a)
    print('PASS_POINT_CHECKS',len(times),'/',len(times))
if __name__=='__main__': main()
