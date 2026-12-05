from fractions import Fraction as F
from concurrent.futures import ProcessPoolExecutor,as_completed
import argparse,json,platform,sys,time
from pathlib import Path
from mpmath import iv
import robin_threshold_cdf_moment_support as c
iv.dps=60
BETA=F(1,16)
def fbox(x,y=None):
    if y is None:return iv.mpf(x.numerator)/x.denominator
    return iv.mpf([iv.mpf(x.numerator)/x.denominator,iv.mpf(y.numerator)/y.denominator])
def jets(t):
    u=iv.sqrt(fbox(BETA)/t);J=c.moments_u(1,u)
    if not (J[0]>0):raise ArithmeticError('J0 not positive')
    m=[v/J[0] for v in J]
    k2=m[2]-m[1]**2;k3=m[3]-3*m[1]*m[2]+2*m[1]**3
    k4=m[4]-4*m[1]*m[3]-3*m[2]**2+12*m[1]**2*m[2]-6*m[1]**4
    g=c.L1+(u*u+m[1])/t;A=-k2/t**2;H=k3/t**3;H3=k4/t**4
    Xi=A*A-g*H;Xip=-A*H-g*H3
    return A,H,H3,g,Xi,Xip
def job(item):
    i,a,b=item;mid=(a+b)/2;half=(b-a)/2
    M=jets(fbox(mid));I=jets(fbox(a,b))
    H2_mid=M[1];H3_int=I[2]
    MH=max(abs(H3_int.a),abs(H3_int.b));H2_lower=H2_mid.a-MH*fbox(half)
    Xi_mid=M[4];Xi_prime=I[5]
    MX=max(abs(Xi_prime.a),abs(Xi_prime.b));Xi_lower=Xi_mid.a-MX*fbox(half)
    return {'i':i,'a':str(a),'b':str(b),'H2_mid':str(H2_mid),
      'H3_interval':str(H3_int),'H2_derivative_abs_upper':str(MH),
      'H2_lower':str(H2_lower),'Xi_mid':str(Xi_mid),
      'Xi_prime_interval':str(Xi_prime),'Xi_derivative_abs_upper':str(MX),
      'Xi_lower':str(Xi_lower),'pass':H2_lower>0 and Xi_lower>0}
def run(start,count,total,workers):
    lo=F(7,100);hi=F(114,1000);jobs=[]
    for i in range(start,min(start+count,total)):
        a=lo+(hi-lo)*i/total;b=lo+(hi-lo)*(i+1)/total;jobs.append((i,a,b))
    t0=time.time();rows=[]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        fs=[pool.submit(job,x) for x in jobs]
        for f in as_completed(fs):rows.append(f.result())
    rows.sort(key=lambda x:x['i'])
    def lower(s):return float(s.split(',')[0].lstrip('['))
    def upper(s):return float(s.split(',')[1].rstrip(']'))
    out={'status':'PASS_CHUNK' if all(x['pass'] for x in rows) else 'UNRESOLVED_CHUNK',
      'domain':['0.07','0.114'],'total_panels':total,'chunk_start':start,
      'chunk_count':len(rows),'accepted':sum(x['pass'] for x in rows),
      'failed':[x['i'] for x in rows if not x['pass']],
      'minimum_H2_lower':min(lower(x['H2_lower']) for x in rows),
      'minimum_Xi_lower':min(lower(x['Xi_lower']) for x in rows),
      'maximum_H2_derivative_abs':max(upper(x['H2_derivative_abs_upper']) for x in rows),
      'maximum_Xi_derivative_abs':max(upper(x['Xi_derivative_abs_upper']) for x in rows),
      'runtime':{'python':sys.version.split()[0],'platform':platform.platform(),
        'mpmath':__import__('mpmath').__version__,'iv_digits':iv.dps,'workers':workers,
        'gpu':'not used','wall_seconds':time.time()-t0},'rows':rows}
    Path(f'tshape_chunk_{start:04d}.json').write_text(json.dumps(out,indent=2)+'\n')
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--start',type=int,default=0)
    p.add_argument('--count',type=int,default=100);p.add_argument('--total',type=int,default=440)
    p.add_argument('--workers',type=int,default=5);a=p.parse_args()
    o=run(a.start,a.count,a.total,a.workers)
    print(json.dumps({k:v for k,v in o.items() if k!='rows'},indent=2))
    if o['status']!='PASS_CHUNK':raise SystemExit(2)
