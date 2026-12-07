#!/usr/bin/env python3
"""Q1 six-dimensional short-time curvature interval cover.

This driver evaluates the corrected CDF transfer factor on the fixed Gaussian
contour, with every physical parameter enclosed by the Q1 outward box.  The
46-mode spectral archive is not touched.  The output is a native per-panel
interval ledger and an aggregate PASS/FAIL record.
"""
from __future__ import annotations
import argparse, json, hashlib, math, platform, sys, time
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
from concurrent.futures import ProcessPoolExecutor
from functools import partial
from fractions import Fraction as F
from pathlib import Path
import mpmath as mp

mp.mp.dps = 100
iv = mp.iv
iv.dps = 60
I = iv.mpf
ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "q1_optical_constants_input.json"
CONST = ROOT / "q1_optical_constants_output.json"
DATA = json.loads(INPUT.read_text())
OPT = json.loads(CONST.read_text())

STEP = F(1,24)
CUTOFF = 8
NODES = int(CUTOFF/float(STEP)) + 1
START = F(3,2000)
END = F(1,40)
PANELS = 169


def ivbox(pair):
    return I([str(pair[0]), str(pair[1])])


def outward_decimal(v, digits, rounding):
    with localcontext() as ctx:
        ctx.prec = 140
        d = Decimal(mp.nstr(mp.mpf(v), 110))
        if not d:
            return "0"
        quantum = Decimal(1).scaleb(d.adjusted() - digits + 1)
        return format(d.quantize(quantum, rounding=rounding), "f")


def ivstr(x, digits=42):
    return [outward_decimal(x.a, digits, ROUND_FLOOR),
            outward_decimal(x.b, digits, ROUND_CEILING)]


def rat(x):
    if isinstance(x, F):
        return I(mp.mpf(x.numerator)/x.denominator)
    return I(str(x))


def frac_decimal(x, digits=80):
    if isinstance(x, F):
        return mp.nstr(mp.mpf(x.numerator)/x.denominator, digits)
    return mp.nstr(mp.mpf(x), digits)


def as_interval(a, b):
    return I([frac_decimal(a), frac_decimal(b)])


PB = DATA["parameter_box"]
D1, D2, D3 = (ivbox(PB[k]) for k in ("D1", "D2", "D3"))
zp = ivbox(PB["z"])
kL, kR = ivbox(PB["kappa_L"]), ivbox(PB["kappa_R"])
sD1, sD2, sD3 = iv.sqrt(D1), iv.sqrt(D2), iv.sqrt(D3)
gammaL = kL/sD1
gammaR = kR/sD3
r12 = (sD1-sD2)/(sD1+sD2)
r23 = (sD2-sD3)/(sD2+sD3)
L1 = 2*zp/sD1
L2 = 2*(I("0.5")-zp)/sD2
L3 = I(1)/sD3
ellX = (L1+L2)/2
ellT = L3/2
G = ivbox(OPT["spectral_constants"]["G_lambda1"])
B = ivbox(OPT["spectral_constants"]["B_right_DR"])
L = ivbox(OPT["spectral_constants"]["L_left_DR"])

# Uniform Gaussian trapezoid alias and tail envelope.  The 1e-6 moment radius
# is the outward envelope used in the Q1 panel calculation.
a = rat(F(1,3))
strip_norm = I(10**4) * I(12**9) * 2 * iv.exp(a*a + rat(F(9,64)))
alias = 2*strip_norm/(iv.exp(2*iv.pi*a*I(24))-1)
tail = 2*I(10**4)*I(12**9)*iv.exp(-I(CUTOFF**2)+rat(F(3*CUTOFF,4)))/(2*I(CUTOFF)-rat(F(3,4)))
QUAD_ERROR = alias + tail
MOMENT_RADIUS = I("1e-6")
ERROR = I(["-1e-6", "1e-6"])

POLY = {
    0: [(0, I(1))],
    1: [(0, I("-0.5"))],
    2: [(0, I("0.75")), (2, I(-2))],
    3: [(0, I("-1.875")), (2, I(9))],
    4: [(0, I("6.5625")), (2, I(-45)), (4, I(12))],
}

GAUSS_NODES = []
for j in range(int(CUTOFF/float(STEP))+1):
    y = rat(F(j,24))
    weight = iv.exp(-y*y)*(1 if j == 0 else 2)/(iv.sqrt(iv.pi)*I(24))
    GAUSS_NODES.append((y, weight))


def transfer(theta, p, speed):
    """Q1 CDF transfer factor; theta=0 is X, theta=1 is T."""
    h = speed/p
    h2 = h*h
    w = (1-gammaL*h)/(1+gammaL*h)
    v = (1-gammaR*h)/(1+gammaR*h)
    e1 = iv.exp(-L1*p/speed)
    e2 = iv.exp(-L2*p/speed)
    e3 = iv.exp(-L3*p/speed)
    x = w*e1
    n1 = 1-r12*x
    v2 = (x-r12)/n1*e2
    one_minus_r23_v2 = 1-r23*v2
    right_reflection = (v2-r23)/one_minus_r23_v2
    ve3 = v*e3
    nfull = n1*one_minus_r23_v2*(1-right_reflection*ve3)
    xfactor = (1+G*h2)*(1+ve3)/((1+gammaL*h)*(1+B*h2)*nfull)
    zfactor = (1-(gammaR-gammaL)*h/(1+gammaR*h))
    zfactor *= (1+(B-L)*h2/(1+L*h2))
    zfactor *= n1*(1+v2)/(1-ve3)
    return xfactor if theta == 0 else zfactor*xfactor, {
        "n1": n1, "one_minus_r23_v2": one_minus_r23_v2,
        "right_denominator": 1-right_reflection*ve3,
        "nfull": nfull, "den_gamma": 1+gammaL*h,
        "den_GammaR": 1+gammaR*h, "den_B": 1+B*h2,
        "den_L": 1+L*h2, "den_ve3": 1-ve3,
    }


def moments(theta, d, t):
    beta = d*d/4
    u = d/(2*iv.sqrt(t))
    speed = iv.sqrt(t)
    J = [sum((coef*u**power for power,coef in POLY[k]), I(0)) for k in range(5)]
    den_mins = {k: mp.inf for k in ("n1", "one_minus_r23_v2", "right_denominator", "nfull", "den_gamma", "den_GammaR", "den_B", "den_L", "den_ve3")}
    transfer_abs = I(0)
    for y, weight in GAUSS_NODES:
        p = iv.mpc(u, y)
        T, dens = transfer(theta, p, speed)
        for key, value in dens.items():
            mod2 = value.real*value.real + value.imag*value.imag
            lower_mod = iv.sqrt(mod2).a
            den_mins[key] = min(den_mins[key], mp.mpf(lower_mod))
        mod2T = T.real*T.real + T.imag*T.imag
        transfer_abs = max(transfer_abs, iv.sqrt(mod2T))
        inc = weight*(T-1)
        H = iv.mpc(-y*y, 2*u*y)
        for k in range(5):
            J[k] += inc.real
            inc *= H
    J = [x+ERROR for x in J]
    if not (J[0].a > 0):
        raise ArithmeticError(f"J0 not positive: {J[0]}")
    m = [x/J[0] for x in J]
    k2 = m[2]-m[1]**2
    k3 = m[3]-3*m[1]*m[2]+2*m[1]**3
    k4 = m[4]-4*m[1]*m[3]-3*m[2]**2+12*m[1]**2*m[2]-6*m[1]**4
    aa = m[1]+I("0.5")
    bb = k2+2*u*u-I("0.5")
    cc = k3-6*u*u+1
    d4 = k4+24*u*u-3
    return beta, u, aa, bb, cc, d4, J, den_mins, transfer_abs


def component(theta, t, d, lam):
    beta,u,aa,bb,cc,d4,J,den_mins,transfer_abs = moments(theta,d,t)
    zz = -t/(2*beta)+lam*t*t/beta+t*aa/beta
    zp1 = -1/(2*beta)+2*lam*t/beta+(2*aa+bb)/beta
    zpp = 2*lam/beta+(2*aa+4*bb+cc)/(beta*t)
    zppp = (6*bb+6*cc+d4)/(beta*t*t)
    if not (1+zz).a > 0:
        raise ArithmeticError(f"1+z not positive: {1+zz}")
    phi = zpp/(1+zz)-(zp1/(1+zz))**2
    phi_prime = zppp/(1+zz)-3*zp1*zpp/(1+zz)**2+2*zp1**3/(1+zz)**3
    hshift = beta/(t*t)*(1+zz)
    return phi, {"J0":J[0], "a":aa, "b":bb, "c":cc, "d4":d4,
                 "one_plus_z":1+zz, "z":zz, "zprime":zp1,
                 "zsecond":zpp, "zthird":zppp, "phi_prime":phi_prime,
                 "hshift":hshift, "denominators":den_mins,
                 "transfer_abs_upper":transfer_abs}


def one_panel(aq, bq, index):
    mid = (aq+bq)/2
    tm = as_interval(mid, mid)
    ti = as_interval(aq, bq)
    phiTm, diagTm = component(1, tm, ellT, L)
    phiXm, diagXm = component(0, tm, ellX, B)
    betaT = ellT*ellT/4
    betaX = ellX*ellX/4
    delta_m = 2*(betaT-betaX)/(tm**3)+(diagXm["b"]-diagTm["b"])/(tm*tm)
    rem_m = phiTm-phiXm
    gtt_mid = -delta_m+rem_m

    phiT, diagT = component(1, ti, ellT, L)
    phiX, diagX = component(0, ti, ellX, B)
    delta = 2*(betaT-betaX)/(ti**3)+(diagX["b"]-diagT["b"])/(ti*ti)
    delta_prime = -6*(betaT-betaX)/(ti**4)+(diagX["c"]-diagT["c"])/(ti**3)
    remainder = phiT-phiX
    remainder_prime = diagT["phi_prime"]-diagX["phi_prime"]
    gtt_prime = -delta_prime+remainder_prime
    M = max(abs(mp.mpf(gtt_prime.a)),abs(mp.mpf(gtt_prime.b)))
    half_width = mp.mpf((bq-aq).numerator)/mp.mpf((bq-aq).denominator)/2
    rad = M*half_width
    gtt_cover = I([mp.nstr(mp.mpf(gtt_mid.a)-rad,70),mp.nstr(mp.mpf(gtt_mid.b)+rad,70)])
    if not gtt_cover.b < 0:
        raise ArithmeticError(f"panel {index} did not pass: gtt cover={gtt_cover}; midpoint={gtt_mid}; gttprime={gtt_prime}")
    return {
        "panel": index,
        "t": [str(aq), str(bq)],
        "midpoint": str(mid),
        "gtt_mid": ivstr(gtt_mid, 45),
        "gtt_prime_interval": ivstr(gtt_prime, 45),
        "mean_value_radius": outward_decimal(rad, 35, ROUND_CEILING),
        "gtt": ivstr(gtt_cover, 45),
        "Delta_interval": ivstr(delta, 45),
        "R_remainder_interval": ivstr(remainder, 45),
        "h_T_minus_alpha": ivstr(diagT["hshift"], 35),
        "h_X_plus_beta": ivstr(diagX["hshift"], 35),
        "J0_T": ivstr(diagT["J0"], 35),
        "J0_X": ivstr(diagX["J0"], 35),
        "denominator_modulus_lower_T": {k:outward_decimal(v,25,ROUND_FLOOR) for k,v in diagT["denominators"].items()},
        "denominator_modulus_lower_X": {k:outward_decimal(v,25,ROUND_FLOOR) for k,v in diagX["denominators"].items()},
        "transfer_abs_upper_T": ivstr(diagT["transfer_abs_upper"], 25),
        "transfer_abs_upper_X": ivstr(diagX["transfer_abs_upper"], 25),
        "pass": True,
    }


def compute_index(i, panels):
    a=START+(END-START)*i/panels
    b=START+(END-START)*(i+1)/panels
    return one_panel(a,b,i)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--count", type=int, default=PANELS)
    ap.add_argument("--panels", type=int, default=PANELS)
    ap.add_argument("--workers", type=int, default=1)
    args=ap.parse_args()
    if args.start<0 or args.count<1 or args.start+args.count>args.panels:
        raise ValueError("invalid panel slice")
    t0=time.time()
    indices=list(range(args.start,args.start+args.count))
    if args.workers <= 1:
        rows=[]
        for i in indices:
            rows.append(compute_index(i,args.panels))
            if (i+1)%10==0 or i+1==args.start+args.count:
                print(f"accepted panel {i+1}/{args.panels}",flush=True)
    else:
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            rows=list(pool.map(partial(compute_index,panels=args.panels),indices))
        print(f"accepted {len(rows)} panels with {args.workers} workers",flush=True)
    out={
      "status":"PASS_Q1_SHORT_TIME_GTT_PANEL_SLICE",
      "domain":{"t_lower":str(START),"t_upper":str(END),"panels":args.panels,
                "panel_width":str((END-START)/args.panels)},
      "slice":{"start":args.start,"count":args.count},
      "accepted_panels":len(rows),"failed_panels":0,
      "maximum_gtt_upper":max(mp.mpf(r["gtt"][1]) for r in rows).__str__(),
      "minimum_gtt_lower":min(mp.mpf(r["gtt"][0]) for r in rows).__str__(),
      "quadrature":{"step":"1/24","cutoff":8,"nodes":len(GAUSS_NODES),
                    "alias_tail_upper":mp.nstr(QUAD_ERROR.b,35),
                    "symmetric_moment_error_radius":"1e-6"},
      "runtime":{"python":sys.version.split()[0],"mpmath":mp.__version__,
                 "interval_backend":"mpmath.iv","interval_digits":iv.dps,
                 "platform":platform.platform(),"gpu":"not used", "workers":args.workers,
                 "wall_seconds":time.time()-t0},
      "input_sha256":hashlib.sha256(INPUT.read_bytes()).hexdigest(),
      "optical_constants_output_sha256":hashlib.sha256(CONST.read_bytes()).hexdigest(),
      "panel_data":rows,
    }
    target=ROOT/f"q1_short_time_gtt_panel_slice_{args.start:03d}_{args.start+args.count:03d}.json"
    target.write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps({k:v for k,v in out.items() if k!="panel_data"},indent=2))

if __name__=="__main__":
    main()
