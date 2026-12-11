#!/usr/bin/env python3
"""Replay driver for the Q1 pre-threshold Delta cover (192 rational panels).

The panel kernel is q1_delta_prethreshold_cover.panel. This wrapper fixes the
192-panel partition explicitly; the kernel module's standalone default is 96.
"""
import argparse, hashlib, json, platform, sys, time
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
from pathlib import Path
import q1_delta_prethreshold_cover as q

ROOT = Path(__file__).resolve().parent
START, END, PANELS = F(1, 40), F(523, 5000), 192
q.START, q.END, q.PANELS = START, END, PANELS

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--stop", type=int, default=PANELS)
    ap.add_argument("--workers", type=int, default=5)
    args = ap.parse_args()
    if not (0 <= args.start < args.stop <= PANELS):
        raise ValueError("invalid panel slice")
    t0 = time.time()
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        rows = list(pool.map(q.panel, range(args.start, args.stop)))
    assert len(rows) == args.stop - args.start
    assert all(r["pass"] and F(r["Delta"][0]) > 0 for r in rows)
    out = {
        "status": "PASS_Q1_DELTA_PRETHRESHOLD_SLICE",
        "domain": [str(START), str(END)],
        "total_panels": PANELS,
        "slice": {"start": args.start, "stop": args.stop, "count": len(rows)},
        "accepted": len(rows), "failed": 0, "unresolved": 0,
        "minimum_Delta_lower": str(min(F(r["Delta"][0]) for r in rows)),
        "minimum_J0_T_lower": str(min(F(r["J0_T"][0]) for r in rows)),
        "minimum_J0_X_lower": str(min(F(r["J0_X"][0]) for r in rows)),
        "input_sha256": sha(ROOT / "q1_optical_constants_input.json"),
        "constants_output_sha256": sha(ROOT / "q1_optical_constants_output.json"),
        "engine_sha256": sha(q.__file__),
        "replay_driver_sha256": sha(__file__),
        "runtime": {"python": sys.version.split()[0], "mpmath": q.q.mp.__version__,
                    "interval_digits": q.q.iv.dps, "platform": platform.platform(),
                    "workers": args.workers, "gpu": "not used",
                    "wall_seconds": time.time() - t0},
        "panels_data": rows,
    }
    path = ROOT / f"q1_delta_prethreshold_slice_{args.start:03d}_{args.stop:03d}.json"
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({k: v for k, v in out.items() if k != "panels_data"}, indent=2))
    print("slice_sha256", sha(path))

if __name__ == "__main__":
    main()