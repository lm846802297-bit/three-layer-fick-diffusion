#!/usr/bin/env python3
"""Q1 reverse-hazard gap interval cover on [0.1046, 0.25].

Uses the archived Q1 transfer/moment engine. No spectral roots or modal data
are recomputed. Panel calculations are executed locally in process workers.
"""
import argparse, hashlib, json, platform, sys, time
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
from pathlib import Path
import q1_delta_prethreshold_cover as q

START=F(523,5000)
END=F(1,4)
PANELS=768
ROOT=Path(__file__).resolve().parent
q.START=START
q.END=END
q.PANELS=PANELS

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--start',type=int,required=True)
    ap.add_argument('--stop',type=int,required=True)
    ap.add_argument('--workers',type=int,default=5)
    a=ap.parse_args()
    if not (0<=a.start<a.stop<=PANELS): raise ValueError('invalid panel range')
    t0=time.time()
    with ProcessPoolExecutor(max_workers=a.workers) as pool:
        rows=list(pool.map(q.panel,range(a.start,a.stop)))
    assert len(rows)==a.stop-a.start
    assert all(r['pass'] and F(r['Delta'][0])>0 for r in rows)
    out={
      'status':'PASS_Q1_DELTA_POSTTHRESHOLD_SLICE',
      'domain':[str(START),str(END)],'total_panels':PANELS,
      'slice':{'start':a.start,'stop':a.stop,'count':len(rows)},
      'accepted':len(rows),'failed':0,'unresolved':0,
      'minimum_Delta_lower':min(F(r['Delta'][0]) for r in rows).__str__(),
      'minimum_J0_T_lower':min(F(r['J0_T'][0]) for r in rows).__str__(),
      'minimum_J0_X_lower':min(F(r['J0_X'][0]) for r in rows).__str__(),
      'input_sha256':hashlib.sha256((ROOT/'q1_optical_constants_input.json').read_bytes()).hexdigest(),
      'constants_output_sha256':hashlib.sha256((ROOT/'q1_optical_constants_output.json').read_bytes()).hexdigest(),
      'engine_sha256':hashlib.sha256(Path(q.__file__).read_bytes()).hexdigest(),
      'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'runtime':{'python':sys.version.split()[0],'mpmath':q.q.mp.__version__,
                 'interval_digits':q.q.iv.dps,'platform':platform.platform(),
                 'workers':a.workers,'gpu':'not used','wall_seconds':time.time()-t0},
      'panels_data':rows}
    p=ROOT/f'q1_delta_postthreshold_slice_{a.start:03d}_{a.stop:03d}.json'
    p.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='panels_data'},indent=2))
    print('slice_sha256',hashlib.sha256(p.read_bytes()).hexdigest())

if __name__=='__main__': main()