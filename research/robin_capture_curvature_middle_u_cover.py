"""Continuous u_T-coordinate mean-value cover with the corrected CDF transfer."""
from fractions import Fraction as F
from concurrent.futures import ProcessPoolExecutor,as_completed
from mpmath import iv
from pathlib import Path
import robin_threshold_cdf_moment_support as c
import hashlib,json,platform,sys,time,csv,argparse
iv.dps=60
RAT_7_11=iv.mpf(7)/11
U_LO=F(143,140)
U_HI=F(4)
def fbox(a,b=None):
    if b is None:return iv.mpf(a.numerator)/a.denominator
    return iv.mpf([iv.mpf(a.numerator)/a.denominator,iv.mpf(b.numerator)/b.denominator])
def component(theta,u,lam):
    d=c.DX+theta*c.DELTA; beta=d*d/4; t=1/(16*u*u)
    ut=u if theta==1 else RAT_7_11*u
    J=c.moments_u(theta,ut)
    if not (J[0]>0):raise ArithmeticError('J0 positivity unresolved')
    m=[v/J[0] for v in J]
    k2=m[2]-m[1]**2;k3=m[3]-3*m[1]*m[2]+2*m[1]**3
    k4=m[4]-4*m[1]*m[3]-3*m[2]**2+12*m[1]**2*m[2]-6*m[1]**4
    a=m[1]+iv.mpf('0.5');b=k2+2*ut*ut-iv.mpf('0.5')
    cc=k3-6*ut*ut+1;dd=k4+24*ut*ut-3
    z=-t/(2*beta)+lam*t*t/beta+t*a/beta
    zp=-1/(2*beta)+2*lam*t/beta+(2*a+b)/beta
    zpp=2*lam/beta+(2*a+4*b+cc)/(beta*t)
    zppp=(6*b+6*cc+dd)/(beta*t*t)
    if not (1+z>0):raise ArithmeticError(f'1+z positivity unresolved theta={theta}: {1+z}')
    phi=zpp/(1+z)-(zp/(1+z))**2
    phit=zppp/(1+z)-3*zp*zpp/(1+z)**2+2*zp**3/(1+z)**3
    return phi,phit
def R_and_dRdu(u):
    pT,dT=component(1,u,c.L1);pX,dX=component(0,u,c.R1)
    return pT-pX,(dT-dX)*(-1/(8*u**3))
def make_boxes():
    segments=[(U_LO,F('1.1'),78),(F('1.1'),F('1.5'),200),(F('1.5'),F('2.0'),250),(F('2.0'),F('2.5'),100),(F('2.5'),U_HI,150)]
    jobs=[];idx=0
    for left,right,n in segments:
        for j in range(n):
            a=left+(right-left)*j/n;b=left+(right-left)*(j+1)/n
            jobs.append((idx,a,b));idx+=1
    return jobs,segments
def evaluate(job):
    i,a,b=job;um=(a+b)/2
    Rm,_=R_and_dRdu(fbox(um));_,Di=R_and_dRdu(fbox(a,b))
    M=max(abs(Di.a),abs(Di.b));radius=M*fbox((b-a)/2);upper=Rm.b+radius.b
    return {'index':i,'u_left':str(a),'u_right':str(b),'u_width':str(b-a),'R_mid_lower':str(Rm.a),'R_mid_upper':str(Rm.b),'dR_du_lower':str(Di.a),'dR_du_upper':str(Di.b),'derivative_abs_upper':str(M.b),'mean_value_radius':str(radius.b),'R_upper':str(upper),'accepted':bool(upper<0)}
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--start',type=int,default=0);parser.add_argument('--count',type=int,default=200);args=parser.parse_args()
    all_jobs,segments=make_boxes();jobs=all_jobs[args.start:args.start+args.count];t0=time.time();rows=[]
    with ProcessPoolExecutor(max_workers=5) as pool:
        fs=[pool.submit(evaluate,j) for j in jobs]
        for f in as_completed(fs):rows.append(f.result())
    rows.sort(key=lambda x:x['index']);failed=[r for r in rows if not r['accepted']]
    def q(s):return iv.mpf(s)
    max_upper=max(q(r['R_upper']).b for r in rows);min_margin=min(-q(r['R_upper']).b for r in rows)
    max_der=max(q(r['derivative_abs_upper']).b for r in rows);min_mid=min(q(r['R_mid_lower']).a for r in rows)
    out={'status':'PASS_CORRECTED_CDF_U_DOMAIN_CURVATURE_COVER' if not failed else 'UNRESOLVED_CORRECTED_CDF_U_DOMAIN_CURVATURE_COVER',
      'time_domain':['1/256','1225/20449'],'u_T_domain':[str(U_LO),str(U_HI)],'u_X_relation':'u_X=(7/11)u_T','u_X_lower_exact':'13/20',
      'total_boxes':len(all_jobs),'chunk_start':args.start,'chunk_count':len(rows),'accepted_boxes':len(rows)-len(failed),'failed_boxes':[r['index'] for r in failed],
      'minimum_certified_margin':str(min_margin),'maximum_R_upper':str(max_upper),'maximum_abs_dR_du_bound':str(max_der),'minimum_midpoint_R_lower':str(min_mid),
      'partition':[{'interval':[str(a),str(b)],'boxes':n,'width':str((b-a)/n)} for a,b,n in segments],
      'quadrature':{'nodes':len(c.NODES),'step':'1/32','cutoff':8,'raw_moment_outward_radius':'1.3e-10','validity':'13/20<=u_X<=u_T<=4'},
      'runtime':{'environment':'ChatGPT Linux container','python':sys.version.split()[0],'platform':platform.platform(),'mpmath':__import__('mpmath').__version__,'interval_digits':iv.dps,'workers':5,'cpu':next((x.split(':',1)[1].strip() for x in open('/proc/cpuinfo') if x.startswith('model name')),'unknown'),'gpu':'not used','wall_seconds':time.time()-t0},
      'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'support_sha256':hashlib.sha256(Path(c.__file__).read_bytes()).hexdigest(),'rows':rows}
    Path(f'corrected_middle_u_cover_chunk_{args.start:04d}.json').write_text(json.dumps(out,indent=2)+'\n')
    with open(f'corrected_middle_u_cover_boxes_{args.start:04d}.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0].keys()));w.writeheader();w.writerows(rows)
    out['output_sha256']=hashlib.sha256(Path(f'corrected_middle_u_cover_chunk_{args.start:04d}.json').read_bytes()).hexdigest()
    out['boxes_csv_sha256']=hashlib.sha256(Path(f'corrected_middle_u_cover_boxes_{args.start:04d}.csv').read_bytes()).hexdigest()
    print(json.dumps({k:v for k,v in out.items() if k!='rows'},indent=2))
    if failed:raise SystemExit(2)
if __name__=='__main__':main()
