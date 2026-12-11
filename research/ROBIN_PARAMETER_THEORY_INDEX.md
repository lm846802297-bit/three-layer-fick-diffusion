# Robin parameter theory and Q1 certificate index

**Repository:** \`lm846802297-bit/three-layer-fick-diffusion\`  
**Branch:** \`theory/parameter-sensitivity-theorems-2026-12-06\`  
**Purpose:** durable research archive for parameter theory, Q1 proof certificates, and their provenance.

This bundle contains two distinct classes of results:

1. **Completed Q1 proof package.** The six-dimensional at-most-two-crossings theorem has a complete proof chain and a one-pass acceptance manifest with 19/19 checks passing.
2. **General parameter-theory results and reductions.** Several exact analytic identities are established. Some broader quantitative extensions remain reductions with explicit outstanding interval bounds; those are identified below and are not promoted to completed numerical theorems.

The bundle does not alter the manuscript source or the frozen submission PDFs.

## 1. Completed Q1 crossing-count theorem

The central result is

\[
\boxed{
\#\{t>0:A_L(t;\theta)=A_R(t;\theta)\}\leq 2
\qquad\text{for every }\theta\in\mathcal Q_1 .
}
\]

Tangencies are included in the distinct-zero count. The proof uses the exact first-mode/Rolle reduction, positivity of \(P_L\), strict log-concavity of the transformed response ratio on its positive component, and the global sign of \(P_R\).

The certificate chain is:

- [Q1 theorem and proof reduction](Q1_AT_MOST_TWO_CROSSINGS_THEOREM_2026-12-08.md)
- [Exact first-mode/Rolle reduction](Q1_GLOBAL_AT_MOST_TWO_CROSSINGS_REDUCTION.md)
- [Global reverse-hazard gap](Q1_DELTA_GLOBAL_COMPACT_COVER_2026-12-08.md)
- [Short-time curvature certificate](Q1_SHORT_TIME_CURVATURE_CERTIFICATE.md)
- [Late-time curvature and moving-threshold certificate](Q1_LATE_TIME_CURVATURE_AND_THRESHOLD_CERTIFICATE.md)
- [Post-threshold spectral-edge sign certificate](Q1_POSTTHRESHOLD_MODAL_EDGE_SIGN_CERTIFICATE_2026-12-08.md)
- [Independent review audit](Q1_PR9_REVIEW_AUDIT_2026-12-08.md)
- [Machine-readable acceptance manifest](Q1_GLOBAL_AT_MOST_TWO_CROSSINGS_MANIFEST.json)

The final acceptance manifest records 19/19 checks passing and zero failed checks. Its quantitative components include:

| Component | Certified coverage |
|---|---:|
| Short-time curvature | 169 adjacent rational panels |
| Pre-threshold curvature | 192 panels |
| Post-threshold reverse-hazard gap | 768 panels |
| Combined compact reverse-hazard ledger | 960 panels |
| Central response jet | 46 modal branches; 64 time panels |
| Independent benchmark derivative checks | 126 checks at 90-digit precision |
| Late spectral-edge sign | Strict positive mode-dominance margin |

The moving threshold is enclosed by \(0.10460<t_*(\theta)<0.10464\). The minimum outward lower bound of the 960-panel reverse-hazard ledger is

\[
13.0535615320362788941955787741691598858794349>0.
\]

The late-time mode-2 contribution dominates the complete higher-mode tail with a strict margin greater than \(0.02587290460034\).

### Q1 reproducibility qualification

The native 192-panel pre-threshold output is retained and its provenance is recorded. The independent review ran a two-panel smoke replay of the driver; it did **not** recompute the complete 192-panel ledger. The full raw panel arrays are retained in the companion reproducibility bundle, while this repository carries the compact per-panel lower-bound ledgers, source/input references, summaries, and hashes. This distinction is part of the record.

## 2. Completed analytic parameter results

These notes establish analytic formulas and theorems independently of the Q1 interval package:

1. [Reactivity monotonicity and crossing-root motion](ROBIN_REACTIVITY_MONOTONICITY_AND_ROOT_MOTION_THEOREM.md). Boundary-local-time threshold coupling gives exact monotonicity and signed parameter derivatives. Statements about a particular crossing branch use the stated simple-root and spectral hypotheses.
2. [Principal Robin eigenvalue concavity](ROBIN_PRINCIPAL_EIGENVALUE_CONCAVITY_THEOREM.md). At fixed interface position, the principal eigenvalue is increasing and jointly concave in the three diffusivities and two Robin reactivities.
3. [Duhamel and transmission-shape sensitivity](ROBIN_DIFFUSIVITY_INTERFACE_DUHAMEL_THEOREM.md). Gives exact heat-kernel and response derivatives for diffusivity changes and the moving interface, including the transmission-flux shape formula.
4. [Two-sided Laplace-measure representation](ROBIN_TWO_SIDED_LAPLACE_MEASURE_THEOREM.md). Represents reactivity responses through positive boundary-local-time measures and identifies their logarithmic curvature with tilted variances.
5. [Local-time Taylor bounds and crossing stability](ROBIN_LOCAL_TIME_TAYLOR_AND_CROSSING_STABILITY_THEOREM.md). Gives exact Taylor remainders and implicit sensitivity formulas for simple crossing times.
6. [Six-coordinate modal-amplitude derivatives](ROBIN_MODAL_AMPLITUDE_SIX_PARAMETER_DERIVATIVE_THEOREM.md). Gives implicit root and normalized-amplitude derivative formulas.

## 3. Certified Q1 spectral and response data

The following outputs have distinct scopes; pointwise diagnostics are not presented as continuous-box certificates.

- [Q1 normal-chart physical-box enclosure](certify_q1_normal_chart_output.json): exact-rational vertex enclosure of physical admissibility.
- [64-corner principal-eigenvalue diagnostic](diagnose_q1_lambda1_corners_output.json): pointwise corner diagnostic.
- [Continuous-box principal eigenvalue interval](certify_q1_lambda1_interval_output.json) and [six-coordinate derivative intervals](certify_q1_lambda1_six_derivatives_output.json).
- [Continuous higher-root intervals](certify_q1_modes_2_to_4_intervals_output.json) and [Sturm ordinal-index certificate](certify_q1_higher_mode_sturm_indices_output.json).
- [First-four modal-amplitude intervals](certify_q1_modal_amplitudes_1_to_4_output.json) and [48 first-four amplitude-derivative intervals](certify_q1_modal_amplitude_derivatives_1_to_4_output.json).
- [46-mode response-jet output](q1_response_jet_output.json), [modal archive index](q1_response_jet_modal_archive_index.json), [panel archive index](q1_response_jet_panel_archive_index.json), and [response-jet provenance](q1_response_jet_provenance.json).

The 46-mode response-jet output records 126 independent 90-digit derivative checks and the Q1-specific filtered-curvature bounds. In particular,

\[
M_{\rm relative}=542786.1336644481\ldots,
\qquad
\rho_{\rm central}>1.31783027538\times10^{-6},
\]

while the Q1 relative radius is bounded above by \(1.73943237868\times10^{-9}\). The corresponding central persistence check passes. The spectral tail after mode 46 is below \(2.918\times10^{-16}\) on the central interval and below \(3.054\times10^{-16}\) on the threshold bracket.

## 4. General quantitative extensions: current open tasks

The following notes provide analytic reductions, formulas, and bounds. Their general extensions remain separate from the completed Q1 crossing theorem.

- [Quantitative persistence of filtered-response log-concavity](ROBIN_QUANTITATIVE_LOG_CONCAVITY_PERSISTENCE_THEOREM.md): the Q1-specific persistence radius is evaluated by the response-jet certificate. A broader radius for a general preliminary parameter ball, with uniform endpoint constants, remains open.
- [Six-parameter filtered-curvature lemma](ROBIN_SIX_PARAMETER_FILTERED_CURVATURE_BOUND_LEMMA.md): the Q1-specific central response-jet bound is supplied by the companion output. The general contour-jet envelope and its transfer to arbitrary compact boxes remain a separate quantitative task.
- [Uniform modal growth and spectral-tail theorem](ROBIN_UNIFORM_MODAL_SPECTRAL_TAIL_THEOREM.md): the Q1 constants and derivative-tail bounds are certified; the theorem's broader analytic framework remains useful beyond the particular Q1 assembly.
- [Transfer-residual coercivity bound](ROBIN_TRANSFER_RESIDUAL_COERCIVITY_BOUND.md) and [transfer-matrix derivative norm bounds](ROBIN_TRANSFER_MATRIX_DERIVATIVE_NORM_BOUNDS.md): reduce uniform response bounds to finite scalar interval maximizations. Those general interval minima/maxima are not claimed as completed here.
- [Static-tie hypersurface and multiparameter escape](ROBIN_STATIC_TIE_HYPERSURFACE_AND_MULTIPARAMETER_ESCAPE_THEOREM.md): gives the normal form and local escape mechanism; extensions beyond the stated local hypotheses require their own uniform remainder bounds.

The wider \(\kappa_R\in[4-10^{-10},4+10^{-10}]\) candidate remains subject to its own reproducibility audit. The established \([4-10^{-12},4+10^{-12}]\) slice certificate is a separate result.

## 5. Provenance and review scope

The Q1 proof package preserves exact source, input, native-output, archive-fragment, and runtime identifiers in its machine-readable provenance records. No spectral roots or modal coefficients are recomputed by manuscript assembly.

The independent Q1 audit concludes that the at-most-two theorem chain has no blocking mathematical issue within its stated scope. The following broader theorem-family checks remain appropriate before those extensions are used as standalone manuscript claims:

- boundary-local-time normalization against the Robin flux convention;
- positivity of local-time expectations for every \(t>0\);
- quadratic-form domains and spectral perturbation formulas;
- termwise parameter differentiation on compact positive-time intervals;
- generalized Rolle multiplicity arguments in the static-imbalance theorem;
- uniform spectral remainders in higher-order late-root expansions.

These open checks do not change the completed Q1 at-most-two theorem or its 19/19 acceptance record.
