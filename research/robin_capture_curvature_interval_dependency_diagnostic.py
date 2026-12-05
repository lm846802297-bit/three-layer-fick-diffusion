"""Reproduce interval-dependency diagnostics for the corrected curvature cover."""
from fractions import Fraction as F
import importlib.util, json, platform, sys, time, hashlib
from pathlib import Path
source=Path(__file__).with_name('robin_capture_curvature_compact_interval_cover.py')
spec=importlib.util.spec_from_file_location('curvature_cover',source)
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
a=F(1,6400)
rows=[]
for n in [20,24,28,32,36,40]:
    b=a+F(1,2**n)
    st=time.time(); val=mod.curvature(mod.Fbox(a,b))
    rows.append({'width':'2^-'+str(n),'width_decimal':str(float(b-a)),
                 'R_lower':str(val.a),'R_upper':str(val.b),'seconds':time.time()-st})
point=mod.curvature(mod.box('0.00015625'))
result={'status':'DIAGNOSTIC_ONLY','source_path':source.name,
 'source_git_blob_sha1_expected':'75f982e443b2d2aabfc5156f499daf91029f21a5',
 'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
 'point_t':'1/6400','point_R_interval':[str(point.a),str(point.b)],
 'interval_width_tests':rows,
 'runtime':{'python':sys.version.split()[0],'platform':platform.platform(),
 'mpmath':__import__('mpmath').__version__,'interval_digits':mod.iv.dps,'gpu':'not used'},
 'interpretation':'Natural interval extension has severe dependency overestimation; boxes of width 2^-36 are needed near the left endpoint before the upper bound becomes negative.'}
print(json.dumps(result,indent=2))
