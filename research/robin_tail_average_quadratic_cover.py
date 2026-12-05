"""Outward interval cover for the tail-average quadratic criterion.

For each rational t-panel I, enclose B=-R_X, A_T, H2=h_T'',
Abar=(h_T-alpha)/(t_star-t), then minimize the resulting quadratic
with exact Fraction arithmetic over the allowed delta interval.
"""
from fractions import Fraction as F
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from mpmath import iv
import argparse, csv, hashlib, json, math, platform, sys, time
import robin_threshold_cdf_moment_support as c
iv.dps=60
BETA_T=F(1,16); BETA_X=F(49,1936)
TSTAR_LO=F('0.115214306249'); TSTAR_HI=F('0.115214326249')
DEN=10**6

def fbox(x,y=None):
    if y is None: return iv.mpf(x.numerator)/x.denominator
    return iv.mpf([iv.mpf(x.numerator)/x.denominator,iv.mpf(y.numerator)/y.denominator])

def frac_from_binary_tuple(t):
    sign, man, exp, _bc = t
    z=F(man,1)
    if exp>=0: z*=2**exp
    else: z/=2**(-exp)
    return -z if sign else z

def endpoint_frac(x, upper=False):
    return frac_from_binary_tuple(x._mpi_[1 if upper else 0])

def floor_grid(x, den=DEN):
    y=x*den
    return F(y.numerator//y.denominator, den)

def ceil_grid(x, den=DEN):
    y=x*den
    return F(-((-y.numerator)//y.denominator), den)

def fmt(q):
    return f'{q.numerator}/{q.denominator}'

def calc(theta, t):
    beta=fbox(BETA_T if theta==1 else BETA_X)
    u=iv.sqrt(beta/t)
    J=c.moments_u(theta,u)
    if not J[0].a>0: raise ArithmeticError(f'J0 not positive: {J[0]}')
    m=[v/J[0] for v in J]
    k2=m[2]-m[1]**2
    k3=m[3]-3*m[1]*m[2]+2*m[1]**3
    k4=m[4]-4*m[1]*m[3]-3*m[2]**2+12*m[1]**2*m[2]-6*m[1]**4
    lam=c.L1 if theta==1 else c.R1
    g=lam+(u*u+m[1])/t
    hp=k2/t**2
    hpp=k3/t**3
    hppp=k4/t**4
    phi=hpp/g-(hp/g)**2
    phip=hppp/g-3*hp*hpp/g**2+2*hp**3/g**3
    A=-hp
    return {'g':g,'A':A,'H2':hpp,'H3':hppp,'phi':phi,'phi_prime':phip,'u':u}

def build_jobs():
    seg=[(F(1,256),F(1,100),610),(F(1,100),F(7,100),600),(F(7,100),F(57,500),440)]
    jobs=[]; idx=0
    for lo,hi,n in seg:
        for k in range(n):
            a=lo+(hi-lo)*k/n
            b=lo+(hi-lo)*(k+1)/n
            jobs.append((idx,a,b))
            idx+=1
    return jobs

def exact_minimum(B,H,mbar_lo,abar_hi,a_lo,delta_lo,delta_hi):
    # P(delta)=B delta^2-(H/mbar_lo)delta+(a_lo/abar_hi)^2.
    C=(a_lo/abar_hi)**2
    L=H/mbar_lo
    vertex=L/(2*B) if B>0 else None
    candidates=[(delta_lo,'left'),(delta_hi,'right')]
    if vertex is not None and delta_lo<=vertex<=delta_hi:
        candidates.append((vertex,'vertex'))
    vals=[(B*d*d-L*d+C,d,where) for d,where in candidates]
    return min(vals,key=lambda z:z[0]),vertex,C,L

def supabs(x):
    return max(abs(endpoint_frac(x,False)),abs(endpoint_frac(x,True)))

def evaluate(job):
    i,a,b=job
    mid=(a+b)/2
    I=fbox(a,b); M=fbox(mid)
    delta_I=fbox(TSTAR_LO-b,TSTAR_HI-a)
    delta_M=fbox(TSTAR_LO-mid,TSTAR_HI-mid)
    if not delta_I.a>0: raise ArithmeticError(f'nonpositive delta panel {i}: {delta_I}')

    # Full-panel enclosures provide derivative bounds; midpoint enclosures
    # provide centered values. All bounds are outward interval enclosures.
    Tmid=calc(1,M); Tint=calc(1,I)
    Xmid=calc(0,M); Xint=calc(0,I)
    half=fbox((b-a)/2)
    g_radius=fbox(supabs(Tint['A']))*half
    g_I_centered=Tmid['g']+iv.mpf([-1,1])*g_radius
    Abar_I=g_I_centered/delta_I
    Abar_mid=Tmid['g']/delta_M
    Abar_prime_I=(Abar_I-Tint['A'])/delta_I

    B_lower_iv=Xmid['phi'].a-fbox(supabs(Xint['phi_prime']))*half
    A_lower_iv=Tmid['A'].a-fbox(supabs(Tint['H2']))*half
    H2_upper_iv=Tmid['H2'].b+fbox(supabs(Tint['H3']))*half
    Abar_lower_iv=Abar_mid.a-fbox(supabs(Abar_prime_I))*half
    Abar_upper_iv=Abar_mid.b+fbox(supabs(Abar_prime_I))*half

    Bq=floor_grid(endpoint_frac(B_lower_iv,False))
    aq=floor_grid(endpoint_frac(A_lower_iv,False))
    Hq=ceil_grid(endpoint_frac(H2_upper_iv,True))
    mbarq=floor_grid(endpoint_frac(Abar_lower_iv,False))
    Mbarq=ceil_grid(endpoint_frac(Abar_upper_iv,True))
    dl=TSTAR_LO-b; du=TSTAR_HI-a
    ok_bounds=(Bq>0 and aq>0 and mbarq>0 and Mbarq>0 and dl>0)
    if ok_bounds:
        (pmin,dmin,where),vertex,C,L=exact_minimum(Bq,Hq,mbarq,Mbarq,aq,dl,du)
        passed=pmin>0
    else:
        pmin=F(-10**100);dmin=F(0);where='invalid_bounds';vertex=None;C=F(0);L=F(0);passed=False
    return {
      'index':i,'t_left':fmt(a),'t_right':fmt(b),
      'B_mid':str(Xmid['phi']),'B_prime_interval':str(Xint['phi_prime']),
      'A_mid':str(Tmid['A']),'H2_interval':str(Tint['H2']),
      'H2_mid':str(Tmid['H2']),'H3_interval':str(Tint['H3']),
      'Abar_mid':str(Abar_mid),'g_centered_interval':str(g_I_centered),
      'Abar_interval_from_centered_g':str(Abar_I),
      'Abar_prime_interval':str(Abar_prime_I),
      'B_lower_iv':str(B_lower_iv),'A_lower_iv':str(A_lower_iv),
      'H2_upper_iv':str(H2_upper_iv),'Abar_lower_iv':str(Abar_lower_iv),
      'Abar_upper_iv':str(Abar_upper_iv),
      'B_lower':fmt(Bq),'A_lower':fmt(aq),'H2_upper':fmt(Hq),
      'Abar_lower':fmt(mbarq),'Abar_upper':fmt(Mbarq),
      'delta_lower':fmt(dl),'delta_upper':fmt(du),
      'P_min':fmt(pmin),'P_min_decimal':str(float(pmin)),
      'P_min_location':where,'vertex':fmt(vertex) if vertex is not None else None,
      'accepted_bounds':ok_bounds,'quadratic_pass':passed
    }

def run(start,count,workers):
    jobs=build_jobs()[start:start+count]
    t0=time.time(); rows=[]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        fs=[pool.submit(evaluate,j) for j in jobs]
        for f in as_completed(fs): rows.append(f.result())
    rows.sort(key=lambda x:x['index'])
    passed=sum(r['quadratic_pass'] for r in rows)
    invalid=sum(not r['accepted_bounds'] for r in rows)
    out={
      'status':'PASS_CHUNK' if passed==len(rows) else 'PARTIAL_CHUNK',
      'chunk_start':start,'chunk_count':len(rows),'quadratic_passed':passed,
      'quadratic_failed':len(rows)-passed,'invalid_bound_panels':invalid,
      'minimum_P':min((F(r['P_min']) for r in rows),default=F(0)).__str__(),
      'maximum_P':max((F(r['P_min']) for r in rows),default=F(0)).__str__(),
      'runtime':{'python':sys.version.split()[0],'platform':platform.platform(),
        'mpmath':__import__('mpmath').__version__,'interval_backend':'mpmath.iv',
        'interval_digits':iv.dps,'workers':workers,'gpu':'not used',
        'wall_seconds':time.time()-t0},
      'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'support_sha256':hashlib.sha256(Path(c.__file__).read_bytes()).hexdigest(),
      'rows':rows
    }
    Path(f'tail_average_chunk_{start:04d}.json').write_text(json.dumps(out,indent=2)+'\n')
    if rows:
      with open(f'tail_average_chunk_{start:04d}.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0].keys()));w.writeheader();w.writerows(rows)
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--start',type=int,default=0);p.add_argument('--count',type=int,default=10);p.add_argument('--workers',type=int,default=5)
    args=p.parse_args();o=run(args.start,args.count,args.workers)
    print(json.dumps({k:v for k,v in o.items() if k!='rows'},indent=2))
