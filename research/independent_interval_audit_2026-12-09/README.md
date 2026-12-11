# Independent interval audit — 2026-12-09

## Final result

- **Q50 spectral tail: PASS.** Replayed with a separate 256-bit MPFI implementation. The mpmath scalar solver only proposes narrow root brackets; MPFI verifies endpoint signs and performs interval arithmetic for residues, all 300 Taylor boxes, the Gaussian double-spectrum tail, and late first-pair dominance.
- **S18.1 independent two-wall parameter box: PASS.** The compiled C++17/MPFI 1.5.4 replay covers both equal-rate corners, the full parameter rectangle [3.99999,4.00001]^2, all six compact time blocks (940 cells), the positive pivot integral, suffix signs, compact delay-score signs, and late contour remainder bounds.
- **Clean replay: PASS.** The committed source recompiles and reproduces the archived native MPFI output byte-for-byte. Precision is 256 bits; the recorded run exits with status 0 in 43.5 seconds.

The earlier Python/ctypes prototype exceeded its runtime limit. It was superseded by the compiled C++17/MPFI replay, which completed all S18.1 assertions. The final S18.1 status is PASS.

## Reproduce the completed checks

Run the Q50 replay from this directory:

```bash
PYTHONPATH=. python3 robin_q50_mpfi_independent.py
```

Run the S18.1 clean replay:

```bash
cd s18_c_mpfi_2026-12-09
./build_and_run.sh
```

The S18.1 build script reconstructs the exact C++ source from the committed XZ stream, compiles it against MPFI/MPFR/GMP, reruns the 256-bit interval calculation, and compares stdout byte-for-byte with the committed native output. Source, input, executable, runtime, and output SHA-256 fingerprints are recorded in ROBIN_INDEPENDENT_INTERVAL_AUDIT_2026-12-09.json.

## Original S18 source snapshot

The original two-wall window and tail scripts plus native output are preserved byte-for-byte in source_snapshot/, with original Git blob IDs recorded in the JSON manifest.

## Interpretation

MPFI is an independent interval-arithmetic library and this is an independent interval-library cross-check. It is **not** an Arb/FLINT run. The analytic short-time estimate covers 0<t<=0.0015; the compiled MPFI replay verifies the remaining compact and late-time components.
