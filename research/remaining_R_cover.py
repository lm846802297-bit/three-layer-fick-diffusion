from fractions import Fraction as F
from concurrent.futures import ProcessPoolExecutor,as_completed
import argparse,json,platform,sys,time,math
from pathlib import Path
from mpmath import iv
import robin_threshold_cdf_moment_support as c
iv.dps=60
BETA_T=F(1,16); BETA_X=F(49,1936); LAMBDAS={1:c.L1,0:c.R1}
def fbox(x,y=None):
    if y is None:return iv.mpf(x.numerator)/x.denominator
    return iv.mpf([iv.mpf(x.numerator)/x.denominator,iv.mpf(y.numerator)/y.denominator])
def calc(theta,t):
    beta=fbox(BETA_T if theta==1 else BETA_X);u=iv.sqrt(beta/t);J=c.moments_u(theta,u)
    if not (J[0]>0):raise ArithmeticError('J0 not positive')
    m=[v/J[0] for v in J]
    k2=m[2]-m[1]**2;k3=m[3]-3*m[1]*m[2]+2*m[1]**3
    k4=m[4]-4*m[1]*m[3]-3*m[2]**2+12*m[1]**2*m[2]-6*m[1]**4
    g=LAMBDAS[theta]+(u*u+m[1])/t
    if not (g>0):raise ArithmeticError(f'gap not positive: {g}')
    hp=k2/t**2;hpp=k3/t**3;hppp=k4/t**4
    phi=hpp/g-(hp/g)**2
    phip=hppp/g-3*hp*hpp/g**2+2*hp**3/g**3
    return phi,phip,g
def box_job(item):
    i,a,b=item;mid=(a+b)/2;I=fbox(a,b)
    M=calc(1,fbox(mid));X=calc(0,fbox(mid));MI=calc(1,I);XI=calc(0,I)
    Rmid=M[0]-X[0];Rp=MI[1]-XI[1]
    D=max(abs(Rp.a),abs(Rp.b));rad=D*fbox((b-a)/2);upper=Rmid.b+rad.b
    return {'i':i,'a':str(a),'b':str(b),'Rmid':str(Rmid),'Rprime':str(Rp),
      'derivative_abs_upper':str(D),'radius':str(rad.b),'R_upper':str(upper),
      'margin':str(-upper),'pass':upper<0}
def build():
    seg=[(F(1,256),F(1,100),F(1,100000)),(F(1,100),F(7,100),F(1,10000))]
    rows=[];idx=0
    for lo,hi,step in seg:
        n=math.ceil((hi-lo)/step)
        for j in range(n):
            a=lo+(hi-lo)*j/n;b=lo+(hi-lo)*(j+1)/n
            rows.append((idx,a,b));idx+=1
    return rows,seg
def run(start,count,workers):
    alljobs,seg=build();jobs=alljobs[start:min(start+count,len(alljobs))]
    t0=time.time();rows=[]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        fs=[pool.submit(box_job,x) for x in jobs]
        for f in as_completed(fs):rows.append(f.result())
    rows.sort(key=lambda x:x['i'])
    def lo(s):return float(s.split(',')[0].lstrip('['))
    def hi(s):return float(s.split(',')[1].rstrip(']'))
    out={'status':'PASS_CHUNK' if all(x['pass'] for x in rows) else 'UNRESOLVED_CHUNK',
      'domain':['1/256','0.07'],'total_panels':len(alljobs),'chunk_start':start,
      'chunk_count':len(rows),'accepted':sum(x['pass'] for x in rows),
      'failed':[x['i'] for x in rows if not x['pass']],
      'minimum_margin':min(lo(x['margin']) for x in rows),
      'maximum_R_upper':max(hi(x['R_upper']) for x in rows),
      'maximum_abs_Rprime':max(max(abs(lo(x['Rprime'])),abs(hi(x['Rprime']))) for x in rows),
      'runtime':{'python':sys.version.split()[0],'platform':platform.platform(),
        'mpmath':__import__('mpmath').__version__,'iv_digits':iv.dps,'workers':workers,
        'gpu':'not used','wall_seconds':time.time()-t0},
      'segments':[[str(a),str(b),str(s)] for a,b,s in seg],'rows':rows}
    Path(f'rcover_chunk_{start:04d}.json').write_text(json.dumps(out,indent=2)+'\n')
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--start',type=int,required=True)
    p.add_argument('--count',type=int,default=100);p.add_argument('--workers',type=int,default=5)
    a=p.parse_args();o=run(a.start,a.count,a.workers)
    print(json.dumps({k:v for k,v in o.items() if k!='rows'},indent=2))
    if o['status']!='PASS_CHUNK':raise SystemExit(2)
