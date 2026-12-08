# Exponential-tilt self-decomposability diagnostic

This package studies the one-crossing benchmark under the conditional spectral ordering
ell_1 < r_1 and r_n < ell_n for n >= 2.

The tilted residual law is
  rho_R^*(dt) = M_R(ell_1)^(-1) exp(ell_1 t) rho_R(dt),
with Lévy density k(t)/t, where
  k(t) = sum_{n>=2} [exp(-(r_n-ell_1)t)-exp(-(ell_n-ell_1)t)].

If k is nonincreasing, rho_R^* is self-decomposable and therefore unimodal. This yields at most two crossings between the continuous residual density and the single-exponential left residual density. The analytical implication is recorded in the Stage-1 proof note.

The script computes the first 100 conditional eigenvalues by transfer matrices. It checks finite spectral sums at multiple truncations and adds the leading Weyl continuum integral for the omitted tail. The Weyl tail is an asymptotic diagnostic, not a rigorous remainder bound. Consequently this package supports, but does not prove, global monotonicity of k.

Files:
- input.json: exact benchmark and grid settings.
- verify_tilted_levy_monotonicity.py: reproducible transfer-matrix and Weyl-tail diagnostic.
- results.json: spectra, finite truncation checks, sampled Weyl-completed values, runtime environment and hashes.
- SHA256SUMS.txt: exact input/source/result hashes.
