# Independent interval audit — 2026-12-09

## Result

- **Q50 spectral tail: PASS.** Replayed with a separate 256-bit MPFI implementation. The mpmath scalar solver only proposes narrow root brackets; MPFI verifies the endpoint signs and performs the interval arithmetic for residues, all 300 Taylor boxes, the Gaussian double-spectrum tail, and late first-pair dominance.
- **S18 independent-wall spectral roots: PARTIAL PASS.** The first left/right half roots, global lambda_1/lambda_2, R2 and rho2 are re-enclosed with MPFI at both equal-rate corners 3.99999 and 4.00001.
- **S18 six compact time blocks and full pivot/late contour: NOT YET INDEPENDENTLY VERIFIED.** The MPFI Python/ctypes port exceeded a 300-second local runtime limit, including the first compact block. The original mpmath certificate remains the existing numerical proof; this audit does not relabel it as an independent MPFI pass.

## Reproduce the completed checks

Run from this directory in the ChatGPT Linux environment:

```bash
PYTHONPATH=. python3 robin_q50_mpfi_independent.py
PYTHONPATH=. python3 robin_s18_mpfi_root_enclosures.py
```

The MPFI wrapper uses the system MPFI/MPFR/GMP shared libraries. The exact run environment and SHA-256 fingerprints are in `ROBIN_INDEPENDENT_INTERVAL_AUDIT_2026-12-09.json`.

## Original S18 source snapshot

The original two-wall window and tail scripts plus native output are preserved byte-for-byte in `source_snapshot/`, with the original Git blob IDs recorded in the JSON manifest.

## Interpretation

MPFI is an independent interval arithmetic library and this is an independent interval-library cross-check. It is **not** an Arb/FLINT run. The complete S18 independent replay remains open; do not mark the two-wall certificate as fully independently verified until all six compact blocks, pivot, and late contour remainder pass.
