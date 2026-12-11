#!/usr/bin/env python3
"""Six-parameter Q1 optical constants, certified with mpmath.iv.

The script reuses the frozen Q1 physical box and encloses the first full,
left Dirichlet-Robin, and right Dirichlet-Robin spectral roots.  It does not
recompute the 46-mode response-jet data.
"""
from __future__ import annotations
import json, hashlib, platform, sys, time
from pathlib import Path
import mpmath as mp

mp.mp.dps = 100
iv = mp.iv
iv.dps = 60
I = iv.mpf

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "q1_optical_constants_input.json"
DATA = json.loads(INPUT.read_text())


def box(pair):
    return I([str(pair[0]), str(pair[1])])


def as_pair(x):
    return [mp.nstr(mp.mpf(x.a), 45), mp.nstr(mp.mpf(x.b), 45)]


def strict_positive(x):
    return x.a > 0


def strict_negative(x):
    return x.b < 0


class Dual:
    __slots__ = ("v", "d")
    def __init__(self, v, d=None):
        self.v = v
        self.d = I(0) if d is None else d
    def __add__(a, b):
        b = coerce(b)
        return Dual(a.v + b.v, a.d + b.d)
    __radd__ = __add__
    def __neg__(a):
        return Dual(-a.v, -a.d)
    def __sub__(a, b):
        return a + (-coerce(b))
    def __rsub__(a, b):
        return coerce(b) + (-a)
    def __mul__(a, b):
        b = coerce(b)
        return Dual(a.v*b.v, a.d*b.v + a.v*b.d)
    __rmul__ = __mul__
    def __truediv__(a, b):
        b = coerce(b)
        return Dual(a.v/b.v, (a.d*b.v-a.v*b.d)/(b.v*b.v))
    def __rtruediv__(a, b):
        return coerce(b)/a
    def __pow__(a, n):
        if n == 0:
            return Dual(I(1))
        return Dual(a.v**n, n*a.v**(n-1)*a.d)


def coerce(x):
    return x if isinstance(x, Dual) else Dual(I(x))


def dsin(x):
    return Dual(iv.sin(x.v), iv.cos(x.v)*x.d)


def dcos(x):
    return Dual(iv.cos(x.v), -iv.sin(x.v)*x.d)


def dsqrt(x):
    r = iv.sqrt(x.v)
    return Dual(r, x.d/(2*r))


def layer(k, h, d, y, p):
    sd = dsqrt(Dual(d))
    q = k*h/sd
    s, c = dsin(q), dcos(q)
    return c*y + s*p/(sd*k), -sd*k*s*y + c*p


# Q1 physical box.
PB = DATA["parameter_box"]
D1, D2, D3 = (box(PB[k]) for k in ("D1", "D2", "D3"))
z = box(PB["z"])
kL, kR = box(PB["kappa_L"]), box(PB["kappa_R"])
h1, h2, h3 = z, I("0.5")-z, I("0.5")


def characteristic(kind, kval):
    k = Dual(kval, I(1))
    if kind == "G":
        y, p = Dual(I(1)), Dual(kL)
        y, p = layer(k, h1, D1, y, p)
        y, p = layer(k, h2, D2, y, p)
        y, p = layer(k, h3, D3, y, p)
        f = Dual(kR)*y + p
    elif kind == "L":
        y, p = Dual(I(1)), Dual(kL)
        y, p = layer(k, h1, D1, y, p)
        y, p = layer(k, h2, D2, y, p)
        f = y
    elif kind == "B":
        y, p = Dual(I(0)), Dual(I(1))
        y, p = layer(k, h3, D3, y, p)
        f = Dual(kR)*y + p
    else:
        raise ValueError(kind)
    return f


def root_certificate(name):
    lam_bracket = box(DATA["lambda_brackets"][name])
    K = iv.sqrt(lam_bracket)
    lo, hi = I(K.a), I(K.b)
    flo = characteristic(name, lo).v
    fhi = characteristic(name, hi).v
    fk = characteristic(name, K).d
    if not (strict_positive(fk) or strict_negative(fk)):
        raise RuntimeError(f"{name}: derivative interval contains zero: {fk}")
    if not ((strict_negative(flo) and strict_positive(fhi)) or
            (strict_positive(flo) and strict_negative(fhi))):
        raise RuntimeError(f"{name}: endpoint signs not uniform: {flo}, {fhi}")
    mid = (mp.mpf(K.a) + mp.mpf(K.b))/2
    fm = characteristic(name, I(mp.nstr(mid, 90))).v
    N = I(mp.nstr(mid, 90)) - fm/fk
    Nlo, Nhi = max(mp.mpf(K.a), mp.mpf(N.a)), min(mp.mpf(K.b), mp.mpf(N.b))
    if Nlo > Nhi:
        raise RuntimeError(f"{name}: empty interval-Newton intersection")
    Knew = I([mp.nstr(Nlo, 90), mp.nstr(Nhi, 90)])
    fk_new = characteristic(name, Knew).d
    if not (strict_positive(fk_new) or strict_negative(fk_new)):
        raise RuntimeError(f"{name}: contracted derivative interval contains zero")
    lam_new = Knew**2
    return {
        "k_interval": as_pair(Knew),
        "lambda_interval": as_pair(lam_new),
        "input_lambda_bracket": DATA["lambda_brackets"][name],
        "left_endpoint_F": as_pair(flo),
        "right_endpoint_F": as_pair(fhi),
        "F_k_interval": as_pair(fk_new),
        "interval_newton_image": as_pair(N),
        "endpoint_signs_uniform": True,
        "derivative_excludes_zero": True,
        "newton_image_intersects_bracket": True,
    }


def main():
    t0 = time.time()
    roots = {name: root_certificate(name) for name in ("G", "B", "L")}
    gammaL = kL/iv.sqrt(D1)
    gammaR = kR/iv.sqrt(D3)
    L1 = 2*z/iv.sqrt(D1)
    L2 = 2*(I("0.5")-z)/iv.sqrt(D2)
    L3 = I(1)/iv.sqrt(D3)
    out = {
        "status": "PASS_Q1_OPTICAL_CONSTANTS_INTERVAL_NEWTON",
        "parameter_box": PB,
        "spectral_constants": {
            "G_lambda1": roots["G"]["lambda_interval"],
            "B_right_DR": roots["B"]["lambda_interval"],
            "L_left_DR": roots["L"]["lambda_interval"],
        },
        "roots": roots,
        "boundary_impedances": {
            "gamma_L": as_pair(gammaL),
            "gamma_R": as_pair(gammaR),
        },
        "optical_path_lengths": {
            "L1": as_pair(L1), "L2": as_pair(L2), "L3": as_pair(L3),
            "ell_X": as_pair((L1+L2)/2),
            "ell_T": as_pair(L3/2),
        },
        "runtime": {
            "environment": "ChatGPT Linux container",
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "mpmath": mp.__version__,
            "interval_backend": "mpmath.iv",
            "interval_digits": iv.dps,
            "cpu": next((x.split(":",1)[1].strip() for x in open("/proc/cpuinfo") if x.startswith("model name")), "not exposed"),
            "gpu": "not used",
            "wall_seconds": time.time()-t0,
        },
    }
    out["input_sha256"] = hashlib.sha256(INPUT.read_bytes()).hexdigest()
    output = ROOT/"q1_optical_constants_output.json"
    output.write_text(json.dumps(out, indent=2)+"\n")
    out["output_sha256"] = hashlib.sha256(output.read_bytes()).hexdigest()
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
