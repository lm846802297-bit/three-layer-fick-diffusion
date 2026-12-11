#!/usr/bin/env python3
"""Build outward interval coefficients for the 99 zero-inflated exponentials."""
import json, mpmath as mp, hashlib, platform, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
mp.mp.dps=90;mp.iv.dps=70
iv=mp.iv
mode_path=ROOT/'mode_intervals_100.json'
mode=json.loads(mode_path.read_text())
rows=mode['rows']
for n,row in enumerate(rows,1):
    ell=iv.mpf(row['ell_lambda']);r=iv.mpf(row['r_lambda'])
    elo,ehi=mp.mpf(ell._mpi_[0]),mp.mpf(ell._mpi_[1])
    rlo,rhi=mp.mpf(r._mpi_[0]),mp.mpf(r._mpi_[1])
    if n==1 and not ehi<rlo:raise RuntimeError(('mode 1 ordering',n))
    if n>=2 and not rhi<elo:raise RuntimeError(('residual ordering',n))
dt=iv.mpf(['5.00000000000000000018124e-7','5.00000000000000000018126e-7'])
lines=[]
for n in range(2,101):
    row=rows[n-1]
    rate=iv.mpf(row['r_lambda']);other=iv.mpf(row['ell_lambda'])
    atom=rate/other;weight=1-atom;z=iv.exp(-rate*dt)
    frac=(1/rate-dt/(iv.exp(rate*dt)-1))/dt
    vals=[]
    for x in (atom,weight,z,frac):
        lo,hi=x._mpi_
        vals += [mp.nstr(mp.mpf(lo),75),mp.nstr(mp.mpf(hi),75)]
    lines.append(str(n)+' '+' '.join(vals))
out_path=ROOT/'coefficients_100.txt'
out_path.write_text('\n'.join(lines)+'\n')
prov={
 'status':'outward interval coefficient generation passed',
 'environment':{'python':sys.version,'platform':platform.platform(),'mpmath':mp.__version__,'mp_dps':mp.mp.dps,'mp_iv_dps':iv.dps},
 'mode_intervals_sha256':hashlib.sha256(mode_path.read_bytes()).hexdigest(),
 'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'coefficient_file_sha256':hashlib.sha256(out_path.read_bytes()).hexdigest(),
 'factor_modes':'n=2,...,100','factor_count':len(lines),
 'dt_interval':['5.00000000000000000018124e-7','5.00000000000000000018126e-7'],
 'columns':'mode atom_lower atom_upper weight_lower weight_upper z_lower z_upper frac_lower frac_upper'
}
(ROOT/'coefficients_provenance.json').write_text(json.dumps(prov,indent=2)+'\n')
print(json.dumps(prov,indent=2))
