from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
import argparse, hashlib, json, os, platform, sys, time
from flint import acb, arb, ctx
import robin_partitioned_lobe_arb as base

ctx.prec = 100
ZERO, ONE = base.ZERO, base.ONE

def q_rates(theta, t, rates):
    beta = t.sqrt()
    u = (base.DX+theta*base.DELTA)/(2*beta)
    decay = (u.lower()/beta.upper()).lower()
    a = [sum((v*u**k for k,v in coefs), ZERO) for coefs in base.MOMENTS]
    b = [[ZERO]*4 for _ in rates]
    for y, weight in base.NODES:
        p = acb(u, y)
        centered = acb(-y*y, 2*u*y)
        factor = base.cdf_factor(theta, p, beta, decay)
        inc_a = weight*(factor-1)
        for k in range(4):
            a[k] += inc_a.real
            inc_a *= centered
        for j, rate in enumerate(rates):
            den = p*p+(base.C+rate)*t
            inc = weight*factor*(rate*t/den)
            for k in range(4):
                b[j][k] += inc.real
                inc *= centered
    a = [v+base.ERROR for v in a]
    if not a[0] > 0:
        return None
    jv = [x/a[0] for x in a]
    out = []
    for bm in b:
        bm = [v+base.ERROR for v in bm]
        m = [x/a[0] for x in bm]
        first = m[1]-jv[1]*m[0]
        second = m[2]-2*jv[1]*first-jv[2]*m[0]
        out.append(-second/(t*t))
    return out

def bound(theta, t):
    rates = [base.RHO2] + base.A_EDGES
    qs = q_rates(theta, t, rates)
    if qs is None:
        return None
    q2, qedge = qs[0], qs[1:]
    if any(not q > 0 for q in qedge):
        return None
    positive = ZERO
    for i in range(8):
        width = base.A_EDGES[i+1]-base.A_EDGES[i]
        positive += qedge[i]/(base.A_EDGES[i]*t)*(1-(-width*t).exp())
    neg_q2 = (-q2).max(ZERO)
    negative = neg_q2/(base.RHO2*base.D11*t)*(1-(-(base.SIGMA2-base.RHO2)*base.D11*t).exp())
    return positive-negative, positive, negative, q2, qedge

def visit(theta_a, theta_b, t_a, t_b, depth=0, max_depth=24):
    theta = base.seg(str(theta_a), str(theta_b))
    t = base.seg(str(t_a), str(t_b))
    out = bound(theta, t)
    if out is not None and out[0] > 0:
        return (1, 0, out[0].lower(), out[0].upper(), depth)
    if depth >= max_depth:
        return (0, 1, None if out is None else out[0].lower(), None if out is None else out[0].upper(), depth)
    # Bisect the dimension with the larger relative width; time boxes are usually stiffer.
    tw = float(t_b-t_a)/(float(t_a)+float(t_b))
    thw = float(theta_b-theta_a)
    if thw > 8*tw:
        mid = (theta_a+theta_b)/2
        left = visit(theta_a, mid, t_a, t_b, depth+1, max_depth)
        right = visit(mid, theta_b, t_a, t_b, depth+1, max_depth)
    else:
        mid = (t_a+t_b)/2
        left = visit(theta_a, theta_b, t_a, mid, depth+1, max_depth)
        right = visit(theta_a, theta_b, mid, t_b, depth+1, max_depth)
    lows = [x for x in (left[2], right[2]) if x is not None]
    highs = [x for x in (left[3], right[3]) if x is not None]
    return (left[0]+right[0], left[1]+right[1], min(lows) if lows else None,
            max(highs) if highs else None, max(left[4], right[4]))

def run_tile(args):
    ta, tb, xa, xb, max_depth = args
    return visit(ta, tb, xa, xb, 0, max_depth)

def point_tests():
    for ths, ts in [("1", ".01103"), (".5", ".01103"), (".1", ".01103"),
                    ("1", ".014"), ("1", ".01769"), ("0", ".01103")]:
        out = bound(base.dec(ths), base.dec(ts))
        if out is None:
            print("POINT", ths, ts, "UNRESOLVED")
        else:
            p, plus, minus, q2, qs = out
            print("POINT", ths, ts, "P", p, "positive", plus, "negative", minus,
                  "Qrho2", q2, "Qrho3", qs[0], "Qsigma3", qs[-1])

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=min(5, os.cpu_count() or 1))
    parser.add_argument("--theta-pieces", type=int, default=8)
    parser.add_argument("--time-pieces", type=int, default=8)
    parser.add_argument("--max-depth", type=int, default=20)
    parser.add_argument("--tmax", default="0.017692")
    parser.add_argument("--points-only", action="store_true")
    args = parser.parse_args()
    if args.points_only:
        point_tests()
        return
    # The archived 11 pointwise Arb root boxes, together with the proved
    # monotonicity t_e'(theta)>0, bound t_e over each parameter slab.
    root_values = [
        "0.01068804318264109", "0.011385613561", "0.012084476938",
        "0.012784211912", "0.013484523006", "0.014185207494",
        "0.014886130629", "0.015587207226", "0.016288388020",
        "0.016989649572", "0.017690986800"
    ]
    theta_grid = [Fraction(i,10) for i in range(11)]
    t0 = Fraction("0.01103")
    tiles = []
    slab_upper_bounds = []
    for i in range(10):
        # Upper endpoint is the right root-box upper bound plus a rounding guard.
        t_upper = Fraction(root_values[i+1]) + Fraction("0.0000000002")
        slab_upper_bounds.append((str(theta_grid[i]), str(theta_grid[i+1]), str(t_upper)))
        if t_upper <= t0:
            continue
        for j in range(args.time_pieces):
            xa = t0 + (t_upper-t0)*j/args.time_pieces
            xb = t0 + (t_upper-t0)*(j+1)/args.time_pieces
            tiles.append((theta_grid[i], theta_grid[i+1], xa, xb, args.max_depth))
    print("THETA_SLAB_TIME_UPPER_BOUNDS", slab_upper_bounds)
    started = time.time()
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(run_tile, tiles))
    passed = sum(x[0] for x in results)
    failed = sum(x[1] for x in results)
    lows = [x[2] for x in results if x[2] is not None]
    highs = [x[3] for x in results if x[3] is not None]
    print("COVER", "theta", "[0,1]", "t>=0.01103 and t<=t_e(theta) by monotone endpoint slabs", "N=8", "tiles", len(tiles))
    print("RESULT", "accepted", passed, "unresolved", failed,
          "min_terminal_lower", min(lows) if lows else None,
          "max_terminal_upper", max(highs) if highs else None,
          "max_depth", max(x[4] for x in results),
          "seconds", round(time.time()-started, 3))
    print("ENV", platform.platform(), sys.version.split()[0], "python-flint", __import__('flint').__version__,
          "bits", ctx.prec, "cpu_count", os.cpu_count())

if __name__ == "__main__":
    main()