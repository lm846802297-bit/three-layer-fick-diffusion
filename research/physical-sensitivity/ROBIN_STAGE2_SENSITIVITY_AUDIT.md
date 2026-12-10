# Robin diffusion: stage-2 physical sensitivity reconstruction

**Benchmark:** finite three-crossing sample; **model parameters:** D1=625, D2=0.826446280992, D3=1, z=0.0868, kappa_L=6.5, kappa_R=6.5.

## Method

The eigenproblem is solved from the exact three-layer transfer matrix using the left-normalized state $y(0)=1$, $D_1y\prime(0)=\kappa_L$. The modal coefficients are integrated from the analytic piecewise eigenfunction norm. The cumulative observables are reconstructed as

$$A_L(t)=A_L(\infty)-\sum_{n=1}^{N}a_{Ln}e^{-\lambda_nt},\qquad A_R(t)=A_R(\infty)-\sum_{n=1}^{N}a_{Rn}e^{-\lambda_nt},$$

where the static capture fractions are inserted from the exact branch-resistance formula. This avoids using a truncated modal coefficient sum as the static limit. Sensitivities are centered finite differences after re-solving the spectrum at each perturbed parameter.

## Base physical observables

| $t_{op}$ | $A_L$ | $A_R$ | $\mathcal C$ | $\Phi_L$ | $j_L$ | $j_R$ |
|---:|---:|---:|---:|---:|---:|---:|
| 0.03 | 0.015727443 | 0.0163475996 | 0.0320750426 | 0.490332724 | 1.5842088 | 1.62776333 |
| 0.1 | 0.171050337 | 0.170647174 | 0.341697511 | 0.500589941 | 2.06518445 | 2.04451357 |
| 0.7 | 0.492555089 | 0.492595726 | 0.985150815 | 0.499979376 | 0.046797064 | 0.0470761441 |

## Sensitivity of finite-time observables

Elasticities are $E_{Q,p}=\partial\log Q/\partial\log p$. The table uses a centered relative step $10^{-4}$; a half-step $5\times10^{-5}$ was used as a numerical cross-check.

| Parameter | $E_{\mathcal C}(0.03)$ | $E_{\mathcal C}(0.1)$ | $E_{\mathcal C}(0.7)$ | $E_{\Phi_L}(0.03)$ | $E_{\Phi_L}(0.1)$ | $E_{\Phi_L}(0.7)$ |
|---|---:|---:|---:|---:|---:|---:|
| D1 | 0.000404634 | 0.000190822 | 1.20554e-05 | 0.000420589 | 0.00019238 | 0.000107056 |
| D2 | 1.1079 | 0.38187 | 0.018176 | 1.39907 | 0.621394 | 0.384542 |
| D3 | 1.19028 | 0.388334 | 0.0195457 | -1.45218 | -0.648314 | -0.385082 |
| z | 0.306138 | 0.130022 | 0.00829146 | 0.31821 | 0.132172 | 0.080692 |
| kappa_L | 0.380484 | 0.23213 | 0.014584 | 0.395487 | 0.232639 | 0.118847 |
| kappa_R | 0.325112 | 0.200205 | 0.014384 | -0.325112 | -0.201286 | -0.11861 |

## Sensitivity of crossing times

The crossing-time elasticities use centered relative steps $5\times10^{-6}$ and $2.5\times10^{-6}$. The smaller-step values are reported below; the half-step discrepancy is also tabulated in the crossing_time_elasticities.csv file.

| Parameter | $E_{t_1}$ | $E_{t_2}$ | $E_{t_3}$ |
|---|---:|---:|---:|
| D1 | 0.00923962 | -0.0241283 | 0.32773 |
| D2 | 26.3954 | -77.8987 | 1174.73 |
| D3 | -28.0895 | 81.2551 | -1177.58 |
| z | 7.14833 | -16.5689 | 246.558 |
| kappa_L | 4.68676 | -29.0755 | 364.556 |
| kappa_R | -4.00191 | 24.7432 | -363.027 |

## Crossing observables

| Crossing | Time | Total captured $\mathcal C$ | Instantaneous slope $\Delta\prime=j_L-j_R$ |
|---|---:|---:|---:|
| 1 | 0.0135694148321 | 0.0011771135 | -0.00840344521 |
| 2 | 0.0837375080531 | 0.271902352 | 0.0286112662 |
| 3 | 0.596764947202 | 0.971480907 | -0.000535879274 |

## Independent implicit-function check of crossing motion

The crossing-time elasticities were checked a second way using the implicit-root identity

\[ E_{t_i,p}=-\frac{\partial_{\log p}\Delta_{\rm cap}(t_i)}{t_i\,\partial_t\Delta_{\rm cap}(t_i)}. \]

Here \(\partial_{\log p}\Delta\) is evaluated by a centered perturbation at the unperturbed root, while \(\partial_t\Delta=j_L-j_R\) is evaluated directly from the base modal fluxes. Compared with the independently tracked perturbed roots, the maximum relative discrepancy is \(1.46\times10^{-4}\). The complete 18-entry comparison is in the implicit_crossing_check.csv file; the executable check is implicit_crossing_check.py.

## Numerical convergence and scope

At $t=0.03,0.1,0.7$, the displayed $\mathcal C$ and $\Phi_L$ values agree to the displayed digits for $N=120,180,260,360$ modes. Finite-time elasticities from relative steps $10^{-4}$ and $5\times10^{-5}$ agree to relative differences below $1.1\times10^{-7}$ for $\mathcal C$ and $7.6\times10^{-7}$ for $\Phi_L$ across the tested entries. Crossing-time elasticities are more sensitive; the $5\times10^{-6}$ versus $2.5\times10^{-6}$ comparison is reported explicitly in the CSV.

These are local numerical sensitivities for the finite-three benchmark. They are not interval-certified global monotonicity statements. The large sensitivity of the third crossing is associated with its shallow crossing slope; it is a local conditioning result, not a universal material law.

## Reproducibility

- Source: sensitivity.py (this archive).
- Model: exact piecewise transfer matrix and analytic modal norm.
- Static terms: exact branch resistances.
- Mode counts: 120, 180, 260, 360 for convergence; 260 for sensitivity differences.
- Runtime and environment: see sensitivity_results.json.
- SHA-256: see SHA256SUMS.
