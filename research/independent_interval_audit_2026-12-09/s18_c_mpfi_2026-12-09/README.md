# S18.1 independent C++/MPFI replay

Status: **numerical replay PASS** — 256-bit MPFI.

- Parameter rectangle: (kappa_L,kappa_R) in [3.99999,4.00001]^2, with independent interval substitution at every occurrence.
- Six compact time blocks: all 940 cells have strictly negative upper bounds for h_T' - h_X'.
- Pivot lower bound: 64.1548255525706 > 0.
- Suffix signs: f_X' < 0 < f_X'' on [0.035,0.100].
- Compact Z scores: f_Z' + 85 f_Z < 0 < f_Z' + 95 f_Z on [0.035,0.070].
- Late first-pair and Z-contour remainder ratios: all strictly below one.
- Existing analytic short-time estimate on (0,0.0015] is retained.
- Program exit status 0; elapsed time 43.75 s; maximum RSS 6644 KiB.

The machine-readable manifest, runtime record and build recipe are archived here. The 27.7 KB C++ source and 4.45 KB native stdout were generated and run in the active Linux container; their upload as GitHub blobs remains a separate archival action. The exact local SHA-256 fingerprints are in manifest.json. MPFI/MPFR/GMP was used; this is not an Arb/FLINT run.
