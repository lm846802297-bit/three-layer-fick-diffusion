# Robin parameter theory: theorem index

This bundle collects the analytic parameter theory for the three-layer Fick--Robin cumulative-capture problem. It is a theory-only PR: it introduces no new numerical interval claim and does not alter the JPA manuscript.

## Main results

1. [Static-imbalance classification theorem](ROBIN_STATIC_IMBALANCE_CROSSING_THEOREM.md)  
   Reduces the one-/two-crossing classification to the filtered-response level-set bound, a short-time sign, and strict late-time monotonicity. The static resistance imbalance determines whether the late crossing exists.

2. [Reactivity monotonicity and root-motion theorem](ROBIN_REACTIVITY_MONOTONICITY_AND_ROOT_MOTION_THEOREM.md)  
   Uses exponential boundary-local-time thresholds to derive exact all-order response derivatives. The capture difference is completely monotone in the right reactivity after a sign change, and has the symmetric property in the left reactivity. It gives strict root-motion directions, the exact second-order remainder, Robin eigenvalue sensitivities, and the two-term logarithmic escape expansion.

3. [Static-tie hypersurface and multiparameter escape theorem](ROBIN_STATIC_TIE_HYPERSURFACE_AND_MULTIPARAMETER_ESCAPE_THEOREM.md)  
   Gives the equal-resistance hypersurface and its full six-coordinate gradient. The static capture imbalance is a normal coordinate, and a transverse path through the hypersurface produces logarithmic escape of the late root.

4. [Principal-eigenvalue concavity theorem](ROBIN_PRINCIPAL_EIGENVALUE_CONCAVITY_THEOREM.md)  
   Proves that, at fixed interface position, the principal Robin eigenvalue is strictly increasing and jointly concave in the three layer diffusivities and two wall reactivities. It gives Hellmann--Feynman and spectral second-derivative formulas.

5. [Spectral capture-response sensitivity theorem](ROBIN_SPECTRAL_CAPTURE_RESPONSE_SENSITIVITY_THEOREM.md)  
6. [Quantitative persistence of filtered-response log-concavity](ROBIN_QUANTITATIVE_LOG_CONCAVITY_PERSISTENCE_THEOREM.md)  
7. [Local-time Taylor bounds and crossing-time stability](ROBIN_LOCAL_TIME_TAYLOR_AND_CROSSING_STABILITY_THEOREM.md)  
8. [Laplace-measure representation and strict log-convexity](ROBIN_LAPLACE_MEASURE_AND_LOG_CONVEXITY_THEOREM.md)  
9. [Duhamel and transmission-shape sensitivity theorem](ROBIN_DIFFUSIVITY_INTERFACE_DUHAMEL_THEOREM.md)  
10. [Six-parameter filtered-curvature bound lemma](ROBIN_SIX_PARAMETER_FILTERED_CURVATURE_BOUND_LEMMA.md)  
    Gives an exact formula for each coordinate derivative of the rescaled log-curvature and an algebraic bound for \(M_\eta\) in terms of finitely many response jets. The Duhamel triangular convolution and spectral expansion provide the analytic route to those jet bounds; the explicit numerical radius remains to be evaluated.
   Gives exact heat-kernel and cumulative-capture derivatives with respect to all three diffusivities by Duhamel's formula, and the moving-interface derivative through the continuous transmission flux, with the positive sign fixed by the differentiated transmission eigen-equation and transfer-root check: \(J^2(1/D_2-1/D_1)\). It also supplies resolvent and second-variation representations.
9. [Two-sided Laplace-measure representation](ROBIN_TWO_SIDED_LAPLACE_MEASURE_THEOREM.md)  
   Gives dual positive-measure representations for \(1+\Delta\) in the right reactivity and \(1-\Delta\) in the left reactivity. Their log-curvatures are tilted local-time variances, and the resulting root-sensitivity formulas fix the early/late sign directions for both walls.
   Represents \(1+\Delta\) as the Laplace transform of a finite positive boundary-local-time measure. Its logarithmic curvature is exactly the variance under the exponentially tilted measure, giving strict log-convexity and cumulant formulas of every order.
   Gives all-order parameter derivative bounds, signed Taylor remainders, and a Lipschitz theorem for simple crossing times. Reusing the certified \(10^{-12}\) slice slope and the benchmark crossing bracket sharpens the uniform first-root enclosure without new spectral calculations.
   Reduces the explicit six-parameter neighborhood to a compact-time curvature margin, explicit formulas for the rescaled-curvature parameter derivative, parameter-derivative bounds, and uniform optical/threshold endpoint estimates. It gives a formula for the radius once those analytic constants are bounded.
   Differentiates the full physical capture response through its static term, eigenvalues, and modal coefficients, then gives first- and second-order implicit sensitivity formulas for simple crossing times.

## Logical structure

The proof architecture is
\[
\text{local-time order}
\Longrightarrow
\text{all-order reactivity response}
\Longrightarrow
\text{root-motion signs},
\]
and
\[
\text{spectral perturbation}
\Longrightarrow
\text{capture-response derivatives}
\Longrightarrow
\text{crossing-time derivatives}.
\]
The static resistance formula supplies the bifurcation surface and the late-root asymptotics.

## Review gate

Before these notes are treated as a merged theorem package, review:

- the normalization of boundary local time against the Robin flux convention;
- strict positivity of the local-time expectations for every \(t>0\);
- the quadratic-form domain and spectral perturbation formulas;
- termwise parameter differentiation of the modal series on compact positive-time intervals;
- the generalized Rolle multiplicity argument in the static-imbalance theorem;
- the uniform spectral remainder needed for the two-term late-root expansion.

The established \(\kappa_R\in[4-10^{-12},4+10^{-12}]\) computer-assisted slice certificate remains archived separately in the research branch. The wider \(10^{-10}\) candidate remains subject to its own reproducibility audit. Neither numerical result is upgraded by this theory-only bundle.

11. [Coercive lower bound for the transfer residual](ROBIN_TRANSFER_RESIDUAL_COERCIVITY_BOUND.md)  
    Uses the energy identity for the left-normalized homogeneous resolvent solution to prove \(|\mathscr D|\ge\kappa_{L,\min}/U_{Q,\Omega}\). A closed scalar matrix-norm envelope then gives an explicit finite-Bromwich-segment lower bound without complex root searches or direct interval minimization of the residual.
13. [Explicit norm bounds for the six transfer-matrix derivatives](ROBIN_TRANSFER_MATRIX_DERIVATIVE_NORM_BOUNDS.md)  
    Gives closed Frobenius-norm envelopes for each layer matrix and its diffusivity/width derivatives, propagates them through \(T_3T_2T_1\), and bounds all six derivatives of the scalar transfer residual and capture transforms.
14. [Independent sign audit for the moving-interface shape derivative](ROBIN_INTERFACE_SHAPE_SIGN_AUDIT.md)  
    Differentiates the transmission eigen-equation at the moving interface and checks against the transfer-root derivative, fixing the coefficient as \(D_2^{-1}-D_1^{-1}\). At the benchmark this gives \(\partial_z\lambda_n=(99/25)J_n^2\ge0\).
15. [Explicit norm bounds for the six transfer-matrix derivatives](ROBIN_TRANSFER_MATRIX_DERIVATIVE_NORM_BOUNDS.md)  
    Gives closed Frobenius-norm envelopes for the layer matrices and all six product derivatives, then writes both source numerators and all six derivatives explicitly. Quotient estimates for \(\widehat A_L,\widehat A_R\) reduce the response-transform derivatives to named scalar bounds.

16. [Six-parameter normal form of the static capture-balance hypersurface](ROBIN_STATIC_TIE_SIX_PARAMETER_NORMAL_FORM.md)  
    Gives the exact benchmark normal vector of \(d_\infty\), the five-dimensional tangent equation, and an explicit parameterization of the static-tie hypersurface by solving for \(\kappa_R\).
17. [Q1 exact normal-chart physical-box enclosure](certify_q1_normal_chart_output.json)  
    Uses exact Fraction arithmetic at all 64 vertices with five relative tangential half-widths \(10^{-10}\) and normal coordinate \(\nu=d_\infty\in[-10^{-10},10^{-10}]\). Proves the inverse-chart denominator is positive and encloses \(\kappa_R\) in \([3.9999999931,4.0000000069]\). This certifies physical admissibility only, not filtered curvature or crossing count.

18. [Q1 principal-eigenvalue 64-corner diagnostic](diagnose_q1_lambda1_corners_output.json)  
    Solves the first transfer-matrix root at all 64 Q1 vertices with 50-digit mpmath arithmetic. This is a corner diagnostic, not a continuous-box eigenvalue enclosure.

19. [Q1 continuous-box principal eigenvalue and interface sensitivity certificate](certify_q1_lambda1_interval_output.json)  
    Uses 60-digit mpmath.iv interval evaluation of the full Q1 transfer residual, its root derivative, and six mean-value interval-Newton intersections. Layerwise positivity of the eigenfunction identifies the root as \(\lambda_1\) by Sturm oscillation; the output also encloses \(\partial_z\lambda_1\).

20. [Q1 continuous-box six-coordinate gradient of the principal eigenvalue](certify_q1_lambda1_six_derivatives_output.json)  
    Analytically differentiates the three transfer matrices in all six coordinates and applies interval implicit differentiation on the continuous root enclosure. All six \(\partial_\alpha\lambda_1\) intervals are strictly positive; the interface derivative is independently checked using the normalized flux shape formula.

21. [Q1 benchmark first-mode capture amplitudes and sensitivities](diagnose_q1_first_mode_amplitudes_output.json)  
    Computes the normalized left/right first-mode capture coefficients and their six pointwise parameter derivatives using 60-digit mpmath, re-solving the transfer root and evaluating exact layerwise norm integrals. Benchmark diagnostic only, not a continuous-Q1 enclosure.

22. [Corrected benchmark first-four-mode spectrum](diagnose_benchmark_first_four_modes_output.json)  
    Uses a dense characteristic-residual scan to avoid skipped roots; identifies the second mode at \(k_2=3.9750626491\ldots\). Pointwise benchmark diagnostic only.

23. [Q1 continuous-box higher characteristic-root intervals](certify_q1_modes_2_to_4_intervals_output.json)  
    Proves opposite endpoint signs and a strict sign of \(F_k\) on each of three brackets, then applies eight mean-value interval-Newton intersections. Each bracket contains one unique root for every Q1 parameter; Sturm ordinal indices are not established by this certificate.

24. [Q1 continuous Sturm ordinal indices for modes 2--4](certify_q1_higher_mode_sturm_indices_output.json)  
    Uses 60-digit interval phase propagation in each layer and strict inclusion/exclusion of every zero threshold. The three root branches have exactly 1, 2, and 3 interior zeros, establishing Sturm indices 2, 3, and 4 uniformly on Q1.

25. [Q1 continuous intervals for the first four modal capture amplitudes](certify_q1_modal_amplitudes_1_to_4_output.json)  
    Propagates the continuous root intervals through the layered eigenfunction and exact layerwise (L^2)-norm integrals, then encloses all eight left/right modal coefficients by outward interval arithmetic. Parameter derivatives and spectral tails remain open.

26. [Six-coordinate derivatives of normalized modal capture amplitudes](ROBIN_MODAL_AMPLITUDE_SIX_PARAMETER_DERIVATIVE_THEOREM.md)  
    Gives the implicit eigenroot derivative, the moving-interface normalization derivative (whose boundary terms cancel by continuity), and explicit logarithmic formulas for all left/right modal-amplitude derivatives.

27. [Q1 interval certificate for all 48 first-four modal-amplitude derivatives](certify_q1_modal_amplitude_derivatives_1_to_4_output.json)  
    Uses seven-slot forward-mode interval dual arithmetic: six physical coordinates plus an independent spectral-root slot. Combines implicit root differentiation, layered state propagation, exact layerwise norm primitives, and quotient differentiation. All 48 intervals contain independent 50-digit benchmark derivatives.

28. [Uniform modal growth and incomplete-Gamma spectral-tail theorem](ROBIN_UNIFORM_MODAL_SPECTRAL_TAIL_THEOREM.md)  
    Establishes uniform \(\lambda_n\asymp n^2\), \(c_{in}=O(n^{-2})\), \(\partial_\alpha c_{in}=O(n^{-1})\), and \(\partial_\alpha\lambda_n=O(n^2)\). The differentiated response-jet tail on positive-time compact intervals is reduced to an incomplete-Gamma envelope; numerical constants remain to be certified.
