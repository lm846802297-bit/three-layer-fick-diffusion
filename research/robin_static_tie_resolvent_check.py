"""Direct transfer-resolvent check of the kappa=4 static-tie threshold.

This check uses the exact layer transfer matrices and inverse Laplace transforms;
it does not use the finite modal residue arrays or the PR5 CDF-moment support.
The overall positive normalization of the transform cancels in f_T/F_T.
"""
import json
import platform
import sys
from pathlib import Path

import mpmath as mp

mp.mp.dps = 65
KAPPA = mp.mpf(4)
LAYERS = [
    (mp.mpf(25) / 66, mp.mpf(1) / 5),
    (mp.mpf(4) / 33, mp.mpf(2)),
    (mp.mpf(1) / 2, mp.mpf(1)),
]


def oscillatory_propagate(k, nlayer=3):
    """Propagate (y, D y'/k) from a Robin wall to the midpoint or other end."""
    y, flux_scaled = mp.mpf(1), KAPPA / k
    midpoint = None
    for i, (width, inv_speed) in enumerate(LAYERS[:nlayer]):
        a, b = y, inv_speed * flux_scaled
        phase = k * width * inv_speed
        cs, sn = mp.cos(phase), mp.sin(phase)
        y = a * cs + b * sn
        flux_scaled = (b * cs - a * sn) / inv_speed
        if i == 1:
            midpoint = y
    return k * flux_scaled + KAPPA * y, midpoint


def hyperbolic_layer(s, width, inv_speed):
    q = mp.sqrt(s)
    phase = width * inv_speed * q
    return (
        (mp.cosh(phase), inv_speed * mp.sinh(phase) / q),
        (q * mp.sinh(phase) / inv_speed, mp.cosh(phase)),
    )


def matmul(A, B):
    return tuple(
        tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2))
        for i in range(2)
    )


def left_state(s):
    M = matmul(
        hyperbolic_layer(s, LAYERS[1][0], LAYERS[1][1]),
        hyperbolic_layer(s, LAYERS[0][0], LAYERS[0][1]),
    )
    return M[0][0] + KAPPA * M[0][1], M[1][0] + KAPPA * M[1][1]


def right_state(s):
    q = mp.sqrt(s)
    phase = q / 2
    return (
        mp.cosh(phase) + KAPPA * mp.sinh(phase) / q,
        q * mp.sinh(phase) + KAPPA * mp.cosh(phase),
    )


def right_wall_resolvent(z):
    yL, pL = left_state(z)
    yR, pR = right_state(z)
    return 8 * yL / (pL * yR + yL * pR)


def main():
    k1 = mp.findroot(lambda k: oscillatory_propagate(k)[0], (mp.mpf("2.3"), mp.mpf("2.5")))
    k2 = mp.findroot(lambda k: oscillatory_propagate(k)[0], (mp.mpf("3.9"), mp.mpf("4.0")))
    kL = mp.findroot(lambda k: oscillatory_propagate(k, 2)[1], (mp.mpf("3.7"), mp.mpf("3.8")))
    lam1, lam2, L1 = k1**2, k2**2, kL**2
    alpha = lam2 - L1

    def density_transform(s):
        z = s - lam2
        multiplier = (1 + z / lam1) * (1 + z / lam2) / (1 + z / L1)
        return multiplier * right_wall_resolvent(z)

    def gap(t, method):
        cdf = mp.invertlaplace(lambda s: density_transform(s) / s, t, method=method)
        density = mp.invertlaplace(density_transform, t, method=method)
        return density / cdf - alpha

    root = mp.findroot(lambda t: gap(t, "dehoog"), (mp.mpf("0.10"), mp.mpf("0.11")))
    points = [
        mp.mpf("0.10462124427262"),
        root,
        mp.mpf("0.10462124427264"),
        mp.mpf("0.115214306249"),
        mp.mpf("0.115214316249"),
        mp.mpf("0.115214326249"),
    ]
    rows = [{
        "t": mp.nstr(t, 32),
        "dehoog_gap": mp.nstr(gap(t, "dehoog"), 30),
        "cohen_gap": mp.nstr(gap(t, "cohen"), 30),
    } for t in points]
    out = {
        "benchmark": {
            "kappa": "4", "widths": ["25/66", "4/33", "1/2"],
            "diffusion": ["25", "1/4", "1"], "source": "x0=1/2",
        },
        "spectral_parameters": {
            "lambda1": mp.nstr(lam1, 38),
            "lambda2": mp.nstr(lam2, 38),
            "L1": mp.nstr(L1, 38),
            "alpha=lambda2-L1": mp.nstr(alpha, 38),
        },
        "resolvent": {
            "B_R(z)": "8 Y_L(z)/(P_L(z)Y_R(z)+Y_L(z)P_R(z))",
            "multiplier": "(1+z/lambda1)(1+z/lambda2)/(1+z/L1)",
            "shift": "z=s-lambda2",
            "cdf_laplace_transform": "density_transform(s)/s",
            "normalization": "overall positive constant omitted; cancels in f_T/F_T",
        },
        "root": mp.nstr(root, 42),
        "checks": rows,
        "methods": ["direct hyperbolic transfer matrix", "mpmath inverse Laplace: de Hoog", "mpmath inverse Laplace: Cohen"],
        "runtime": {
            "python": sys.version.split()[0], "platform": platform.platform(),
            "mpmath": mp.__version__, "mp_dps": mp.mp.dps, "gpu": "not used",
        },
    }
    Path("robin_static_tie_resolvent_check_output.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
