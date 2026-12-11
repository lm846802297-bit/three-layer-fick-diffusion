#!/usr/bin/env python3
"""Export a compact, outward-expanded binary64 enclosure of all 3200 root pairs."""
import csv,gzip,json,hashlib
from pathlib import Path
import mpmath as mp
import numpy as np
ROOT=Path(__file__).resolve().parent
mp.mp.dps=100
rows=list(csv.DictReader((ROOT/'spectrum_intervals_3200.csv').open()))
out=[]
eta=mp.mpf('0')
round_rel=mp.power(2,-62)
for row in rows:
    n=int(row['n'])
    elo=mp.mpf(row['ell_lambda_lo']); ehi=mp.mpf(row['ell_lambda_hi'])
    rlo=mp.mpf(row['r_lambda_lo']); rhi=mp.mpf(row['r_lambda_hi'])
    elo64=np.nextafter(float(elo),-np.inf); ehi64=np.nextafter(float(ehi),np.inf)
    rlo64=np.nextafter(float(rlo),-np.inf); rhi64=np.nextafter(float(rhi),np.inf)
    elo2=mp.mpf(repr(float(elo64)));ehi2=mp.mpf(repr(float(ehi64)))
    rlo2=mp.mpf(repr(float(rlo64)));rhi2=mp.mpf(repr(float(rhi64)))
    emid=(elo2+ehi2)/2; rmid=(rlo2+rhi2)/2
    de=max(abs(emid-elo2),abs(ehi2-emid))+round_rel*abs(emid)
    dr=max(abs(rmid-rlo2),abs(rhi2-rmid))+round_rel*abs(rmid)
    if n>=2:
        dq=dr/elo2+rhi2*de/(elo2*elo2)
        eta+=dq+dr/(mp.e*rlo2)
    out.append((n,format(elo64,'.17g'),format(ehi64,'.17g'),format(rlo64,'.17g'),format(rhi64,'.17g')))
path=ROOT/'spectrum_intervals_3200_compact.csv'
with path.open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['n','ell_lambda_lo64','ell_lambda_hi64','r_lambda_lo64','r_lambda_hi64']);w.writerows(out)
with gzip.open(str(path)+'.gz','wt',newline='') as f:
    w=csv.writer(f);w.writerow(['n','ell_lambda_lo64','ell_lambda_hi64','r_lambda_lo64','r_lambda_hi64']);w.writerows(out)
summary={'mode_count':len(out),'binary64_outward_expansion':'nextafter lower endpoints down and upper endpoints up',
         'total_variation_bound_including_longdouble_input_rounding':mp.nstr(eta,30),
         'compact_csv_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
         'compact_csv_gz_sha256':hashlib.sha256(Path(str(path)+'.gz').read_bytes()).hexdigest()}
(ROOT/'spectrum_intervals_3200_compact_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
