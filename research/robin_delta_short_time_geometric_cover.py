from fractions import Fraction as F
from math import comb, factorial
from mpmath import iv, mp
import time, json, platform, sys, hashlib, argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
iv.dps=60
mp.dps=60
ZERO=iv.mpf(0); ONE=iv.mpf(1)
def rat(x,d=1):
    if isinstance(x,F): return iv.mpf(x.numerator)/x.denominator
    if isinstance(x,int): return iv.mpf(x)/d
    return iv.mpf(str(x))
def dec(s):
    q=F(str(s)); return rat(q.numerator,q.denominator)
def box(a,b=None):
    return iv.mpf(a) if b is None else iv.mpf([a,b])
def gaussian_poly(power,order,parameter):
    coeff={}
    for i in range(power+1):
        for j in range(order+1):
            n=i+order+j+parameter
            if n%2: continue
            k=n//2
            factor=F((-1)**k*factorial(2*k),4**k*factorial(k))
            factor*=comb(power,i)*comb(order,j)*2**(order-j)*(-2)**parameter
            exponent=order-j-i+parameter
            coeff[exponent]=coeff.get(exponent,F(0))+factor
    return [(p,rat(c.numerator,c.denominator)) for p,c in coeff.items() if c]
DELTA=rat(F(2,11)); DX=rat(F(7,22))
L=box('14.2330872273','14.2330872276')
B=box('4.57785945620680872','4.57785945620680874')**2
GROUND=box('5.85153416378','5.85153416390')
STEP=24; CUTOFF=8
POLYS={(m,j,k):gaussian_poly(m,j,k) for m in (1,2) for j in range(4) for k in (0,1)}
NODES=[]
for j in range(STEP*CUTOFF+1):
    y=rat(F(j,STEP)); weight=iv.exp(-y*y)*(1 if j==0 else 2)/(iv.sqrt(iv.pi)*STEP)
    NODES.append((y,weight))
def reflection(length,p,speed,real_decay):
    if not (speed>0) or length*real_decay>32:
        eps=iv.exp(-length*real_decay).b
        return iv.mpc(iv.mpf([-eps,eps]),iv.mpf([-eps,eps]))
    return iv.exp(-length*p/speed)
def levy_log(p,speed,decay):
    h=speed/p; h2=h*h
    w=(1-rat(F(4,5))*h)/(1+rat(F(4,5))*h)
    v=(1-4*h)/(1+4*h)
    e1=reflection(rat(F(5,33)),p,speed,decay)
    e2=reflection(rat(F(16,33)),p,speed,decay)
    e3=reflection(ONE,p,speed,decay)
    x=w*e1; n1=1-rat(F(9,11))*x
    v2=(x-rat(F(9,11)))/n1*e2
    lz=iv.ln(1-rat(F(16,5))*h/(1+4*h))+iv.ln(1+(B-L)*h2/(1+L*h2))
    lz+=iv.ln(1-rat(F(9,11))*x)+iv.ln(1+v2)-iv.ln(1+v*e3)
    return lz,h,h2,n1,v2,v*e3
def cdf_factor(theta,p,speed,decay):
    lz,h,h2,n1,v2,ve3=levy_log(p,speed,decay)
    nfull=n1*(1+v2/3)*(1-(rat(F(1,3))+v2)/(1+v2/3)*ve3)
    xfactor=(1+GROUND*h2)*(1+ve3)/((1+rat(F(4,5))*h)*(1+B*h2)*nfull)
    return iv.exp(theta*lz)*xfactor
def quadrature_error():
    a=rat(F(1,3)); pi=iv.pi
    strip_norm=10**4*12**9*2*iv.exp(a*a+rat(F(9,64)))
    alias=2*strip_norm/(iv.exp(2*pi*a*STEP)-1)
    tail=2*10**4*12**9*iv.exp(-CUTOFF**2+rat(F(3*CUTOFF,4)))/(2*CUTOFF-rat(F(3,4)))
    return alias+tail
ERR=quadrature_error()
assert ERR.b < dec('0.000001').a
TAYLOR_ERROR=dec('1e-6')
def taylor_cdf_moments(theta,ta,tb):
    t0=rat((ta+tb)/2); radius=rat((tb-ta)/(ta+tb))
    time_step=iv.mpf([-radius.b,radius.b]); beta=iv.sqrt(t0)
    u=(DX+theta*DELTA)/(2*beta)
    shift=max(ZERO,2*beta+rat(F(1,3))-u)
    coeff=[[ZERO]*3 for _ in range(3)]; errors=[ZERO]*3
    decay=(u+shift).a/beta.b
    for y,weight in NODES:
        p=iv.mpc(u+shift,y); h=p*p-u*u
        transfer=cdf_factor(theta,p,beta,decay)
        weight_a=weight*iv.exp(shift**2+2*shift*iv.mpc(0,y))*transfer
        w=(abs(time_step*h)).b; remainder=w**3*iv.exp(w)/6
        error_a=abs(weight_a)*remainder; powers=(ONE,h,h*h/2)
        for k in range(3):
            for i,coef in enumerate(powers): coeff[k][i]+=(weight_a*coef).real
            errors[k]+=error_a; weight_a*=h; error_a*=abs(h)
    monomials=(ONE,time_step,iv.mpf([0,(radius*radius).b]))
    moments=[sum((c*m for c,m in zip(row,monomials)),ZERO)
             +iv.mpf([-(error+TAYLOR_ERROR).b,(error+TAYLOR_ERROR).b])
             for row,error in zip(coeff,errors)]
    return moments,t0
def delta_taylor_box(ta,tb):
    mx,t0=taylor_cdf_moments(ZERO,ta,tb); mt,_=taylor_cdf_moments(ONE,ta,tb)
    def kappa(m):
        if not (m[0]>0): raise ArithmeticError('J0 not positive')
        j1=m[1]/m[0]; j2=m[2]/m[0]
        return j1*j1-j2
    kx,kt=kappa(mx),kappa(mt)
    return (kt-kx)/(t0*t0),kx,kt
def cover(a,b,depth=0,max_depth=20):
    value,kx,kt=delta_taylor_box(a,b)
    if value>0: return [(a,b,value.a,depth)]
    if depth>=max_depth: raise RuntimeError(('unresolved',str(a),str(b),str(value)))
    m=(a+b)/2
    return cover(a,m,depth+1,max_depth)+cover(m,b,depth+1,max_depth)
def one_panel(item):
    i,lo,hi=item; boxes=cover(lo,hi)
    return {'i':i,'boxes':[(str(x[0]),str(x[1]),str(mp.mpf(x[2].a)),x[3]) for x in boxes],
      'min_lower':str(min(mp.mpf(x[2].a) for x in boxes)),'max_depth':max(x[3] for x in boxes)}
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--workers',type=int,default=5)
    parser.add_argument('--start',type=int,default=0)
    parser.add_argument('--count',type=int,default=1000)
    parser.add_argument('--left',default='1/10000')
    parser.add_argument('--right',default='3/2000')
    parser.add_argument('--ratio',default='101/100')
    parser.add_argument('--outprefix',default='/mnt/data/robin_delta_middle/delta_short')
    args=parser.parse_args(); start=time.time()
    a,b=F(args.left),F(args.right); ratio=F(args.ratio); edges=[a]; x=a
    while x<b:
        x=min(b,x*ratio); edges.append(x)
    jobs=[(i,lo,hi) for i,(lo,hi) in enumerate(zip(edges[:-1],edges[1:])) if args.start<=i<args.start+args.count]
    results=[]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        futures=[pool.submit(one_panel,j) for j in jobs]
        for future in as_completed(futures): results.append(future.result())
    results.sort(key=lambda x:x['i']); out=[item for result in results for item in result['boxes']]
    from decimal import Decimal
    min_lower=min(Decimal(x[2]) for x in out)
    result={'status':'PASS' if min_lower>0 else 'FAIL','domain':[str(a),str(b)],
      'ratio':str(ratio),'initial_panels':len(jobs),'accepted_boxes':len(out),'unresolved':0,
      'minimum_delta_lower':str(min_lower),'maximum_depth':max(x[3] for x in out),
      'panels':[{'a':x[0],'b':x[1],'lower':x[2],'depth':x[3]} for x in out],
      'quadrature':{'step':'1/24','cutoff':8,'nodes':len(NODES),'alias_tail_bound':str(ERR),'Taylor_extra_radius':'1e-6'},
      'runtime':{'python':sys.version.split()[0],'platform':platform.platform(),'mpmath':__import__('mpmath').__version__,
        'iv_digits':iv.dps,'workers':args.workers,'wall_seconds':time.time()-start,'gpu':'not used'},
      'source_sha256':hashlib.sha256(open(__file__,'rb').read()).hexdigest()}
    print(json.dumps({k:v for k,v in result.items() if k!='panels'},indent=2),flush=True)
    outpath=f'{args.outprefix}_geometric_{args.start:03d}.json'
    with open(outpath,'w') as f: json.dump(result,f,indent=2)
    with open(outpath.replace('.json','.csv'),'w') as f:
      f.write('a,b,delta_lower,depth\n')
      for x in out: f.write(f'{x[0]},{x[1]},{x[2]},{x[3]}\n')
if __name__=='__main__': main()
