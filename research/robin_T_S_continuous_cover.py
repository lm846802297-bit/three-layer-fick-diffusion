"""Continuous T-component sign certificate using S_T and fourth cumulants."""
from fractions import Fraction as F
from concurrent.futures import ProcessPoolExecutor,as_completed
from mpmath import iv
from pathlib import Path
import robin_threshold_cdf_moment_support as c
import hashlib,json,platform,sys,time,csv,argparse
iv.dps=60

def fbox(a,b=None):
    if b is None:return iv.mpf(a.numerator)/a.denominator
    return iv.mpf([iv.mpf(a.numerator)/a.denominator,iv.mpf(b.numerator)/b.denominator])

def S_and_dSdu(u):
    t=1/(16*u*u)
    J=c.moments_u(1,u)
    if not (J[0]>0): raise ArithmeticError('J0 positivity unresolved')
    m=[v/J[0] for v in J]
    k2=m[2]-m[1]**2
    k3=m[3]-3*m[1]*m[2]+2*m[1]**3
    k4=m[4]-4*m[1]*m[3]-3*m[2]**2+12*m[1]**2*m[2]-6*m[1]**4
    g=c.L1+(u*u+m[1])/t
    if not (k2<0): raise ArithmeticError('kappa_2 negativity unresolved')
    S=-k3/k2*g+k2/t
    St=(t*g*(k3**2-k2*k4-k2*k3)+k2**3)/(t**2*k2**2)
    Su=St*(-1/(8*u**3))
    A=-k2/t**2
    return S,Su,A,g

def make_boxes():
    segments=[(F('0.7404'),F('0.78'),396),(F('0.78'),F('0.96225'),912)]
    jobs=[];i=0
    for left,right,n in segments:
        for j in range(n):
            a=left+(right-left)*j/n;b=left+(right-left)*(j+1)/n
            jobs.append((i,a,b));i+=1
    return jobs

def evaluate(job):
    i,a,b=job;mid=(a+b)/2
    Sm,_,_,_=S_and_dSdu(fbox(mid))
    _,Di,Ai,gi=S_and_dSdu(fbox(a,b))
    M=max(abs(Di.a),abs(Di.b));radius=M*fbox((b-a)/2);upper=Sm.b+radius.b
    return {'index':i,'u_left':str(a),'u_right':str(b),'u_width':str(b-a),
      'S_mid_lower':str(Sm.a),'S_mid_upper':str(Sm.b),'dS_du_lower':str(Di.a),'dS_du_upper':str(Di.b),
      'derivative_abs_upper':str(M.b),'mean_value_radius':str(radius.b),'S_upper':str(upper),
      'A_lower':str(Ai.a),'gap_lower':str(gi.a),'accepted':bool(upper<0 and Ai.a>0)}

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--start',type=int,default=0);parser.add_argument('--count',type=int,default=100);args=parser.parse_args()
    alljobs=make_boxes();jobs=alljobs[args.start:args.start+args.count];t0=time.time();rows=[]
    with ProcessPoolExecutor(max_workers=5) as pool:
        futures=[pool.submit(evaluate,j) for j in jobs]
        for f in as_completed(futures):rows.append(f.result())
    rows.sort(key=lambda r:r['index']);fails=[r for r in rows if not r['accepted']]
    def q(s):return iv.mpf(s)
    maxS=max(q(r['S_upper']).b for r in rows);minmargin=min(-q(r['S_upper']).b for r in rows)
    maxD=max(q(r['derivative_abs_upper']).b for r in rows)
    minA=min(q(r['A_lower']).a for r in rows)
    _,_,_,g_end=S_and_dSdu(fbox(F('0.7404')))
    assert g_end.a>0
    out={'status':'PASS_CHUNK' if not fails else 'FAIL_CHUNK','target_time_domain':['0.0675','0.114'],
      'computed_u_domain':['0.7404','0.96225'],'computed_time_domain':['1000000/14814801','390625/3426201'],
      'total_boxes':1308,'chunk_start':args.start,'chunk_count':len(rows),'accepted_boxes':len(rows)-len(fails),'failed_boxes':len(fails),
      'minimum_certified_margin':str(minmargin),'maximum_S_upper':str(maxS),'maximum_abs_dS_du_bound':str(maxD),
      'minimum_A_lower':str(minA),'endpoint_gap_lower':str(g_end.a),
      'quadrature':{'nodes':len(c.NODES),'step':'1/32','cutoff':8,'raw_moment_outward_radius':'1.3e-10','validity':'u_T<=4'},
      'runtime':{'python':sys.version.split()[0],'platform':platform.platform(),'mpmath':__import__('mpmath').__version__,'interval_digits':iv.dps,'workers':5,'gpu':'not used','wall_seconds':time.time()-t0},
      'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'support_sha256':hashlib.sha256(Path(c.__file__).read_bytes()).hexdigest(),
      'failures':fails,'rows':rows}
    Path(f'robin_T_S_cover_chunk_{args.start:04d}.json').write_text(json.dumps(out,indent=2)+'\n')
    with open(f'robin_T_S_cover_boxes_{args.start:04d}.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0].keys()));w.writeheader();w.writerows(rows)
    print(json.dumps({k:v for k,v in out.items() if k!='rows'},indent=2))
    if fails:raise SystemExit(2)
if __name__=='__main__':main()
