# Robin Brascamp--Lieb merge arithmetic: independent recheck

## 1. Result

Using the archived subcertificate bounds for \(\alpha_X\), \(\gamma_Z\), and the central conditional mass, an independent 80-digit interval calculation rechecks the deterministic merge:
\[
\boxed{
\mathbb E_{\pi_t}[H_t(U)]/A_X(t)>1.0369359057
}
\]
for the full certified time interval
\[
\boxed{0<t\le z_*,\qquad z_*<0.01103.}
\]
Therefore
\[
\boxed{
\Delta(t)=h_X'(t)-h_T'(t)>0,\qquad 0<t\le z_*.
}
\]

The strict margin is
\[
\boxed{
\Delta\text{-comparison ratio}-1>0.0369359057.
}
\]

## 2. Pointwise harmonic-curvature bound

On the central interval \(x=u/t\in[0.48,0.92]\), the normalized harmonic curvature has the form
\[
\frac{\mathcal H_t(xt)}{A_X(t)}
=
\left\{
\alpha_X(t)\left[
\frac{x^3}{\alpha_X(xt)}
+\frac{49}{16}\frac{(1-x)^3}{\gamma_Z((1-x)t)}
\right]
\right\}^{-1}.
\]
For each time slab, the denominator is a convex function of \(x\). Its maximum on the central interval is therefore attained at one of the two endpoints. The archived envelope bounds give:

| Time slab | Uniform lower bound for \(\mathcal H/A_X\) |
|---|---:|
| \(0<t\le0.0015\) | 1.24643626 |
| \(0.0015\le t\le0.005\) | 1.22804868 |
| \(0.005\le t\le0.009\) | 1.21832821 |
| \(0.009\le t\le z_*<0.01103\) | 1.23047950 |

Thus the global central-interval lower bound is
\[
\frac{\mathcal H_t(xt)}{A_X(t)}>1.21832821.
\]

## 3. Conditional central mass and final margin

The archived phase-mass certificate gives principal phase mass \(p_0>0.9067\). The archived score-ratio oscillation bound gives \(E(t)<1.7\). Hence the true conditional central mass obeys
\[
\pi_t(0.48\le U/t\le0.92)
>
\frac{0.9067}{0.9067+1.7(1-0.9067)}
>0.8511137603.
\]
Combining this with the pointwise harmonic-curvature bound gives
\[
\frac{\mathbb E_{\pi_t}[\mathcal H_t(U)]}{A_X(t)}
>
0.8511137603\times1.21832821
>1.0369359057.
\]
The strict excess over one is greater than \(0.0369359057\).

## 4. Reproducibility and dependency boundary

This new checker has its own source, input, native output, and provenance. It independently verifies the deterministic endpoint reduction and final margin.

It reuses the following archived outputs:
- robin_alphaX_envelope_certificate_output.txt;
- robin_gamma_interval_certificate_output.txt;
- robin_brascamp_lieb_phase_mass_certificate_output.txt;
- robin_brascamp_lieb_monotone_score_certificate_output.txt.

The original alpha-X and gamma-Z source files are absent from the current branch tree, although their output and provenance records remain. Accordingly, this recheck validates the merge arithmetic conditional on those recorded envelope bounds; it does not independently reproduce the upstream envelope certificates.

## 5. Current route-A scope

The Brascamp--Lieb argument now has a verified positive margin on \(0<t\le z_*\). The score-shape proof separately establishes \(h_X''\ge0\) for the fixed benchmark. The remaining time region \(t>z_*\) still requires the spectral-edge/interpolation route or another variance-control argument.
