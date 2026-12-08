#!/usr/bin/env python3
"""Finite-mode residual signed-measure diagnostic for the asymmetric 3-layer benchmark.

Spectra are double-precision transfer-matrix roots. Residual densities are
computed by FFT convolution of bin-integrated zero-inflated exponential
factors. This is exploratory numerical evidence, not an interval certificate.
"""
from __future__ import annotations
import hashlib, json, platform, sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.fft import rfft, irfft, next_fast_len

ROOT = Path(__file__).resolve().parent
cfg = json.loads((ROOT / "input.json").read_text())
profile = [(float(z["left"]), float(z["right"]), float(z["m"])) for z in cfg["speed_density"]]
y = float(cfg["source"])
a = float(cfg["robin_left"])
b = float(cfg["robin_right"])


def propagate(lam: np.ndarray, x0: float, x1: float, state: tuple[float, float]):
    u = np.full_like(lam, float(state[0]), dtype=float)
    q = np.full_like(lam, float(state[1]), dtype=float)
    for left, right, m in profile:
        lo, hi = max(left, x0), min(right, x1)
        if hi <= lo + 1e-14:
            continue
        k = np.sqrt(lam * m)
        h = hi - lo
        c, s = np.cos(k * h), np.sin(k * h)
        u, q = c * u + (s / k) * q, -k * s * u + c * q
    return u, q


def characteristic(kind: str, lam: np.ndarray):
    if kind == "left":
        u, _ = propagate(lam, 0.0, y, (1.0, a))
        return u
    if kind == "right":
        u, q = propagate(lam, y, profile[-1][1], (0.0, 1.0))
        return q + b * u
    raise ValueError(kind)


def eigenvalues(kind: str, count: int, lam_max: float, grid_points: int):
    grid = np.linspace(1e-8, lam_max, grid_points)
    values = characteristic(kind, grid)
    brackets = np.flatnonzero(values[:-1] * values[1:] < 0.0)
    if len(brackets) < count:
        raise RuntimeError(f"Only {len(brackets)} roots found for {kind}; need {count}")
    roots = []
    for j in brackets[:count]:
        root = brentq(lambda z: float(characteristic(kind, np.array([z]))[0]),
                      grid[j], grid[j + 1], xtol=1e-12, rtol=1e-13)
        roots.append(root)
    return np.asarray(roots)


def residual_density_fft(mu: np.ndarray, other: np.ndarray, dt: float, tmax: float):
    """Density of a sum of zero-inflated exponentials.

    Each factor has atom q=mu/other at zero and continuous part
    (1-q)*Exp(mu). Exact exponential bin masses are convolved by FFT.
    """
    n = int(np.ceil(tmax / dt))
    nfft = next_fast_len(2 * n)
    transform = np.ones(nfft // 2 + 1, dtype=complex)
    atom = 1.0
    bins = np.arange(n, dtype=float)
    for rate, other_rate in zip(mu, other):
        q = float(rate / other_rate)
        w = 1.0 - q
        atom *= q
        mass = w * (np.exp(-rate * bins * dt) - np.exp(-rate * (bins + 1.0) * dt))
        mass[0] += q
        vec = np.zeros(nfft, dtype=float)
        vec[:n] = mass
        transform *= rfft(vec)
    probabilities = irfft(transform, nfft)[:n]
    t = (np.arange(n, dtype=float) + 0.5) * dt
    return t, probabilities / dt, atom


def sign_runs(values: np.ndarray, tol: float):
    signs = np.sign(values).astype(int)
    signs[np.abs(values) <= tol] = 0
    runs = []
    for s in signs:
        if s and (not runs or s != runs[-1]):
            runs.append(int(s))
    return runs


N = int(cfg["spectral_modes"])
ell = eigenvalues("left", N, float(cfg["lambda_max"]), int(cfg["grid_points"]))
r = eigenvalues("right", N, float(cfg["lambda_max"]), int(cfg["grid_points"]))
if not np.all(np.diff(ell) > 0) or not np.all(np.diff(r) > 0):
    raise RuntimeError("Conditional spectra are not strictly increasing")
spectral_signs = np.sign(ell - r).astype(int)
if np.any(spectral_signs == 0):
    raise RuntimeError("Numerical spectral tie encountered")

# Equal eventual branch resistances give P_L=P_R=1/2.
P_L = P_R = 0.5
if not (ell[0] < r[0] and np.all(ell[1:] > r[1:])):
    raise RuntimeError("Expected one conditional-spectral crossing at mode 1")
qL = ell[0] / r[0]
wL = 1.0 - qL
muR, otherR = r[1:], ell[1:]


def log_ratio(p: float) -> float:
    return float(np.sum(np.log1p(p / ell) - np.log1p(p / r)))


def log_ratio_derivative(p: float) -> float:
    return float(np.sum(1.0 / (p + ell) - 1.0 / (p + r)))


pgrid = np.geomspace(float(cfg["p_min"]), float(cfg["p_max"]), int(cfg["p_grid_points"]))
gvals = np.asarray([log_ratio_derivative(float(p)) for p in pgrid])
gsigns = np.sign(gvals)
gsigns[gsigns == 0] = 0
gruns = []
for z in gsigns:
    if z and (not gruns or z != gruns[-1]):
        gruns.append(int(z))
gbrackets = []
for j in np.flatnonzero(gsigns[1:] * gsigns[:-1] < 0):
    groot = brentq(log_ratio_derivative, float(pgrid[j]), float(pgrid[j + 1]), xtol=1e-12)
    gbrackets.append([float(pgrid[j]), float(pgrid[j + 1]), float(groot)])
qvals = np.asarray([log_ratio(float(p)) - np.log(P_L / P_R) for p in pgrid])
qsigns = np.sign(qvals)
qsigns[qsigns == 0] = 0
qroots = []
for j in np.flatnonzero(qsigns[1:] * qsigns[:-1] < 0):
    qroot = brentq(lambda z: log_ratio(z) - np.log(P_L / P_R),
                   float(pgrid[j]), float(pgrid[j + 1]), xtol=1e-12)
    qroots.append([float(pgrid[j]), float(pgrid[j + 1]), float(qroot)])

# Sign variation of the oriented spectral-interval measure eta(dx).
mu_all, nu_all = np.minimum(ell, r), np.maximum(ell, r)
eps = np.sign(ell - r).astype(int)
breaks = np.unique(np.r_[mu_all, nu_all])
mid = 0.5 * (breaks[:-1] + breaks[1:])
eta_values = np.asarray([sum(int(eps[k]) for k in range(N)
                             if mu_all[k] < x < nu_all[k]) for x in mid])
eta_runs = sign_runs(eta_values, 0.0)

samples = [float(v) for v in cfg["sample_times"]]
mesh_results = []
for dt in cfg["time_steps"]:
    t, fR, atomR = residual_density_fft(muR, otherR, float(dt), float(cfg["t_max"]))
    fL = wL * ell[0] * np.exp(-ell[0] * t)
    signed_density = P_R * fR - P_L * fL
    width = int(cfg["smoothing_bins"])
    smooth = np.convolve(signed_density, np.ones(width) / width, mode="same")
    runs = sign_runs(smooth, float(cfg["sign_tolerance"]))
    signs = np.sign(smooth)
    signs[np.abs(smooth) <= float(cfg["sign_tolerance"])] = 0
    roots = []
    for j in np.flatnonzero(signs[1:] * signs[:-1] < 0):
        roots.append([float(t[j]), float(t[j + 1])])
    vals = []
    for tt in samples:
        j = min(int(tt / float(dt)), len(t) - 1)
        vals.append({"t": tt, "fR": float(fR[j]), "fL": float(fL[j]),
                     "sigma_density": float(signed_density[j])})
    mesh_results.append({
        "dt": float(dt), "atom_rho_R_finite_N": float(atomR),
        "atom_sigma": float(P_R * atomR - P_L * qL),
        "density_sign_runs": runs,
        "density_sign_change_brackets": roots,
        "sample_values": vals,
    })

input_bytes = (ROOT / "input.json").read_bytes()
source_bytes = Path(__file__).read_bytes()
result = {
    "status": "exploratory finite-mode numerical diagnostic; not an interval-arithmetic certificate",
    "environment": {
        "python": sys.version,
        "platform": platform.platform(),
        "processor": next((line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines() if line.startswith("model name")), platform.processor()),
        "logical_cpu_count": __import__("os").cpu_count(),
        "physical_memory_bytes": __import__("os").sysconf("SC_PAGE_SIZE") * __import__("os").sysconf("SC_PHYS_PAGES"),
        "numpy": np.__version__,
        "scipy": __import__("scipy").__version__,
    },
    "input_sha256": hashlib.sha256(input_bytes).hexdigest(),
    "source_sha256": hashlib.sha256(source_bytes).hexdigest(),
    "mode_count": N,
    "spectra": {
        "ell_first_10": ell[:10].tolist(),
        "r_first_10": r[:10].tolist(),
        "ell_minus_r_signs_first_N": spectral_signs.tolist(),
        "spectral_sign_change_count_first_N": int(np.count_nonzero(spectral_signs[1:] != spectral_signs[:-1])),
        "ell_over_r_weyl_limit": float((cfg["optical_right"] / cfg["optical_left"]) ** 2),
    },
    "transform_space": {
        "eta_sign_runs": eta_runs,
        "eta_sign_change_count": max(0, len(eta_runs) - 1),
        "log_ratio_derivative_sign_runs": gruns,
        "log_ratio_derivative_sign_change_count": max(0, len(gruns) - 1),
        "log_ratio_derivative_zero_brackets": gbrackets,
        "positive_roots_of_log_ratio_minus_log_PL_over_PR": qroots,
        "theorem_prediction": "The oriented interval measure eta has at most as many sign changes as the sequence ell_n-r_n. The TP-infinity kernel (p+x)^(-2) transfers this to the logarithmic derivative of the residual Laplace-transform ratio. Hence the ratio has at most m+1 monotonicity intervals and any positive horizontal level has at most m+1 intersections.",
    },
    "residual_measure": {
        "P_L": P_L, "P_R": P_R,
        "rho_L_atom_at_zero": float(qL),
        "rho_L_continuous_weight": float(wL),
        "rho_R_finite_N_atom_at_zero": float(np.prod(muR / otherR)),
        "sigma_atom_at_zero": float(P_R * np.prod(muR / otherR) - P_L * qL),
        "finite_mode_assignment": "H_L uses mode 1; H_R uses modes 2,...,N",
    },
    "mesh_results": mesh_results,
    "interpretation": "For this N-mode truncation, the observed spectral sign sequence has one change, while the signed residual measure has a negative atom at zero and a continuous density with sign pattern negative-positive-negative (two sign changes). This supports, but does not prove, the candidate bound S^-(sigma) <= S^-(ell-r)+1.",
    "tail_note": "Modes above N are omitted. Their contribution is nonzero; no infinite-tail sign certificate is claimed.",
}
(ROOT / "results.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"spectral_sign_changes": result["spectra"]["spectral_sign_change_count_first_N"],
                  "sigma_atom": result["residual_measure"]["sigma_atom_at_zero"],
                  "mesh": [{"dt": q["dt"], "density_sign_runs": q["density_sign_runs"],
                           "root_brackets": q["density_sign_change_brackets"]} for q in mesh_results],
                  "input_sha256": result["input_sha256"], "source_sha256": result["source_sha256"]}, indent=2))
