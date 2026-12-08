#!/usr/bin/env python3
"""Independent SciPy long-double recurrence cross-check of the interval C++ grid."""
import json, hashlib, platform, sys, os
from pathlib import Path
import numpy as np
from scipy.signal import lfilter
ROOT=Path(__file__).resolve().parent
rows=json.loads((ROOT/'mode_intervals_100.json').read_text())['rows']
dt=np.longdouble('5e-7');M=61002
p=np.zeros(M,dtype=np.longdouble);p[0]=1
for row in rows[1:]:
    rate=(np.longdouble(row['r_lambda'][0])+np.longdouble(row['r_lambda'][1]))/2
    other=(np.longdouble(row['ell_lambda'][0])+np.longdouble(row['ell_lambda'][1]))/2
    atom=rate/other;weight=1-atom;z=np.exp(-rate*dt)
    frac=(1/rate-dt/np.expm1(rate*dt))/dt
    c=lfilter([np.longdouble(1)],[np.longdouble(1),-z],p)
    shifted=np.empty_like(c);shifted[0]=0;shifted[1:]=c[:-1]
    p=atom*p+weight*(1-z)*((1-frac)*c+frac*shifted)
cdf=np.cumsum(p,dtype=np.longdouble)
indices={'Fgrid_0p0244925_interval':48985,'Fgrid_0p02505_interval':50100,'Fgrid_0p0294925_interval':58985}
cpp=(ROOT/'grid_cdf_bounds.txt').read_text()
checks={};values={}
for name,j in indices.items():
    line=next(z for z in cpp.splitlines() if z.startswith(name+'='))
    lo,hi=line.split('=[',1)[1].rstrip(']').split(',')
    x=cdf[j];checks[name]=bool(np.longdouble(lo)<=x<=np.longdouble(hi))
    values[name]=str(x)
result={
 'status':'independent SciPy long-double recurrence lies inside all C++ outward intervals',
 'environment':{'python':sys.version,'platform':platform.platform(),'processor':next((z.split(':',1)[1].strip() for z in Path('/proc/cpuinfo').read_text().splitlines() if z.startswith('model name')),platform.processor()),'logical_cpu_count':os.cpu_count(),'numpy':np.__version__,'scipy':__import__('scipy').__version__,'longdouble_mantissa_bits':int(np.finfo(np.longdouble).nmant+1)},
 'mode_intervals_sha256':hashlib.sha256((ROOT/'mode_intervals_100.json').read_bytes()).hexdigest(),
 'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'cpp_grid_output_sha256':hashlib.sha256((ROOT/'grid_cdf_bounds.txt').read_bytes()).hexdigest(),
 'independent_cdf_values':values,'contained_in_cpp_intervals':checks}
(ROOT/'independent_check.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
if not all(checks.values()):raise SystemExit('INDEPENDENT CHECK FAILED')
