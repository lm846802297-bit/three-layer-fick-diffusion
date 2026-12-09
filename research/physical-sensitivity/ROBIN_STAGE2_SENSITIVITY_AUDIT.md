# Robin diffusion: stage-2 physical sensitivity reconstruction

**Benchmark:** finite three-crossing sample.  
**Parameters:** \(D_1=625,\ D_2=100/121,\ D_3=1,\ z=0.0868,\ \kappa_L=\kappa_R=6.5\).

## Method

The eigenproblem is solved independently from the three-layer transfer matrix using the left-normalized state \(y(0)=1,\ D_1y'(0)=\kappa_L\). The piecewise eigenfunction norm is integrated analytically in each layer. The cumulative observables are reconstructed as

\[
A_L(t)=A_L(\infty)-\sum_{n=1}^{N}a_{Ln}e^{-\lambda_nt},\qquad
A_R(t)=A_R(\infty)-\sum_{n=1}^{N}a_{Rn}e^{-\lambda_nt},
\]

with the static capture fractions inserted from the exact branch-resistance formula. Thus the static limit is not estimated from a truncated modal sum.

For each material parameter, the spectrum is re-solved after a centered perturbation. Finite-time elasticities use relative steps \(10^{-4}\) and \(5\times10^{-5}\). Crossing-time elasticities use \(5\times10^{-6}\) and \(2.5\times10^{-6}\).

## Base physical observables

| \(t_{\rm op}\) | \(A_L\) | \(A_R\) | \(\mathcal C\) | \(\Phi_L\) | \(j_L\) | \(j_R\) |
|---:|---:|---:|---:|---:|---:|---:|
| 0.03 | 0.015727443 | 0.0163475996 | 0.0320750426 | 0.490332724 | 1.5842088 | 1.62776333 |
| 0.1 | 0.171050337 | 0.170647174 | 0.341697511 | 0.500589941 | 2.06518445 | 2.04451357 |
| 0.7 | 0.492555089 | 0.492595726 | 0.985150815 | 0.499979376 | 0.046797064 | 0.0470761441 |

## Sensitivity of finite-time observables

Elasticities are \(E_{Q,p}=\partial\log Q/\partial\log p\). The following values use the centered relative step \(10^{-4}\); the half-step results are in the finite-time elasticity CSV file.

| Parameter | \(E_{\mathcal C}(0.03)\) | \(E_{\mathcal C}(0.1)\) | \(E_{\mathcal C}(0.7)\) | \(E_{\Phi_L}(0.03)\) | \(E_{\Phi_L}(0.1)\) | \(E_{\Phi_L}(0.7)\) |
|---|---:|---:|---:|---:|---:|---:|
| \(D_1\) | 0.000404634 | 0.000190822 | 1.20554e-05 | 0.000420589 | 0.00019238 | 0.000107056 |
| \(D_2\) | 1.1079 | 0.38187 | 0.018176 | 1.39907 | 0.621394 | 0.384542 |
| \(D_3\) | 1.19028 | 0.388334 | 0.0195457 | -1.45218 | -0.648314 | -0.385082 |
| \(z\) | 0.306138 | 0.130022 | 0.00829146 | 0.31821 | 0.132172 | 0.080692 |
| \(\kappa_L\) | 0.380484 | 0.23213 | 0.014584 | 0.395487 | 0.232639 | 0.118847 |
| \(\kappa_R\) | 0.325112 | 0.200205 | 0.014384 | -0.325112 | -0.201286 | -0.11861 |

## Sensitivity of crossing times

The smaller-step estimates are reported below. Both step sizes and their relative differences are preserved in the crossing-time CSV.

| Parameter | \(E_{t_1}\) | \(E_{t_2}\) | \(E_{t_3}\) |
|---|---:|---:|---:|
| \(D_1\) | 0.00923962 | -0.0241283 | 0.32773 |
| \(D_2\) | 26.3954 | -77.8987 | 1174.73 |
| \(D_3\) | -28.0895 | 81.2551 | -1177.58 |
| \(z\) | 7.14833 | -16.5689 | 246.558 |
| \(\kappa_L\) | 4.68676 | -29.0755 | 364.556 |
| \(\kappa_R\) | -4.00191 | 24.7432 | -363.027 |

## Crossing observables

| Crossing | Time | Total captured \(\mathcal C\) | \(\Delta'=j_L-j_R\) |
|---|---:|---:|---:|
| 1 | 0.0135694148321 | 0.0011771135 | -0.00840344521 |
| 2 | 0.0837375080531 | 0.271902352 | 0.0286112662 |
| 3 | 0.596764947202 | 0.971480907 | -0.000535879274 |

The third crossing occurs after approximately \(97.15\%\) of the initial mass has already been captured. Its crossing slope is substantially shallower than those of the first two crossings. This explains its much larger local time sensitivity.

## Numerical convergence and scope

At \(t=0.03,0.1,0.7\), the displayed \(\mathcal C\) and \(\Phi_L\) values agree to the displayed digits for \(N=120,180,260,360\) modes. Finite-time elasticities from relative steps \(10^{-4}\) and \(5\times10^{-5}\) agree to relative differences below \(1.1\times10^{-7}\) for \(\mathcal C\) and \(7.6\times10^{-7}\) for \(\Phi_L\). The maximum difference between the two crossing-time sensitivity steps is \(1.62\times10^{-4}\).

These are local numerical sensitivities for the finite-three benchmark, not interval-certified global monotonicity statements. In particular, the large third-crossing sensitivity is a local conditioning result.

## Reproducibility

Source: sensitivity.py. Inputs: stage2_input.json. Native numerical output: sensitivity_results.json. Tables: finite_time_elasticities.csv and crossing_time_elasticities.csv. Runtime, hardware, source fingerprints, and output hashes: STAGE2_MANIFEST.json. Full SHA-256 ledger: SHA256SUMS.
