#!/usr/bin/env python3
"""Continuous-Q1 interval certificate for modal coefficient derivatives, modes 5--46.

The interval calculation uses seven-slot forward duals (six physical coordinates
and an independent k slot), interval Newton root enclosures, exact layerwise
L2 norm primitives, and a Sturm node-count check. A separate 90-digit mpmath.diff
calculation differentiates the complete root-normalization-amplitude pipeline
at the benchmark point.
"""
import base64, gzip, hashlib, json, os, platform, sys, time
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
from pathlib import Path
import mpmath as mp

HERE = Path(__file__).resolve().parent
INPUT = HERE / 'certify_q1_modal_amplitude_derivatives_5_to_46_input.json'
OUT = HERE / 'certify_q1_modal_amplitude_derivatives_5_to_46_output.json'
PROV = HERE / 'certify_q1_modal_amplitude_derivatives_5_to_46_provenance.json'
INDEX = HERE / 'certify_q1_modal_amplitude_derivatives_5_to_46_output_index.json'

iv = mp.iv
iv.dps = 60
mp.mp.dps = 100
I = iv.mpf

class Dual:
    """Seven derivative slots: D1,D2,D3,z,kappa_L,kappa_R,k."""
    def __init__(self, v, g=None):
        self.v = v
        self.g = list(g if g is not None else [I(0) for _ in range(7)])
    def __add__(a, b):
        b = coerce(b)
        return Dual(a.v + b.v, [x + y for x, y in zip(a.g, b.g)])
    __radd__ = __add__
    def __neg__(a):
        return Dual(-a.v, [-x for x in a.g])
    def __sub__(a, b):
        return a + -coerce(b)
    def __rsub__(a, b):
        return coerce(b) + -a
    def __mul__(a, b):
        b = coerce(b)
        return Dual(a.v * b.v, [x * b.v + a.v * y for x, y in zip(a.g, b.g)])
    __rmul__ = __mul__
    def __truediv__(a, b):
        b = coerce(b)
        return Dual(a.v / b.v, [(x * b.v - a.v * y) / (b.v * b.v) for x, y in zip(a.g, b.g)])
    def __rtruediv__(a, b):
        return coerce(b) / a
    def __pow__(a, n):
        if n == 2:
            return a * a
        return Dual(a.v ** n, [n * a.v ** (n - 1) * x for x in a.g])

def coerce(x):
    return x if isinstance(x, Dual) else Dual(I(x))

def dsin(x):
    return Dual(iv.sin(x.v), [iv.cos(x.v) * q for q in x.g])

def dcos(x):
    return Dual(iv.cos(x.v), [-iv.sin(x.v) * q for q in x.g])

def dsqrt(x):
    root = iv.sqrt(x.v)
    return Dual(root, [q / (2 * root) for q in x.g])

def matvec(A, v):
    return [sum((A[i][q] * v[q] for q in range(2)), Dual(I(0))) for i in range(2)]

def layer(k, h, d):
    sd = dsqrt(d)
    q = k * h / sd
    s, c = dsin(q), dcos(q)
    return [[c, s / (sd * k)], [-sd * k * s, c]]

def normlayer(k, h, d, y, p):
    sd = dsqrt(d)
    alpha = k / sd
    q = alpha * h
    b = p / (sd * k)
    return (y * y * (h / 2 + dsin(2 * q) / (4 * alpha))
            + b * b * (h / 2 - dsin(2 * q) / (4 * alpha))
            + y * b * dsin(q) ** 2 / alpha)


def load_input():
    raw = INPUT.read_bytes()
    data = json.loads(raw)
    return data, hashlib.sha256(raw).hexdigest()

DATA, INPUT_SHA256 = load_input()
EPS = I(['-1e-10', '1e-10'])
physical = [
    I(25) * (1 + EPS), I('.25') * (1 + EPS), I(1) * (1 + EPS),
    I(25) / 66 * (1 + EPS), I(4) * (1 + EPS),
    I(['3.9999999931', '4.0000000069'])
]
par = [Dual(v, [I(1) if j == i else I(0) for j in range(6)] + [I(0)]) for i, v in enumerate(physical)]
D1, D2, D3, z, kL, kR = par
h = [z, Dual(I('.5')) - z, Dual(I('.5'))]
Ds = [D1, D2, D3]


def evaluate(kdual):
    mats = [layer(kdual, h[j], Ds[j]) for j in range(3)]
    state = [Dual(I(1)), kL]
    states = [state]
    for T in mats:
        state = matvec(T, state)
        states.append(state)
    F = kR * state[0] + state[1]
    norms = [normlayer(kdual, h[j], Ds[j], states[j][0], states[j][1]) for j in range(3)]
    N = sum(norms, Dual(I(0)))
    uhalf, uright = states[2][0], states[3][0]
    lam = kdual * kdual
    cL = kL * uhalf / (N * lam)
    cR = kR * uright * uhalf / (N * lam)
    return F, N, uhalf, uright, cL, cR


def interval_pair(x, places=34):
    def outward(endpoint, rounding):
        with localcontext() as ctx:
            ctx.prec = 120
            quantum = Decimal(1).scaleb(-places)
            return format(Decimal(str(mp.mpf(endpoint))).quantize(quantum, rounding=rounding), 'f')
    return [outward(x.a, ROUND_FLOOR), outward(x.b, ROUND_CEILING)]


def interval_newton(n, center_text):
    center = mp.mpf(center_text)
    radius = mp.mpf(DATA['initial_root_radius'])
    K = I([mp.nstr(center - radius, 90), mp.nstr(center + radius, 90)])
    left = evaluate(Dual(I(K.a)))[0].v
    right = evaluate(Dual(I(K.b)))[0].v
    initial_Fk = evaluate(Dual(K, [I(0)] * 6 + [I(1)]))[0].g[6]
    assert not (initial_Fk.a <= 0 <= initial_Fk.b), (n, 'initial F_k interval contains zero', interval_pair(initial_Fk))
    left_neg = left.b < 0
    right_pos = right.a > 0
    left_pos = left.a > 0
    right_neg = right.b < 0
    assert (left_neg and right_pos) or (left_pos and right_neg), (n, 'uniform endpoint signs', interval_pair(left), interval_pair(right))
    history = []
    for it in range(14):
        midpoint = (K.a + K.b) / 2
        Fmid = evaluate(Dual(I(midpoint)))[0].v
        Fk = evaluate(Dual(K, [I(0)] * 6 + [I(1)]))[0].g[6]
        assert not (Fk.a <= 0 <= Fk.b), (n, 'F_k interval contains zero', interval_pair(Fk))
        Nbox = I(midpoint) - Fmid / Fk
        lo = max(K.a, Nbox.a)
        hi = min(K.b, Nbox.b)
        assert lo <= hi, (n, 'empty interval Newton image', interval_pair(K), interval_pair(Nbox))
        Knew = I([lo, hi])
        history.append(interval_pair(Knew))
        if Knew.delta >= K.delta * I('0.999999999999').b:
            K = Knew
            break
        K = Knew
    # Final uniform root existence and uniqueness checks on the refined enclosure.
    Fk_final = evaluate(Dual(K, [I(0)] * 6 + [I(1)]))[0].g[6]
    assert not (Fk_final.a <= 0 <= Fk_final.b), (n, 'final F_k contains zero')
    return K, {'initial_left_F': interval_pair(left), 'initial_right_F': interval_pair(right),
               'initial_F_k': interval_pair(initial_Fk), 'F_k': interval_pair(Fk_final), 'newton_iterations': len(history),
               'newton_history': history}


def sturm_count(n, K):
    y, p = I(1), physical[4]
    zeros_by_layer = []
    phase_rows = []
    for j in range(3):
        sd = iv.sqrt(physical[j])
        A, B = y, p / (K * sd)
        phi = iv.atan2(B, A)
        if phi.b < 0:
            phi = phi + 2 * iv.pi
        elif phi.a < 0:
            raise AssertionError((n, j, 'phase branch crosses zero', interval_pair(phi)))
        # Use the exact interval layer widths from the Q1 physical enclosure.
        hj = [physical[3], I('.5') - physical[3], I('.5')][j]
        q = K * hj / sd
        start, end = -phi, q - phi
        zeros = []
        for m in range(-100, 101):
            threshold = iv.pi / 2 + m * iv.pi
            if start.b < threshold.a and threshold.b < end.a:
                zeros.append(m)
            elif threshold.b <= start.a or threshold.a >= end.b:
                pass
            else:
                raise AssertionError((n, j, m, 'ambiguous phase threshold', interval_pair(start), interval_pair(end), interval_pair(threshold)))
        zeros_by_layer.append(zeros)
        phase_rows.append({'phase_start': interval_pair(start), 'phase_end': interval_pair(end),
                           'phase_advance': interval_pair(q), 'zero_threshold_indices_m': zeros})
        # Propagate the state using the interval eigenfunction equation.
        ss, cc = iv.sin(q), iv.cos(q)
        yn = y * cc + p / (sd * K) * ss
        pn = -sd * K * y * ss + p * cc
        assert not (yn.a <= 0 <= yn.b), (n, j, 'interface displacement contains zero', interval_pair(yn))
        y, p = yn, pn
    count = sum(len(row) for row in zeros_by_layer)
    assert count == n - 1, (n, 'Sturm index', count, zeros_by_layer)
    return count, phase_rows, zeros_by_layer

# Independent pointwise implementation: mpmath.mpf and root-solving, no interval duals.
def mp_eval(k, pars):
    D1m, D2m, D3m, zm, kLm, kRm = pars
    hm = [zm, mp.mpf('.5') - zm, mp.mpf('.5')]
    Dm = [D1m, D2m, D3m]
    y, p = mp.mpf(1), kLm
    states = [(y, p)]
    for hj, dj in zip(hm, Dm):
        sd = mp.sqrt(dj)
        q = k * hj / sd
        ss, cc = mp.sin(q), mp.cos(q)
        y, p = y * cc + p / (sd * k) * ss, -sd * k * y * ss + p * cc
        states.append((y, p))
    F = kRm * y + p
    N = mp.mpf(0)
    for (yj, pj), hj, dj in zip(states, hm, Dm):
        sd = mp.sqrt(dj)
        alpha = k / sd
        q = alpha * hj
        b = pj / (sd * k)
        N += (yj * yj * (hj / 2 + mp.sin(2 * q) / (4 * alpha))
              + b * b * (hj / 2 - mp.sin(2 * q) / (4 * alpha))
              + yj * b * mp.sin(q) ** 2 / alpha)
    uh, ur = states[2][0], states[3][0]
    lam = k * k
    return F, kLm * uh / (N * lam), kRm * ur * uh / (N * lam)


def mp_root(n, pars, center):
    def residual(k):
        return mp_eval(k, pars)[0]
    k0 = mp.mpf(center)
    return mp.findroot(residual, (k0 - mp.mpf('1e-4'), k0 + mp.mpf('1e-4')),
                       solver='secant', tol=mp.mpf('1e-75'), verify=True, maxsteps=40)

def mp_coefficient(n, pars, side, center):
    kroot = mp_root(n, pars, center)
    return mp_eval(kroot, pars)[side]

def mp_eigenvalue(n, pars, center):
    kroot = mp_root(n, pars, center)
    return kroot * kroot


def main():
    t0 = time.time()
    root_data = {}
    modal = {}
    sturm = {}
    centers = DATA['benchmark_roots_k']
    for n in range(5, 47):
        K, root_checks = interval_newton(n, centers[str(n)])
        count, phases, zeros = sturm_count(n, K)
        Fpartial = evaluate(Dual(K))[0]
        Fk = evaluate(Dual(K, [I(0)] * 6 + [I(1)]))[0].g[6]
        assert not (Fk.a <= 0 <= Fk.b)
        dk = [-q / Fk for q in Fpartial.g[:6]]
        F, N, uh, ur, cL, cR = evaluate(Dual(K, dk + [I(0)]))
        assert N.v.a > 0 and N.v.b > 0, (n, 'norm not positive')
        names = ['D1', 'D2', 'D3', 'z', 'kappa_L', 'kappa_R']
        dlambda = [2 * K * q for q in dk]
        modal[str(n)] = {
            'root_k': interval_pair(K),
            'root_lambda': interval_pair(K * K),
            'dlambda': {name: interval_pair(v) for name, v in zip(['D1', 'D2', 'D3', 'z', 'kappa_L', 'kappa_R'], dlambda)},
            'dc_L': {name: interval_pair(v) for name, v in zip(names, cL.g[:6])},
            'dc_R': {name: interval_pair(v) for name, v in zip(names, cR.g[:6])},
            'coefficient': {'c_L': interval_pair(cL.v), 'c_R': interval_pair(cR.v)},
            'normalization_N': interval_pair(N.v),
        }
        root_data[str(n)] = root_checks
        sturm[str(n)] = {'interior_zero_count': count, 'sturm_index': count + 1,
                         'zero_locations_by_layer': zeros, 'phase_intervals': phases}
        if n % 7 == 0 or n == 46:
            print(f'interval modes through {n}/46 complete', flush=True)

    # Independent benchmark point check using 90-digit mpmath.diff on the full pipeline.
    mp.mp.dps = 90
    base = [mp.mpf(25), mp.mpf('.25'), mp.mpf(1), mp.mpf(25) / 66, mp.mpf(4), mp.mpf(4)]
    validation = {}
    checked_coeff = 0
    checked_lambda = 0
    max_abs = mp.mpf(0)
    max_rel = mp.mpf(0)
    for n in range(5, 47):
        center = centers[str(n)]
        validation[str(n)] = {'c_L': {}, 'c_R': {}, 'lambda': {}}
        for side, label in [(1, 'c_L'), (2, 'c_R')]:
            for alpha, name in enumerate(['D1', 'D2', 'D3', 'z', 'kappa_L', 'kappa_R']):
                def f(x, alpha=alpha, side=side, n=n, center=center):
                    pars = list(base)
                    pars[alpha] = x
                    return mp_coefficient(n, pars, side, center)
                value = mp.diff(f, base[alpha], method='step', addprec=35)
                lo, hi = map(mp.mpf, modal[str(n)]['dc_L' if side == 1 else 'dc_R'][name])
                assert lo <= value <= hi, (n, label, name, mp.nstr(value, 50), mp.nstr(lo, 50), mp.nstr(hi, 50))
                width = hi - lo
                abs_margin = min(value - lo, hi - value)
                rel_margin = abs_margin / max(abs(value), mp.mpf('1e-80'))
                max_abs = max(max_abs, abs_margin)
                max_rel = max(max_rel, rel_margin)
                validation[str(n)][label][name] = mp.nstr(value, 55)
                checked_coeff += 1
        validation[str(n)]['lambda'] = {}
        for alpha, name in enumerate(['D1', 'D2', 'D3', 'z', 'kappa_L', 'kappa_R']):
            def fl(x, alpha=alpha, n=n, center=center):
                pars = list(base)
                pars[alpha] = x
                return mp_eigenvalue(n, pars, center)
            value = mp.diff(fl, base[alpha], method='step', addprec=35)
            lo, hi = map(mp.mpf, modal[str(n)]['dlambda'][name])
            assert lo <= value <= hi, (n, 'lambda', name, mp.nstr(value, 50), mp.nstr(lo, 50), mp.nstr(hi, 50))
            validation[str(n)]['lambda'][name] = mp.nstr(value, 55)
            checked_lambda += 1
        if n % 7 == 0 or n == 46:
            print(f'independent mpmath.diff through mode {n}/46; coefficients {checked_coeff}/504, eigenvalues {checked_lambda}/252 checked', flush=True)

    result = {
        'artifact': 'Continuous-Q1 interval enclosures for all six derivatives of left/right modal capture coefficients, modes 5--46',
        'arithmetic': '60-digit mpmath.iv outward interval arithmetic with seven-slot forward-mode interval dual numbers',
        'parameter_box': DATA['parameter_box'],
        'mode_range': [5, 46],
        'root_enclosures': root_data,
        'modal_amplitude_derivatives': modal,
        'sturm_certificates': sturm,
        'benchmark_point_cross_check': {
            'method': 'Independent 90-digit mpmath.diff of the complete root-solving, exact-normalization, and modal-amplitude pipeline at the exact benchmark point.',
            'checked_coefficient_derivative_count': checked_coeff,
            'checked_eigenvalue_derivative_count': checked_lambda,
            'all_reference_values_inside_Q1_intervals': True,
            'reference_values': validation,
        },
        'scope': 'Continuous-Q1 interval enclosures for all 504 derivatives of modes 5--46. Combined with the already archived 48 derivatives for modes 1--4, this completes the finite modal-amplitude derivative block through mode 46. It does not by itself certify the response jet, because the finite-mode time-dependent sums, normalization derivatives, moving threshold, and filtered-curvature bound still need to be assembled.',
        'runtime': {
            'python': sys.version.split()[0], 'mpmath': mp.__version__, 'platform': platform.platform(),
            'execution': 'ChatGPT Linux container', 'interval_precision_decimal_digits': 60,
            'independent_precision_decimal_digits': 90,
            'cpu': next((line.split(':',1)[1].strip() for line in open('/proc/cpuinfo') if line.startswith('model name')), 'unknown'),
            'gpu': 'not used',
            'wall_seconds': round(time.time() - t0, 6),
        },
    }
    # Preserve the complete native output and split it into review-sized, lossless JSON chunks.
    OUT.write_text(json.dumps(result, separators=(',', ':'), ensure_ascii=False) + '\n')
    chunk_records = []
    for start in range(5, 47, 5):
        end = min(start + 4, 46)
        keys = [str(n) for n in range(start, end + 1)]
        chunk_name = f'certify_q1_modal_amplitude_derivatives_modes_{start:02d}_{end:02d}_output.json'
        chunk_path = HERE / chunk_name
        chunk = {
            'artifact': result['artifact'], 'parameter_box': result['parameter_box'],
            'global_mode_range': [5, 46], 'chunk_mode_range': [start, end],
            'arithmetic': result['arithmetic'], 'runtime': result['runtime'],
            'modal_amplitude_derivatives': {k: {
                'root_k': modal[k]['root_k'], 'root_lambda': modal[k]['root_lambda'],
                'dlambda': modal[k]['dlambda'], 'coefficient': modal[k]['coefficient'],
                'normalization_N': modal[k]['normalization_N'],
                'dc_L': modal[k]['dc_L'], 'dc_R': modal[k]['dc_R']} for k in keys},
            'root_enclosures': {k: {
                'initial_left_F': root_data[k]['initial_left_F'],
                'initial_right_F': root_data[k]['initial_right_F'],
                'initial_F_k': root_data[k]['initial_F_k'], 'F_k': root_data[k]['F_k'],
                'newton_iterations': root_data[k]['newton_iterations']} for k in keys},
            'sturm_certificates': {k: {
                'interior_zero_count': sturm[k]['interior_zero_count'],
                'sturm_index': sturm[k]['sturm_index'],
                'zero_locations_by_layer': sturm[k]['zero_locations_by_layer']} for k in keys},
            'benchmark_point_cross_check': {
                'method': result['benchmark_point_cross_check']['method'],
                'checked_coefficient_derivative_count': 12 * len(keys),
                'checked_eigenvalue_derivative_count': 6 * len(keys),
                'all_reference_values_inside_Q1_intervals': True}}
        raw_chunk = json.dumps(chunk, separators=(',', ':'), ensure_ascii=False).encode('utf-8') + b'\n'
        chunk_path.write_bytes(raw_chunk)
        raw_sha = hashlib.sha256(raw_chunk).hexdigest()
        wrapper_name = chunk_name + '.gz.b64.json'
        wrapper_path = HERE / wrapper_name
        compressed = gzip.compress(raw_chunk, compresslevel=9, mtime=0)
        wrapper = {'artifact': 'Lossless gzip/base64 wrapper for a Q1 modal interval output chunk',
                   'original_filename': chunk_name, 'original_sha256': raw_sha,
                   'original_size_bytes': len(raw_chunk), 'compression': 'gzip', 'encoding': 'base64',
                   'payload_base64': base64.b64encode(compressed).decode('ascii')}
        wrapper_bytes = json.dumps(wrapper, separators=(',', ':'), ensure_ascii=False).encode('utf-8') + b'\n'
        wrapper_path.write_bytes(wrapper_bytes)
        chunk_records.append({'path': wrapper_name, 'mode_range': [start, end],
                              'sha256': hashlib.sha256(wrapper_bytes).hexdigest(),
                              'uncompressed_sha256': raw_sha, 'uncompressed_size_bytes': len(raw_chunk)})
    index_obj = {'artifact': 'Index of compressed Q1 modal derivative interval output chunks, modes 5--46',
                 'mode_range': [5, 46], 'coefficient_derivative_count': checked_coeff,
                 'eigenvalue_derivative_count': checked_lambda, 'sturm_mode_count': 42,
                 'compression': 'gzip payload stored as base64 in JSON wrappers; restore with restore_q1_modal_output_chunks.py',
                 'chunks': chunk_records}
    INDEX.write_text(json.dumps(index_obj, indent=2) + '\n')
    source_sha = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    output_sha = hashlib.sha256(OUT.read_bytes()).hexdigest()
    prov = {
        'artifact': result['artifact'], 'repository': 'lm846802297-bit/three-layer-fick-diffusion',
        'branch_target': 'theory/parameter-sensitivity-theorems-2026-12-06',
        'runtime': result['runtime'], 'source_sha256': source_sha,
        'input_sha256': INPUT_SHA256, 'native_output_sha256': output_sha,
        'output_index_sha256': hashlib.sha256(INDEX.read_bytes()).hexdigest(),
        'archived_output_chunks': chunk_records,\n        'native_json_chunk_sha256': {row['path'].replace('.gz.b64.json',''): row['uncompressed_sha256'] for row in chunk_records},
        'interval_precision_decimal_digits': 60,
        'independent_validation_precision_decimal_digits': 90,
        'checked_coefficient_derivative_count': checked_coeff,
        'checked_eigenvalue_derivative_count': checked_lambda,
        'sturm_modes_certified': 42,
        'root_branches_certified': 42,
        'status': 'PASS' if checked_coeff == 504 and checked_lambda == 252 else 'FAIL',
        'scope': result['scope'],
    }
    PROV.write_text(json.dumps(prov, indent=2) + '\n')
    print('SOURCE_SHA256', source_sha)
    print('INPUT_SHA256', INPUT_SHA256)
    print('OUTPUT_SHA256', output_sha)
    for row in chunk_records:
        print('CHUNK_SHA256', row['path'], row['sha256'])
    print('INDEX_SHA256', prov['output_index_sha256'])
    print('VALIDATION coefficients', checked_coeff, 'eigenvalue derivatives', checked_lambda, 'all enclosed')
    print('PROVENANCE', PROV)

if __name__ == '__main__':
    main()
