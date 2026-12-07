#!/usr/bin/env python3
"""Q1 reverse-hazard gap Delta interval cover on [0.025, 0.10460].

Reuses the archived Q1 CDF transfer, Q1 optical constants, and Gaussian
trapezoid error envelope. It does not recompute spectral roots or modal data.
"""
from fractions import Fraction as F
from concurrent.futures import ProcessPoolExecutor
import hashlib, json, pathlib, platform, sys, time
import mpmath as mp
import q1_short_time_gtt_compact as q

START=F(1,40)
END=F(523,5000)
PANELS=96
ROOT=pathlib.Path(__file__).resolve().parent

def panel(i):
    a=START+(END-START)*i/PANELS
    b=START+(END-START)*(i+1)/PANELS
    t=q.as_interval(a,b)
    mid=(a+b)/2
    tm=q.as_interval(mid,mid)
    mtm=q.moments(1,q.ellT,tm)
    mxm=q.moments(0,q.ellX,tm)
    mti=q.moments(1,q.ellT,t)
    mxi=q.moments(0,q.ellX,t)
    betaT,uT,aT,bT,cT,dT,JT,denT,absT=mti
    betaX,uX,aX,bX,cX,dX,JX,denX,absX=mxi
    delta_mid=2*(mtm[0]-mxm[0])/(tm**3)+(mxm[3]-mtm[3])/(tm*tm)
    delta_prime=-6*(betaT-betaX)/(t**4)+(cX-cT)/(t**3)
    half_width=q.mp.mpf((b-a).numerator)/q.mp.mpf((b-a).denominator)/2
    rad=max(abs(q.mp.mpf(delta_prime.a)),abs(q.mp.mpf(delta_prime.b)))*half_width
    Delta=q.I([q.mp.nstr(q.mp.mpf(delta_mid.a)-rad,75),q.mp.nstr(q.mp.mpf(delta_mid.b)+rad,75)])
    if not (JT[0].a>0 and JX[0].a>0):
        raise ArithmeticError(f'panel {i}: CDF normalization not positive')
    if not (Delta.a>0):
        raise ArithmeticError(f'panel {i}: Delta lower bound not positive: {Delta}; midpoint={delta_mid}; derivative={delta_prime}')
    return {
      'panel':i,'t':[str(a),str(b)],'midpoint':str(mid),'Delta':q.ivstr(Delta,45),
      'Delta_mid':q.ivstr(delta_mid,45),'Delta_prime':q.ivstr(delta_prime,45),
      'mean_value_radius':q.outward_decimal(rad,35,q.ROUND_CEILING),
      'J0_T':q.ivstr(JT[0],35),'J0_X':q.ivstr(JX[0],35),
      'b_T':q.ivstr(bT,35),'b_X':q.ivstr(bX,35),
      'transfer_abs_T':q.ivstr(absT,25),'transfer_abs_X':q.ivstr(absX,25),
      'denominator_modulus_lower_T':{k:q.outward_decimal(v,25,q.ROUND_FLOOR) for k,v in denT.items()},
      'denominator_modulus_lower_X':{k:q.outward_decimal(v,25,q.ROUND_FLOOR) for k,v in denX.items()},
      'pass':True
    }

def main():
    t0=time.time()
    with ProcessPoolExecutor(max_workers=5) as pool:
        rows=list(pool.map(panel,range(PANELS)))
    ends=[]; min_delta=None; min_jt=None; min_jx=None
    for i,row in enumerate(rows):
        a,b=map(F,row['t'])
        if i and a!=ends[-1]: raise ArithmeticError('noncontiguous panel endpoints')
        ends.append(b)
        dl,du=map(float,row['Delta'])
        jl=float(row['J0_T'][0]); jx=float(row['J0_X'][0])
        min_delta=dl if min_delta is None else min(min_delta,dl)
        min_jt=jl if min_jt is None else min(min_jt,jl)
        min_jx=jx if min_jx is None else min(min_jx,jx)
    assert rows[0]['t'][0]=='1/40' and rows[-1]['t'][1]=='523/5000'
    out={
      'status':'PASS_Q1_DELTA_PRETHRESHOLD_COVER',
      'domain':['1/40','523/5000'],
      'panels':PANELS,'accepted':sum(r['pass'] for r in rows),
      'failed':0,'unresolved':0,'panel_width':str((END-START)/PANELS),
      'rational_endpoints_contiguous':True,
      'minimum_Delta_lower_float':min_delta,
      'minimum_J0_T_lower_float':min_jt,
      'minimum_J0_X_lower_float':min_jx,
      'quadrature':{'nodes':len(q.GAUSS_NODES),'step':'1/24','cutoff':8,
                    'alias_tail_upper':str(q.QUAD_ERROR.b),'moment_error_radius':'1e-6'},
      'input_sha256':hashlib.sha256((ROOT/'q1_optical_constants_input.json').read_bytes()).hexdigest(),
      'constants_output_sha256':hashlib.sha256((ROOT/'q1_optical_constants_output.json').read_bytes()).hexdigest(),
      'source_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),
      'runtime':{'environment':'ChatGPT Linux container','python':sys.version.split()[0],
                 'mpmath':q.mp.__version__,'interval_backend':'mpmath.iv','interval_digits':q.iv.dps,
                 'platform':platform.platform(),'gpu':'not used','workers':5,
                 'wall_seconds':time.time()-t0},
      'panels_data':rows
    }
    target=ROOT/'q1_delta_prethreshold_panel_data.json'
    target.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='panels_data'},indent=2))
    print('PANEL_DATA_SHA256',hashlib.sha256(target.read_bytes()).hexdigest())

if __name__=='__main__': main()