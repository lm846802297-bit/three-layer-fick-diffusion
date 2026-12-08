# Residual signed-measure variation research package

This package records the first-stage finite-mode diagnostic and transform-space oscillation analysis.

- input.json: exact three-layer benchmark in resistance coordinate and numerical parameters.
- verify_residual_sign_variation.py: transfer-matrix conditional spectra, oriented spectral intervals, transform-ratio zeros, and FFT residual-density diagnostic.
- results.json: spectra, Lévy/transform-space sign information, residual atom, finite-mode density sign pattern, environment, and exact source/input hashes.
- SHA256SUMS.txt: hashes for the exact archived input, source, and results.

Analytical results are in ../RESIDUAL_MEASURE_SIGN_VARIATION_STAGE1_2026-12-08.md. The first-stage theorem controls the sign variation of the residual Lévy-density difference and the positive zeros of the residual Laplace-transform difference. It does not yet bound the time-domain sign changes of sigma.

The FFT density is a finite-mode, bin-integrated approximation. The 100-mode truncation omits a nonzero spectral tail, and no interval-arithmetic sign certificate is claimed. The analytical transform-space theorem is independent of this numerical diagnostic.
