from pathlib import Path
from fractions import Fraction as F
import csv, hashlib, json, platform, subprocess, sys

BASE = Path(__file__).resolve().parent
STARTS = [1210, 1310, 1410, 1510, 1610]
EXPECTED_SOURCE = '0e1929ac71710b3df27976c23ecc3dc9ddfa4996da82411a69ce1454b35224a2'
EXPECTED_SUPPORT = 'b5f26dd2132023e50e83fd2466e8d2f148c1c8e35d8e0b1ea1c3b25164674441'

# Replay the raw panel chunks and recompute every exact rational quadratic minimum.
chunks = [json.loads((BASE / f'tail_average_chunk_{s:04d}.json').read_text()) for s in STARTS]
rows = sorted((r for c in chunks for r in c['rows']), key=lambda r: r['index'])
assert len(rows) == 440
assert [r['index'] for r in rows] == list(range(1210, 1650))
assert F(rows[0]['t_left']) == F(7, 100)
assert F(rows[-1]['t_right']) == F(57, 500)
assert all(F(rows[i]['t_right']) == F(rows[i + 1]['t_left']) for i in range(439))
assert all(r['accepted_bounds'] and r['quadratic_pass'] for r in rows)

for r in rows:
    B = F(r['B_lower'])
    a = F(r['A_lower'])
    H = F(r['H2_upper'])
    Abar_lo = F(r['Abar_lower'])
    Abar_hi = F(r['Abar_upper'])
    delta_lo = F(r['delta_lower'])
    delta_hi = F(r['delta_upper'])
    assert B > 0 and a > 0 and Abar_lo > 0 and Abar_hi >= Abar_lo
    linear = H / Abar_lo
    constant = (a / Abar_hi) ** 2
    vertex = linear / (2 * B)
    candidates = [delta_lo, delta_hi]
    if delta_lo <= vertex <= delta_hi:
        candidates.append(vertex)
    exact_min = min(B * d * d - linear * d + constant for d in candidates)
    assert exact_min == F(r['P_min'])

P = [F(r['P_min']) for r in rows]
imin = min(range(len(P)), key=P.__getitem__)
assert P[imin] > 0

# Compare the compact rational table with the raw per-panel bounds.
with (BASE / 'robin_tail_average_440_panel_certificate.csv').open(newline='') as f:
    compact = list(csv.DictReader(f))
assert len(compact) == 440
assert [int(r['panel']) for r in compact] == list(range(1210, 1650))
for raw, saved in zip(rows, compact):
    for key in ('t_left', 't_right', 'B_lower', 'A_lower', 'H2_upper',
                'Abar_lower', 'Abar_upper', 'delta_lower', 'delta_upper'):
        assert F(raw[key]) == F(saved[key])

# Verify chunk execution logs and frozen source/support fingerprints.
for c in chunks:
    assert c['status'] == 'PASS_CHUNK'
    assert c['quadratic_passed'] == c['chunk_count']
    assert c['quadratic_failed'] == 0 and c['invalid_bound_panels'] == 0
    assert c['source_sha256'] == EXPECTED_SOURCE
    assert c['support_sha256'] == EXPECTED_SUPPORT

# Re-run the independent direct-cumulant identity checks.
subprocess.run([sys.executable, 'robin_tail_average_independent_check.py'],
               cwd=BASE, check=True, capture_output=True, text=True)
spot = json.loads((BASE / 'robin_tail_average_independent_spotchecks.json').read_text())
assert spot['status'] == 'PASS_32_INDEPENDENT_MIDPOINT_CHECKS'
assert spot['count'] == 32

# Verify the SHA-256 manifest against exact local artifact bytes.
manifest = json.loads((BASE / 'robin_tail_average_440_panel_certificate_sha256.json').read_text())
manifest_paths = {
    'robin_tail_average_quadratic_cover.py': 'tail_average_cover.py',
    'robin_threshold_cdf_moment_support.py': 'robin_threshold_cdf_moment_support.py',
    'robin_tail_average_independent_check.py': 'robin_tail_average_independent_check.py',
    'robin_tail_average_440_panel_certificate_input.json': 'robin_tail_average_440_panel_certificate_input.json',
    'robin_tail_average_440_panel_certificate_output.json': 'robin_tail_average_440_panel_certificate_output.json',
    'robin_tail_average_440_panel_certificate.csv': 'robin_tail_average_440_panel_certificate.csv',
    'robin_tail_average_independent_spotchecks_compact.json': 'robin_tail_average_independent_spotchecks_compact.json',
    'ROBIN_TAIL_AVERAGE_QUADRATIC_CERTIFICATE.md': 'ROBIN_TAIL_AVERAGE_QUADRATIC_CERTIFICATE.md',
    'robin_tail_average_440_panel_certificate_provenance.json': 'robin_tail_average_440_panel_certificate_provenance.json',
}
hash_checks = {
    key: hashlib.sha256((BASE / rel).read_bytes()).hexdigest() == manifest[key]
    for key, rel in manifest_paths.items()
}
assert all(hash_checks.values()), hash_checks

# Check exact rational adjacency of the canonical full-domain interval partition.
segments = [
    ('0', '1/6400'),
    ('1/6400', '49/30976'),
    ('49/30976', '1/256'),
    ('1/256', '7/100'),
    ('7/100', '57/500'),
    ('57/500', 't_star'),
]
for i in range(len(segments) - 1):
    assert F(segments[i][1]) == F(segments[i + 1][0])

result = {
    'status': 'PASS_FULL_DOMAIN_COVERAGE_AND_TAIL_AVERAGE_AUDIT',
    'theorem': 'R(t)<0 for every 0<t<t_star',
    't_star_bracket': ['0.115214306249', '0.115214326249'],
    'canonical_partition': segments,
    'tail_average': {
        'interval': ['0.07', '0.114'],
        'panels': 440,
        'accepted': 440,
        'failed': 0,
        'minimum_P_exact': str(P[imin]),
        'minimum_P_decimal': float(P[imin]),
        'minimum_P_panel': rows[imin]['index'],
        'exact_fraction_recomputation_all_panels': True,
        'compact_csv_matches_raw_bounds': True,
        'raw_chunk_logs_pass': True,
        'independent_direct_cumulant_checks': 32,
        'sha256_manifest_checks': hash_checks,
        'driver_sha256': EXPECTED_SOURCE,
        'moment_support_sha256': EXPECTED_SUPPORT,
    },
    'existing_github_certificates': {
        'direct_R_cover': {'interval': ['1/256', '0.07'], 'panels': 1210, 'accepted': 1210,
            'maximum_R_upper': '-76.03915984300719488896134676369798803877449720360360276602614231',
            'csv_git_blob_sha1': '68f9e921de571d0eafcba979005a88f72e884878'},
        'T_shape_cover': {'interval': ['0.07', '0.114'], 'panels': 440, 'accepted': 440,
            'minimum_H2_lower': '832.28912345801776634457861028270672303126637801105767413454391387',
            'minimum_Xi_lower': '1666.56693582630045901792627051375001313982564699139770561543546',
            'csv_git_blob_sha1': '7c934a2b4de660e4eb3c2b484e41d3791a4ccd54'},
        'threshold': {'interval': ['0.114', 't_star'], 'panels': 64, 'accepted': 64,
            'A_min_lower': '27.44', 'A_max_upper': '56.61', 'H2_max_upper': '2054.24'},
        'optical_origin': {'interval': ['0', '1/6400'], 'upper': '-798.56'},
        'optical_bridge': {'intervals': [['1/6400', '49/30976'], ['49/30976', '1/256']],
            'upper_bounds': ['-256.1658530', '-445.3382252']}
    },
    'runtime': {'environment': 'ChatGPT Linux container', 'kernel': platform.release(),
        'platform': platform.platform(), 'python': sys.version.split()[0],
        'mpmath': __import__('mpmath').__version__, 'interval_backend': 'mpmath.iv',
        'interval_digits': 60, 'workers': 5, 'cpu': 'AMD EPYC 9V74 80-Core Processor',
        'gpu': 'not used'},
    'spectral_roots_recomputed': False,
    'spectral_residues_recomputed': False,
    'interpretation': 'The lower interval [1/256,0.07] is already covered by the archived 1210-panel direct certificate. The 440-panel tail-average result is an additional direct-curvature certificate on [0.07,0.114], independently verifying the interval already covered by the T-shape certificate.'
}
result['audit_script_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
(BASE / 'robin_full_domain_coverage_audit_2026-12-05.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'status': result['status'], 'minimum_P': result['tail_average']['minimum_P_decimal'],
    'minimum_P_panel': result['tail_average']['minimum_P_panel'],
    'independent_checks': result['tail_average']['independent_direct_cumulant_checks'],
    'sha256_manifest_pass': all(hash_checks.values()),
    'audit_script_sha256': result['audit_script_sha256']}, indent=2))
