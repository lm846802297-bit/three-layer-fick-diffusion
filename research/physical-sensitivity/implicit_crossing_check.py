"""Independent implicit-function check of the crossing-time elasticities."""
import csv
import numpy as np
import sensitivity as s

hrel = 2.5e-6
rows = []
for j, name in enumerate(s.param_names):
    dp = s.base[j] * hrel
    pp = s.base.copy(); pm = s.base.copy()
    pp[j] += dp; pm[j] -= dp
    sp = s.spectrum(pp, N=s.N)
    sm = s.spectrum(pm, N=s.N)
    for i, t in enumerate(s.base_roots, start=1):
        # Implicit derivative: dt/dln(p) = - (d Delta/dln(p)) / Delta_t.
        dDelta_dlnp = (s.delta(sp, t) - s.delta(sm, t)) / (2*hrel)
        slope = s.obs(s.base_spec, t)['dDelta']
        E_implicit = -dDelta_dlnp / (t*slope)
        E_tracked = s.sensitivity['2.5e-06'][name]['crossing_time_elasticities'][i-1]
        rel = abs(E_implicit-E_tracked)/max(abs(E_implicit),abs(E_tracked),1e-14)
        rows.append({
            'parameter': name,
            'crossing': i,
            'E_t_implicit': E_implicit,
            'E_t_root_tracking': E_tracked,
            'relative_difference': rel,
            'Delta_t_at_root': slope
        })
with open('/mnt/data/robin_stage2/implicit_crossing_check.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys())
    w.writeheader(); w.writerows(rows)
print('max_relative_difference',max(x['relative_difference'] for x in rows))
for x in rows: print(x)
