# Stage 5 closeout — operation-time-dependent Pareto design

## Research question

For the fixed three-layer Fick–Robin medium, how does the finite operating time change the optimal trade-off between total capture and the share captured at the left endpoint?

## Fixed model and design domain

- Unit interval; point source at \(x=1/2\).
- Interfaces at \(z=0.0868\) and \(x=1/2\).
- Diffusivities:
  \[
  (D_1,D_2,D_3)=\left(625,\frac{100}{121},1\right).
  \]
- Robin design domain:
  \[
  (\kappa_L,\kappa_R)\in[3.25,13]^2.
  \]
- Observables:
  \[
  \mathcal C(t)=A_L(t)+A_R(t),\qquad
  \Phi_L(t)=\frac{A_L(t)}{\mathcal C(t)}.
  \]

## Main theorem

For every \(t>0\), the complete Pareto frontier for maximizing \((\mathcal C,\Phi_L)\) is
\[
\boxed{\mathcal P(t)=\{(13,\kappa_R):3.25\leq\kappa_R\leq13\}.}
\]

The proof uses a common reflected-path and boundary-local-time coupling with independent exponential thresholds. Increasing \(\kappa_L\) strictly increases left capture and total capture, while increasing \(\kappa_R\) strictly increases total capture and strictly decreases the left share. Every point with \(\kappa_L<13\) is strictly dominated by its projection onto \(\kappa_L=13\); points on that edge are mutually non-dominating.

This is an all-positive-time result for the stated fixed medium and design rectangle. The five operation times are numerical illustrations, not the basis of the all-time theorem.

## Two complementary design rules

### A. Maximize left share subject to \(\mathcal C\geq0.40\)

The transition times solve
\[
\mathcal C(t_1;13,13)=0.40,\qquad
\mathcal C(t_2;13,3.25)=0.40.
\]
Numerically,
\[
\boxed{t_1\approx0.09299,\quad t_2\approx0.11560.}
\]

The displayed values are numerical root estimates, not ten-digit certified thresholds.

- \(t<t_1\): infeasible.
- \(t_1\leq t\leq t_2\): the capture floor is active and determines a unique \(\kappa_R^*(t)\), including equality at \(t=t_2\).
- \(t>t_2\): the capture floor is strictly slack and \(\kappa_R^*=3.25\).

These are active-constraint transitions in the design problem.

| \(t\) | Status | \(\kappa_R^*\) | \(\Phi_L\) |
|---:|---|---:|---:|
| 0.01 | infeasible | — | — |
| 0.03 | infeasible | — | — |
| 0.10 | active floor | 7.4144098475 | 0.5515871209 |
| 0.30 | floor inactive | 3.25 | 0.5945861096 |
| 1.00 | floor inactive | 3.25 | 0.5834406648 |

### B. Maximize \(\mathcal C\) subject to \(\Phi_L\geq0.55\)

The optimal \(\kappa_R\) is the largest value satisfying the share constraint.

| \(t\) | \(\kappa_R^*\) | \(\mathcal C\) | \(\Phi_L\) |
|---:|---:|---:|---:|
| 0.01 | 12.9307605901 | 0.0003000795930 | 0.550000 |
| 0.03 | 9.9189515220 | 0.0465188259468 | 0.550000 |
| 0.10 | 7.5452022335 | 0.4011451428762 | 0.550000 |
| 0.30 | 5.3303192013 | 0.8392855270417 | 0.550000 |
| 1.00 | 4.8757357818 | 0.9983442684244 | 0.550000 |

At \(t=0.10\), the two design rules choose different points: \(\kappa_R=7.4144098475\) for the 40% capture floor and \(\kappa_R=7.5452022335\) for the 55% left-share floor. They are complementary constrained optimizations on one frontier.

## Numerical validation

The 40% design study contains 25 continuum transfer-matrix versus independent conservative spatial comparisons:
- maximum finest-mesh discrepancy across \(A_L,A_R,\mathcal C,\Phi_L\): \(1.124\times10^{-5}\);
- maximum final mesh-refinement shift: \(1.169\times10^{-5}\);
- maximum mass-balance residual: \(5.6\times10^{-16}\);
- maximum boundary-integral residual: \(3.9\times10^{-9}\).

The five 55% designs have 22 additional mesh-time comparisons:
- maximum finest-mesh discrepancy: \(3.505\times10^{-6}\);
- maximum final mesh-refinement shift: \(1.969\times10^{-5}\);
- maximum mass-balance residual: \(4.5\times10^{-16}\);
- maximum boundary-integral residual: \(5.4\times10^{-9}\);
- 128- and 256-mode optimal \(\kappa_R\) agree at displayed precision.

## Acceptance decision

The Stage 5 research question is answered at the agreed scope:
1. The all-time Pareto frontier is characterized analytically.
2. Two complementary constrained design rules are solved.
3. The 40% capture-floor transition times are quantified.
4. The five-point 55% left-share design trend is quantified.
5. Both design datasets have independent conservative spatial checks.
6. Inputs, source, environment, native outputs, and checksums are archived in PR #39.

**Decision: close Stage 5 at this scope and move to manuscript integration/review.** New physical degrees of freedom (layer widths, diffusivities, source position, time-dependent Robin control, or added cost/energy objectives) belong to separately scoped future studies, not additional Stage 5 design-rule variants.

## Reproducibility archive

The recovered 55% left-share reproduction package is archived in two forms:
- Original recovered ZIP: [stage5-synthesis-bundle.zip](https://github.com/lm846802297-bit/three-layer-fick-diffusion/blob/2a3620d687a689556b78e0d7ae98808e84b90e8d/research/stage5-operation-time/synthesis/stage5-synthesis-bundle.zip), SHA-256 `dcefe422657770659ffb689ceffc39d2cebbbcd60fdc99168fa436cb5da3a034`.
- Corrected v2 ZIP: [stage5-synthesis-bundle-v2.zip](https://github.com/lm846802297-bit/three-layer-fick-diffusion/blob/2a3620d687a689556b78e0d7ae98808e84b90e8d/research/stage5-operation-time/synthesis/stage5-synthesis-bundle-v2.zip), SHA-256 `d1f09d85e8e2150508c9aa4ec46c2dcb0dbbbb368ccb1a4df6dec05705067160`.

Use v2 for the corrected threshold and endpoint description. The original archive remains preserved as historical provenance; all computational scripts, inputs, and native outputs are byte-identical across both versions.
## Repository references

- [PR #39 — Stage 5](https://github.com/lm846802297-bit/three-layer-fick-diffusion/pull/39)
- [Stage 5 synthesis](../synthesis/README.md)
- [40% design results](../capture_floor.csv)
- [40% transition times](../threshold_times.csv)
- [55% design results](../synthesis/left_share_floor.csv)
- [55% independent spatial validation](../synthesis/left_share_floor_fv_validation.csv)
