# Spectral-minimum common-kernel research package

This directory records the exploratory asymmetric two-sided Robin/Fick common-kernel study.

- `../COMMON_TP2_KERNEL_ASYMMETRIC_ROBIN_2026-12-08.md`: analytical construction and current theorem status.
- `input.json`: exact benchmark input in resistance coordinate.
- `verify_common_kernel_spectral_min.py`: transfer-matrix and independent P1 FEM verification script.
- `results.json`: exploratory spectra, Weyl data, FEM refinement errors, and the original run environment.
- `SHA256SUMS.txt`: hashes for the original local exploratory run inputs/results.

The original exploratory run used a separate local script revision whose SHA-256 is recorded in results.json. The archived verification script is a cleaned, reproducible implementation; rerun it from this directory to regenerate results.json and refresh the hash manifest before treating the archived script/results pair as a single immutable run.

No interval-arithmetic eigenvalue enclosures are claimed. The FEM comparison is an independent convergence check, not a replacement for the analytic min--max proof.


## First-stage residual-measure research
See ../RESIDUAL_MEASURE_SIGN_VARIATION_STAGE1_2026-12-08.md for the Lévy-density sign-variation theorem and the transform-space zero-count theorem. The finite-mode benchmark diagnostic is archived under ../residual-sign-variation/. The time-domain sign-variation bound for the residual signed law remains open.
