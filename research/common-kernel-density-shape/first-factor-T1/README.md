# First spectral factor T1 on the three-layer Robin residual CDF

**Date:** 2026-12-09  
**Branch:** \`research/spectral-minimum-common-kernel-2026-12-08\`  
**Status:** certified. The 3200-mode interval root/CDF-sign certificate and the compact 100-mode interval certificate both close the two fixed-time CDF inequalities. The first-factor contribution has exactly one strict positive-to-negative crossing; its infinite-spectrum crossing location remains a numerical estimate.

## Main result

For
\[
T_1f(t)=a f(t)+(1-a)\lambda_1\int_0^t e^{-\lambda_1(t-s)}f(s)\,ds,
\qquad a=\lambda_1/\ell_1,
\]
write \(q=T_1G\), \(G=F_L-F_R\), and
\[
y(t)=\lambda_1\int_0^t e^{-\lambda_1(t-s)}G(s)\,ds.
\]
Then
\[
q'+\lambda_1q=\lambda_1G+aG'.
\]

The first-factor proof is reduced to two scalar CDF signs:
\[
G(0.025)<0,\qquad G(0.03)-G(0.025)<0.
\]
Together with the established \(G'=+,-,+\) variation theorem, these locate the unique negative-lobe minimum after 0.025. Every zero of \(T_1G\) before that minimum is a strict downward crossing.

The later-time sign is controlled analytically by exponential moments of the residual delay laws. Outward-interval arithmetic gives
\[
D=-\widehat G(-\lambda_1)>0.0240497707207534,
\]
\[
y(0.025)<0.0353533378,\qquad y(0.08)<0,
\]
\[
u(0.08)=-G(0.08)>0.0954664535546691,
\]
while
\[
\frac{a}{1-a}>0.698144379622956.
\]
Hence the ratio controlling the negative-lobe output is below 0.371, leaving a substantial margin. Full derivation: [ONE_CROSSING_REDUCTION_2026-12-09.md](ONE_CROSSING_REDUCTION_2026-12-09.md).

## Numerical checks

The first-factor zero is stable under mode refinement:

| Modes | Time step | First zero of T1G |
|---:|---:|---:|
| 800 | 6.25e-7 | 0.0152712712 |
| 1600 | 3.125e-7 | 0.0152848737 |
| 3200 | 1.5625e-7 | 0.0152916756 |

The 3200-mode calculation finds one zero in the computed time window, with a downward slope. The minimum sampled residual hazard on the input-negative interval up to 0.08 is about 103.51098, far above \(\ell_1\); this is a diagnostic and is not used in the new proof route.

The two CDF signs were checked by a separate C++ long-double recurrence. Each exponential factor is replaced by a neighboring-grid random variable with exact mean and pointwise error at most one time step. The 3200-factor sum therefore has a deterministic coupling error of 0.0005. The omitted infinite spectral tail is bounded by a mean/variance estimate and Chebyshev's inequality. The resulting sign margins are
\[
G(0.025)\le -0.1444702857,\qquad
G(0.03)-G(0.025)\le -0.0088998595.
\]
The coupling and tail inequalities are analytic. The 3200-mode long-double recurrence was the original diagnostic; the subsequent 3200-mode and compact 100-mode interval certificates provide outward-rounded enclosures for both CDF signs. See the certificate files below.

## Files

- \`input.json\`: benchmark, time steps, mode counts, and provenance.
- \`compute_first_factor.py\`, \`compute_tail_mean.py\`, \`convergence_qgrid.py\`: initial calculation scripts.
- \`ONE_CROSSING_REDUCTION_2026-12-09.md\`: analytic proof reduction and quantitative inequalities.
- The detailed local numerical package includes the finite-mode source, mode/time convergence, fixed-time values, 3200-mode spectra, interval moment checks, long-double recurrence, run metadata, and SHA-256 manifest.

## Reproduction

The calculations were run locally in the ChatGPT Linux environment, not with GitHub Actions. The frozen manuscript and submission files were not modified.


## First-factor T1 interval certificate (2026-12-09)

The 3200-mode conditional-spectrum interval isolation and the two CDF sign enclosures are complete. See:

- `FIRST_FACTOR_T1_INTERVAL_CERTIFICATE_2026-12-09.md`
- `spectrum_intervals_3200_summary.json`
- `cdf_sign_certificate_3200.json`
- `verify_first_factor_3200_spectrum.py`
- `cdf_longdouble_3200.cpp`

The first-factor T1 contribution is certified to have exactly one strict positive-to-negative crossing. Its infinite-spectrum crossing location remains a numerical estimate; the certificate proves the crossing count and direction.


## 7. Completed CDF-sign certificate

The two fixed-time inequalities are now certified for the infinite residual spectrum:
\[
G(0.025)<-0.14589451774211549266,\qquad G(0.03)-G(0.025)<-0.01236185848277572862.
\]
Together with the established derivative sign pattern and the previously certified exponential-moment bounds, these close the first-factor proof and establish \(S^-(T_1G)=1\). The complete derivation, 100-mode interval data, outward-rounded recurrence, Chernoff tail bound, and independent check are archived in [the CDF-sign certificate directory](./cdf-sign-certificate-100-mode/README.md).
