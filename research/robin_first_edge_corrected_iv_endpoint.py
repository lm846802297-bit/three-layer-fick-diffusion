from mpmath import iv
from fractions import Fraction
from math import comb,factorial
iv.dps=45

def I(x): return iv.mpf(str(x))
def rat(n,d=1): return iv.mpf(n)/d
def seg(a,b): return iv.mpf([str(a),str(b)])
ZERO,ONE=I(0),I(1)
DELTA,DX=rat(2,11),rat(7,22)
L=seg('14.2330872273','14.2330872276')
B=seg('4.57785945620680872','4.57785945620680874')**2
C=seg('15.80112306464483282','15.80112306464483284')
GROUND=seg('5.85153416378','5.85153416390')
K=seg('10.17397018820454088','10.17397018820454089')
R2=K*K
EDGE_RATE=R2-C
STEP=32; CUTOFF=8
NODES=[]
for j in range(STEP*CUTOFF+1):
    y=rat(j,STEP)
    w=iv.exp(-y*y)*(1 if j==0 else 2)/(iv.sqrt(iv.pi)*STEP)
    NODES.append((y,w))

def gaussian_poly(power,order,parameter):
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
    return [(p,rat(c.numerator,c.denominator)) for p,c in coeff.items() if c]
MOMENTS=[gaussian_poly(0,k,0) for k in range(4)]
def reflection(length,p,speed,real_decay):
    if not speed>0 or length*real_decay>32:
        eps=iv.exp(-length*real_decay).b
        return iv.mpc(iv.mpf([-eps,eps]),iv.mpf([-eps,eps]))
    return iv.exp(-length*p/speed)
def levy_log(p,speed,decay):
    h=speed/p; h2=h*h
    w=(1-rat(4,5)*h)/(1+rat(4,5)*h)
    v=(1-4*h)/(1+4*h)
    e1=reflection(rat(5,33),p,speed,decay)
    e2=reflection(rat(16,33),p,speed,decay)
    e3=reflection(ONE,p,speed,decay)
    x=w*e1
    n1=1-rat(9,11)*x
    v2=(x-rat(9,11))/n1*e2
    lz=iv.log(1-rat(16,5)*h/(1+4*h))+iv.log(1+(B-L)*h2/(1+L*h2))
    lz+=iv.log(1-rat(9,11)*x)+iv.log(1+v2)-iv.log(1+v*e3)
    return lz,h,h2,n1,v2,v*e3
def cdf_factor(theta,p,beta,decay):
    lz,h,h2,n1,v2,ve3=levy_log(p,beta,decay)
    nfull=n1*(1+v2/3)*(1-(rat(1,3)+v2)/(1+v2/3)*ve3)
    xf=(1+GROUND*h2)*(1+ve3)/((1+rat(4,5)*h)*(1+B*h2)*nfull)
    return iv.exp(theta*lz)*xf,lz
def moments(theta,u,parameter=False):
    beta=(DX+theta*DELTA)/(2*u); t=beta**2
    decay=iv.mpf([u.a.a/beta.b.b,u.a.a/beta.b.b])
    a=[sum((v*u**k for k,v in coefs),ZERO) for coefs in MOMENTS]
    b=[ZERO]*4; da=[ZERO]*3; db=[ZERO]*3
    for y,weight in NODES:
        p=iv.mpc(u,y)
        centered=iv.mpc(-y*y,2*u*y)
        factor,lz=cdf_factor(theta,p,beta,decay)
        denominator=p*p+R2*t
        one_minus=EDGE_RATE*t/denominator
        ia=weight*(factor-1); ib=weight*factor*one_minus
        if parameter:
            score=lz-DELTA*iv.mpc(0,y)/beta
            ida=weight*factor*score; idb=ib*score
        for k in range(4):
            a[k]+=ia.real; b[k]+=ib.real
            ia*=centered; ib*=centered
            if parameter and k<3:
                da[k]+=ida.real; db[k]+=idb.real
                ida*=centered; idb*=centered
    ERR=iv.mpf(['-0.0000000000002','0.0000000000002'])
    return tuple([v+ERR for v in seq] for seq in (a,b,da,db))
def normalized(theta,u,parameter=False):
    a,b,da,db=moments(theta,u,parameter)
    if not a[0]>0: return None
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

if __name__=='__main__':
  for theta,t in [(I(0),I('.010687')),(I(0),I('.010689')),(I(1),I('.017690')),(I(1),I('.017692'))]:
    u=(DX+theta*DELTA)/(2*iv.sqrt(t))
    val=normalized(theta,u,True)
    print('theta,t',theta,t,'u',u)
    print('S=-Q',val[0],'dlogtS',val[1],'dthetaS',val[2])
