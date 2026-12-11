# Exponential-tilt self-decomposability diagnostic

This package studies the one-crossing benchmark under the conditional spectral ordering
ell_1 < r_1 and r_n < ell_n for n >= 2.

The tilted residual law is
  rho_R^*(dt) = M_R(ell_1)^(-1) exp(ell_1 t) rho_R(dt),
with Lévy density k(t)/t, where
  k(t) = sum_{n>=2} [exp(-(r_n-ell_1)t)-exp(-(ell_n-ell_1)t)].

The Stage-1 proof note, Sections 13.1–13.4, establishes (k'(t)<0) for every (t>0) in this benchmark. Hence the exponentially tilted right residual law is self-decomposable and unimodal by Yamazato's theorem. Comparing its density with the constant produced by the tilted single-exponential left residual law gives (S^-(\sigma)\le2).

The script computes the first 100 conditional eigenvalues by transfer matrices. It checks finite spectral sums at multiple truncations and adds the leading Weyl continuum integral for the omitted tail. The Weyl-tail computation in this package remains an asymptotic diagnostic. The rigorous global monotonicity proof is supplied separately by the differentiated Weyl remainder, compact interval enclosure, and spectral-tail estimates in the Stage-1 proof note.

Files:
- input.json: exact benchmark and grid settings.
- verify_tilted_levy_monotonicity.py: reproducible transfer-matrix and Weyl-tail diagnostic.
- results.json: spectra, finite truncation checks, sampled Weyl-completed values, runtime environment and hashes.
- SHA256SUMS.txt: exact input/source/result hashes.
