# Unified capture-reversal theory map (2026-12-08)

## Paper identity
**Cumulative-Capture Reversals in Diffusive Transport: Shape Constraints, Spectral Cancellation, and a Three-Layer Application**
Target: Journal of Physics A: Mathematical and Theoretical.

## Physical interpretation
The Discussion includes a compact application subsection for an internally sourced layered slab with two partially absorbing collection faces. It defines the finite-time allocation fractions Phi_L=A_L/(A_L+A_R), Phi_R=A_R/(A_L+A_R), and the total capture yield C=A_L+A_R=1-int p dx. The pair (C,Phi_L) separates collected yield from its two-face allocation. The total-yield derivative is C'=j_L+j_R, while the allocation-imbalance derivative is Delta_cap'=j_L-j_R, converts the certified crossing time to physical units t_cross^phys=(L^2/D_ref)t_cross, and identifies joint yield/allocation as a design observable for two-sided reactive membranes and porous catalytic layers. The discussion cites Tran, Meldon, and Sontag (2021) for transient bilayer composite diffusion with external mass-transfer resistance.

## Proof-audit updates
The general spectral-cancellation theorem now states the (C^1) rank condition, continuity of finite spectral data, uniform gaps through the first uncancelled mode, and polynomial spectral-tail bounds. The Supplementary Material expands the necessity and sufficiency arguments and gives the explicit (P_m) upper-bound operator. The two-layer minimum proof now includes the terminal characteristic derivative, scaled transfer-matrix bounds, modal coefficient mixed-derivative estimate, and uniform Gaussian-tail conclusion.

## Independent review package
The theorem-by-theorem checklist is archived in research/UNIFIED_CAPTURE_REVERSAL_EXTERNAL_REVIEW_CHECKLIST_2026-12-08.md. It fixes the review scope across model normalization, local crossing bounds, finite/late multiple crossings, the general spectral theorem, the two-layer obstruction, and physical observables.

## Explicit originality/contribution map
1. Shape-theoretic zero counting: exact first-mode derivative-response ratio, strict log-concavity, and two-stage Rolle reduction for the physical cumulative-capture difference.
2. Local parameter theory: exact one-crossing benchmark, continuous six-dimensional at-most-two theorem, static-balance transition, and logarithmic late-root escape.
3. Constructive multiplicity: certified finite three-crossing point, early-plus-late pair, and three physical reversals after an arbitrary cutoff.
4. General spectral mechanism: rank-controlled cancellation of consecutive low modes with uniform gap/tail hypotheses and Chebyshev interpolation.
5. Structural layer threshold: uniform two-layer late-time sign bound paired with a three-layer late-triple construction.

## Paper architecture
Section 2 now formalizes the filtered-response/Rolle mechanism as Proposition 2.1, with explicit assumptions on the integrating-factor identity, positive filtered derivative, endpoint/sign structure of the response ratio, and strict log-concavity. The proposition proves the two-zero bound directly for the physical cumulative signal.

The revised manuscript follows four stages: (1) physical motivation from finite-time competition between capture channels; (2) a general mathematical framework with filtered-response/shape analysis and a rank-controlled spectral-cancellation theorem; (3) the three-layer Fick--Robin system as the principal application; and (4) a Discussion subsection specifying transfer criteria for other transport models. The two-layer obstruction is presented after the three-layer multiple-crossing constructions as the application-specific minimality result.

## Final theory-first build
The motivation-method-application-transfer version has compiled successfully in GitHub Actions #228 (run ID 48014826425; source 75103759cd04649bef4b542fc1897b985d5e5b0c). Main manuscript: 19 pages; Supplementary Material: 28 pages. The artifact hash is cc7b64d0daa1a63f535b93cefd005084126159b90b4d21a16a48dffb41f74aca. PDF pages covering the new architecture, physical application, transfer criteria, and the general spectral/two-layer proofs have been visually inspected.

## Main theorem hierarchy
1. Exact-one benchmark: \(\kappa=4\), widths \((25/66,4/33,1/2)\), diffusivities \((25,1/4,1)\); one simple zero in \((0.06411105444155,0.06411105444156)\).
2. Q1 robustness: for every \(\theta\in\mathcal Q_1\), at most two distinct positive-time zeros, tangencies included. Q1 evidence remains on PR #9 / branch theory/parameter-sensitivity-theorems-2026-12-06; 19 manifest checks pass. The independent audit replayed a two-panel smoke slice, not the complete 192-panel pre-threshold run.
3. Static imbalance: \(d_\infty=(\mathcal R_R-\mathcal R_L)/(\mathcal R_R+\mathcal R_L)\). Under the filtered-ratio and endpoint hypotheses, the count is one for \(d_\infty\le0\), two for \(d_\infty>0\); the late root escapes logarithmically.
4. Finite triple benchmark: \(\kappa=6.5\), widths \((0.0868,0.4132,0.5)\), diffusivities \((625,100/121,1)\); three simple zeros in the archived brackets in research/EXACTLY_THREE.md.
5. Late pair: critical \(\kappa_*\simeq5.6973105367406523\), \(d_\infty=c_1=0,c_2>0\); one early root near 0.01266184 and two additional roots can be placed after any prescribed cutoff.
6. Late triple: critical \((D_1,D_2,D_3)=(4,D_2,1)\), \(h\simeq0.20448868701134\), \(D_2\simeq0.6583335027765\), \(\kappa\simeq7.6171345835013\); \(d_\infty=c_1=c_2=0,c_3<0\); three simple physical zeros can all be placed after any prescribed cutoff.
7. General spectral cancellation: vanishing of the first \(m\) coefficients and rank \(m\) of the coefficient map yield \(m\) arbitrarily late simple zeros, under uniform spectral gaps and tails. The necessity direction identifies the same low-order vanishing for escaping \(m\)-zero sequences.
8. Two-layer obstruction: on compact positive normalized two-layer parameter sets with midpoint source and equal positive Robin reactivities, a common late-time threshold fixes the final ordering. Thus three layers are minimal for arbitrarily late triple reversals in this class.
9. Parameter sensitivity: local-time representations give all-order signed derivatives and two-sided Laplace-measure log-convexity in the Robin reactivities; the early and late roots move in opposite directions. The principal eigenvalue is increasing and jointly concave in the five affine form parameters at fixed interface position. Duhamel and transmission-flux formulas give exact derivatives in the three diffusivities and interface position. Simple-root sensitivities are explicit in all six coordinates.

## Distinction of counted quantities
The physical crossing count always means zeros/sign changes of \(\Delta_{\rm cap}=A_L-A_R\). Zeros of \(J=(\partial_t+\lambda_1)\Delta_{\rm cap}\) or weighted \(W=e^{\lambda_2t}(\partial_t+\lambda_1)\partial_t\Delta_{\rm cap}\) are auxiliary filtered zeros and are not physical reversals.

## Static-tie normal vector correction
At \(\theta_0=(25,1/4,1,25/66,4,4)\), in coordinate order \((D_1,D_2,D_3,z,\kappa_L,\kappa_R)\),
\[
\nabla d_\infty(\theta_0)=
(1/2475,128/99,-1/3,66/25,1/24,-1/24).
\]
The earlier \(64/99\) value for the \(D_2\) component is incorrect and is superseded here.

## Evidence and provenance pointers
- Exact-one: research/ROBIN_EXACT_ONE_CROSSING_REFINEMENT.md, research/certify_benchmark_comparison_output.txt, provenance file, source snapshot commit 23d65c0b3d142b371def40cef8e91dfe044e2baa.
- Q1: PR #9, research/Q1_GLOBAL_AT_MOST_TWO_CROSSINGS_MANIFEST.json, raw panel ledgers and SHA-256 records.
- Finite triple: research/EXACTLY_THREE.md, verify.py, upper.py, spectral.py, times.py, and the 2026-12-08 local replay bundle; all replay checks passed.
- Late pair: research/LATE_PAIR_COUNT.md, research/certify_late_pair.py, research/certify_folds.py, research/upper.py, research/late_pair_output.txt.
- Late triple I: research/LATE_TRIPLE.md, research/late_triple.py, research/fold.py, research/late_triple_output.txt.
- Late triple II: research/one_inverse_late_triple.py, research/fold.py, research/one_inverse_late_triple_output.txt.
- General spectral criterion and two-layer minimum: research/LATE_CROSSING_THEOREM.md.

## Parameter-theory source records
The supplementary parameter-sensitivity section integrates the analytic records from branch theory/parameter-sensitivity-theorems-2026-12-06: ROBIN_LOCAL_TIME_TAYLOR_AND_CROSSING_STABILITY_THEOREM.md; ROBIN_REACTIVITY_MONOTONICITY_AND_ROOT_MOTION_THEOREM.md; ROBIN_TWO_SIDED_LAPLACE_MEASURE_THEOREM.md; ROBIN_PRINCIPAL_EIGENVALUE_CONCAVITY_THEOREM.md; ROBIN_SPECTRAL_CAPTURE_RESPONSE_SENSITIVITY_THEOREM.md; ROBIN_DIFFUSIVITY_INTERFACE_DUHAMEL_THEOREM.md; ROBIN_STATIC_TIE_HYPERSURFACE_AND_MULTIPARAMETER_ESCAPE_THEOREM.md; and the corrected ROBIN_STATIC_TIE_SIX_PARAMETER_NORMAL_FORM.md. The corrected D2 normal component is 128/99 and the corresponding tie-chart derivative is 1024/33. The explicit Q1 box remains the continuous-box certified domain; the compact-curvature persistence route is reserved for a future quantitative extension once its finite derivative bound is enclosed.

## Reproducibility boundary
No Q1 or exact-one roots, residues, or panels were recomputed for manuscript assembly. Late-pair/late-triple source and native-output hashes are in UNIFIED_CAPTURE_REVERSAL_PROVENANCE_2026-12-08.json. Historical hardware and package-version metadata for the older late-pair and late-triple runs remain unrecorded in their native outputs. The finite-three executable archive has been recovered and replayed locally; its source, input, outputs, and runtime are recorded. Historical runtime details for the older late-pair/triple runs remain absent.

## Fixed acceptance criteria
- [x] All core physical theorems integrated into the main manuscript.
- [x] Q1 and late-time certificate descriptions integrated into Supplementary Material.
- [x] Physical and auxiliary filtered zeros explicitly distinguished.
- [x] Corrected static normal vector used.
- [x] Explicit epsilon/normal-displacement construction proves the early-plus-two-late crossing theorem.
- [x] General spectral-cancellation theorem includes the C1 rank condition, locally Lipschitz low eigenvalues, uniform first m+1 gaps, and polynomial spectral-tail bounds; necessity and sufficiency proofs are expanded.
- [x] Two-layer obstruction proof includes the terminal characteristic derivative and uniform modal coefficient/tail estimates.
- [x] Physical application section includes finite-time capture yield, allocation, flux identities, physical-time scaling, and membrane literature context.
- [x] Robin-local-time crossing-time sensitivity signs are corrected and verified in the compiled supplement.
- [x] GitHub Actions run 48006556104 compiled both PDFs successfully at head 68cab12f575ef0f2ba474c60bfc9c2ccbc47e49c (17-page main, 25-page Supplementary Material); artifact SHA-256 5836544b573e13b3f7818554bfd6f804d08951506219ff07a5952b55b1ff01e7. The physical-interpretation subsection was visually checked on pages 15-16.
- [x] PDF visual inspection and text extraction; physical application pages 15-16 and proof pages 18-21 are clean.
- [x] Bibliography audit: all 10 main-text citation keys resolve; no duplicate bibliography keys.
- [x] Static LaTeX checks: labels, references, environments, and braces pass.
- [ ] Local compilation on the ChatGPT container (source retrieval was blocked by its network boundary; CI is the current build record).
- [x] Recover and locally replay the finite-three executable package; archive source/input/output hashes and current runtime.
- [ ] Independent review of integrated proof chain before merge.
