# Finite-mode residue and spectral-overlap analysis

This package evaluates the exact partial-fraction representation of the finite-N residual signed density.

- input.json: exact three-layer resistance-coordinate benchmark and numerical settings.
- residue_overlap.py: transfer-matrix eigenvalues, exact residue coefficients, overlap counts, and density-zero scan.
- results.json: all 20-mode eigenvalues, coefficient signs, overlap counts, density roots, and runtime environment.
- SHA256SUMS.txt: input/source/result hashes.

The finite-N rational truncation has one diagonal conditional-spectral sign change, eight residue coefficient sign changes, and two positive zeros of its continuous signed density. This shows that raw residue coefficient variation is not a sharp proxy for time-domain density variation.

Eigenvalues are double-precision roots; residue products and exponential sums use 80-digit mpmath arithmetic. No infinite-spectrum interval enclosure is claimed.
