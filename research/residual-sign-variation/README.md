# Residual signed-measure variation research package

This package records the first-stage finite-mode diagnostic and transform-space oscillation analysis.

- input.json: exact three-layer benchmark in resistance coordinate and numerical parameters.
- verify_residual_sign_variation.py: transfer-matrix spectra, transform-ratio, and FFT residual-density diagnostic.
- results.json: spectra, transform-space roots, residual atom, finite-mode density sign pattern, and environment.
- SHA256SUMS.txt: hashes for the original reproducible run.

The FFT density is a finite-mode, bin-integrated approximation. The 100-mode truncation omits a nonzero spectral tail, and no interval-arithmetic sign certificate is claimed. The analytical transform-space theorem is independent of this numerical diagnostic.
