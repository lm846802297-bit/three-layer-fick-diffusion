from fractions import Fraction as F
import json, platform, sys, time, hashlib, argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
import robin_capture_curvature_cdf_moment_support as c

def phi_and_du(theta,u,lam):
    d=c.DX+theta*c.DELTA; beta=d*d/4; t=beta/(u*u)
    J=c.moments_u(theta,u); m=[v/J[0] for v in J]
    k2=m[2]-m[1]**2; k3=m[3]-3*m[1]*m[2]+2*m[1]**3
    k4=m[4]-4*m[1]*m[3]-3*m[2]**2+12*m[1]**2*m[2]-6*m[1]**4
    a=m[1]+c.iv.mpf('.5'); b=k2+2*u*u-c.iv.mpf('.5')
    cc=k3-6*u*u+1; dd=k4+24*u*u-3
    z=-t/(2*beta)+lam*t*t/beta+t*a/beta
    zp=-1/(2*beta)+2*lam*t/beta+(2*a+b)/beta
    zpp=2*lam/beta+(2*a+4*b+cc)/(beta*t)
    zppp=(6*b+6*cc+dd)/(beta*t*t)
    phi=zpp/(1+z)-(zp/(1+z))**2
    phit=zppp/(1+z)-3*zp*zpp/(1+z)**2+2*zp**3/(1+z)**3
    return phi,phit*(-2*beta/u**3)

def box_job(pair):
    i,a,b=pair
    ua=c.rat(a); ub=c.rat(b); um=c.rat((a+b)/2)
    pm,_=phi_and_du(0,um,c.R1)
    _,dp=phi_and_du(0,c.iv.mpf([ua,ub]),c.R1)
    M=max(abs(dp.a),abs(dp.b)); rad=M*c.rat((b-a)/2)
    lower=pm.a-rad.b
    return {'i':i,'a':str(a),'b':str(b),'mid_lower':str(pm.a),'deriv_abs_upper':str(M),'radius':str(rad.b),'phi_lower':str(lower),'pass':lower>0}

def main():
    p=argparse.ArgumentParser(); p.add_argument('--start',type=int,required=True); p.add_argument('--count',type=int,default=150); p.add_argument('--workers',type=int,default=5); a=p.parse_args()
    lo=F(28,11); hi=F(4); n=1455
    jobs=[]
    for i in range(a.start,min(a.start+a.count,n)):
        left=lo+(hi-lo)*i/n; right=lo+(hi-lo)*(i+1)/n
        jobs.append((i,left,right))
    t0=time.time(); results=[]
    with ProcessPoolExecutor(max_workers=a.workers) as pool:
        futures=[pool.submit(box_job,j) for j in jobs]
        for fut in as_completed(futures): results.append(fut.result())
    results.sort(key=lambda x:x['i'])
    def lower_num(x): return float(x.split(',')[0].lstrip('['))
    out={'status':'PASS_CHUNK' if all(x['pass'] for x in results) else 'UNRESOLVED_CHUNK',
         'domain':['28/11','4'],'theta':0,'total_boxes':n,'chunk_start':a.start,'chunk_count':len(results),
         'accepted_boxes':sum(x['pass'] for x in results),
         'minimum_certified_lower':min(lower_num(x['phi_lower']) for x in results),
         'maximum_abs_derivative_bound':max(float(x['deriv_abs_upper'].split(',')[1].rstrip(']')) for x in results),
         'box_width':str((hi-lo)/n),'results':results,
         'runtime':{'python':sys.version.split()[0],'platform':platform.platform(),'mpmath':__import__('mpmath').__version__,'iv_digits':c.iv.dps,'workers':a.workers,'gpu':'not used','wall_seconds':time.time()-t0},
         'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    outpath=Path(f'x_cover_chunk_{a.start:04d}.json'); outpath.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='results'},indent=2))
    if not all(x['pass'] for x in results): raise SystemExit(2)
if __name__=='__main__': main()
