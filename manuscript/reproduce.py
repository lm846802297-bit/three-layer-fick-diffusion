"""Run all manuscript proofs and the two-method Laplace inversion diagnostic."""
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
RUNS = (
    "verify", "upper", "certify_folds", "certify_late_pair", "late_triple",
    "check_manuscript_brackets", "design_prescribed_example", "certify_prescribed_example",
    "certify_theta_one_edge", "certify_benchmark_comparison", "times", "manuscript_inversion_check",
)


def main():
    env = os.environ.copy()
    env["OPENBLAS_NUM_THREADS"] = "1"
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env.pop("PYTHONOPTIMIZE", None)
    for name in RUNS:
        print(f"\n[{name}]", flush=True)
        subprocess.run([sys.executable, "-u", f"{name}.py"], cwd=ROOT / "research",
                       env=env, check=True)
    print(f"\nCompleted {len(RUNS)} runs.")


if __name__ == "__main__":
    main()
