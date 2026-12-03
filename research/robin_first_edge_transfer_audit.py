"""Independent finite-spectrum audit of the theta=1 first-edge crossing.

Run separately for each truncation, e.g. --modes 800, 1200, or 1600.
The spectral builder is the archived robin_theta1_lowband_spectral_diagnostic.py.
"""
import argparse, json, platform, sys, time
from pathlib import Path
from robin_theta1_lowband_spectral_diagnostic import build, q_at_u

cfg = json.loads(Path(__file__).with_name('robin_first_edge_transfer_audit_input.json').read_text())
parser = argparse.ArgumentParser()
parser.add_argument('--modes', type=int, required=True, choices=cfg['spectral_truncations'])
args = parser.parse_args()
N = args.modes
lo0, hi0 = map(float, cfg['time_root_search_interval'])
test_times = list(map(float, cfg['test_times']))
start = time.time()
data = build(N)
rho2 = float(data[1][0])
lo, hi = lo0, hi0
qlo, qhi = q_at_u(data, lo, rho2), q_at_u(data, hi, rho2)
if qlo*qhi >= 0:
    raise RuntimeError((N, qlo, qhi))
for _ in range(48):
    mid = (lo+hi)/2
    qm = q_at_u(data, mid, rho2)
    if qlo*qm <= 0:
        hi, qhi = mid, qm
    else:
        lo, qlo = mid, qm
print('ROBIN_FIRST_EDGE_TRANSFER_AUDIT')
print('benchmark', cfg['benchmark'])
print('N', N, 'rho2', format(rho2, '.15g'))
print('ROOT_BRACKET', format(lo, '.16g'), format(hi, '.16g'))
for t in test_times:
    print('Q', N, format(t, '.8g'), format(q_at_u(data, t, rho2), '.15g'))
print('WALL_SECONDS', format(time.time()-start, '.9g'))
print('RUNTIME', platform.platform(), 'Python', sys.version.split()[0])
import mpmath, numpy, scipy
print('DEPENDENCIES', 'mpmath', mpmath.__version__, 'numpy', numpy.__version__, 'scipy', scipy.__version__)
print('STATUS FINITE_MODE_DIAGNOSTIC; NOT AN OUTWARD INTERVAL CERTIFICATE')
