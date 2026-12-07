# Q1 finite-modal derivative certificate: modes 1--46

## 1. Result

The continuous-Q1 first-variation data for the first 46 modes are assembled from the archived first-four certificates and the new modes 5--46 certificate.

For each mode, the required quantities are the two capture amplitudes and their six physical-coordinate derivatives,
\[
 c_{Ln},\quad c_{Rn},\quad
 \partial_\alpha c_{Ln},\quad \partial_\alpha c_{Rn},
\]
and the six eigenvalue derivatives
\[
\partial_\alpha\lambda_n,
\qquad
\alpha\in\{D_1,D_2,D_3,z,\kappa_L,\kappa_R\}.
\]

The total finite-block counts are

| Quantity | Count | Status |
|---|---:|---|
| Modal amplitudes (c_{Ln},c_{Rn}) | 92 | Certified |
| Modal-amplitude derivatives | 552 | Certified |
| Eigenvalue derivatives | 276 | Certified |
| New Sturm indices, modes 5--46 | 42 | Certified |
| Independent coefficient-derivative checks, modes 5--46 | 504 | Passed |
| Independent eigenvalue-derivative checks, modes 2--46 | 270 | Passed |

The first-four coefficient derivative certificate already contains 48 independent 50-digit benchmark checks. The first eigenvalue gradient also has the archived independent transmission-shape check.

## 2. Q1 parameter enclosure

The calculations use the physical-coordinate enclosure
\[
\begin{aligned}
D_1&=25(1\pm10^{-10}),&D_2&=0.25(1\pm10^{-10}),\\
D_3&=1(1\pm10^{-10}),&z&=\frac{25}{66}(1\pm10^{-10}),\\
\kappa_L&=4(1\pm10^{-10}),&
\kappa_R&\in[3.9999999931,4.0000000069].
\end{aligned}
\]
This physical box is the archived outward enclosure of the exact Q1 normal-chart image.

## 3. Existing certificates: modes 1--4

- certify_q1_modal_amplitudes_1_to_4_output.json: the four pairs of amplitude intervals.
- certify_q1_modal_amplitude_derivatives_1_to_4_output.json: all 48 amplitude-derivative intervals and their independent 50-digit benchmark check.
- certify_q1_lambda1_six_derivatives_output.json: the first-eigenvalue gradient, including the independent interface-shape formula intersection.
- certify_q1_higher_mode_sturm_indices_output.json: Sturm indices 2, 3, and 4 for the higher roots.
- certify_q1_eigenvalue_derivatives_2_to_4_output.json: the six-coordinate eigenvalue gradients for modes 2--4, with 18 independent 90-digit mpmath.diff checks.

## 4. New certificates: modes 5--46

The new driver is certify_q1_modal_amplitude_derivatives_5_to_46.py. It uses:

1. interval Newton enclosures of the characteristic roots on the full Q1 box;
2. a separate seventh dual slot for (F_k), with
   [
   partial_alpha k_n=-rac{F_alpha}{F_k};
   ]
3. exact layerwise trigonometric primitives for the three-layer (L^2) normalization;
4. six physical derivative slots for both modal amplitudes and eigenvalues;
5. interval phase propagation to certify exactly (n-1) interior zeros for each mode (n=5,ldots,46);
6. an independent 90-digit mpmath.diff calculation of the complete root-solving and normalization pipeline.

The driver produced 504 amplitude-derivative intervals and 252 eigenvalue-derivative intervals. All 756 benchmark checks passed. The core interval results have been generated as nine JSON chunks, indexed by certify_q1_modal_amplitude_derivatives_5_to_46_output_index.json. The numerical calculation and independent checks are complete; final compressed-output upload and GitHub hash reconciliation remain an archival task.

## 5. Infinite tail and finite response-jet assembly

The companion ROBIN_UNIFORM_MODAL_SPECTRAL_TAIL_THEOREM.md supplies, for (nge19),
\[
2.1n^2\le\lambda_n\le24n^2,
\quad |\partial_\alpha\lambda_n|\le2000n^2,
\]
\[
|c_{in}|\le90n^{-2},
\quad |\partial_\alpha c_{in}|\le1.5\times10^{11}n^{-1}.
\]
The numerical tail certificate gives
\[
\sup_{\theta\in Q1,\ t\in[0.025,0.070]}
\left|\partial_t^k\partial_\alpha
\sum_{n>46}c_{in}e^{-\lambda_nt}\right|
<2.918\times10^{-16}<10^{-12},
\]
for (k=0,1,ldots,5) and all six coordinates.

For (kge1), the finite response jets are assembled from
\[
A_i^{(k)}(t)
=(-1)^{k+1}\sum_{n=1}^{46}c_{in}\lambda_n^k e^{-\lambda_nt}
+\text{tail},
\]
with parameter derivative
\[
\partial_\alpha A_i^{(k)}(t)
=(-1)^{k+1}\sum_{n=1}^{46}e^{-\lambda_nt}
\left[
\lambda_n^k\partial_\alpha c_{in}
+k c_{in}\lambda_n^{k-1}\partial_\alpha\lambda_n
-tc_{in}\lambda_n^k\partial_\alpha\lambda_n
\right]
+\text{tail}.
\]
The static terms (a_i=A_i(\infty)) and their six derivatives are supplied by the exact resistance formulas in the filtered-curvature lemma.

## 6. Current scope

The finite modal-amplitude and eigenvalue first-derivative block through mode 46 is complete. Together with the explicit infinite tail, this is the input layer for the response-jet computation.

The response-jet interval sums, positive lower bounds for the filtered rates (P_L,P_R), the Q1 moving-threshold enclosure, and the numerical value of (M_{1/3}(Q1)) remain to be computed. No six-dimensional curvature or crossing-count certificate is claimed by this index alone.
