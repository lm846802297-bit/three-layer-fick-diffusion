# Independent review checklist: unified Fick--Robin capture-reversal paper

Target manuscript: **Cumulative-Capture Reversals in Diffusive Transport: Shape Constraints, Spectral Cancellation, and a Three-Layer Application**

Review purpose: verify the logical chain connecting the analytical theorems to the archived interval and spectral certificates. Existing certified calculations are to be inspected and selectively replayed; the review does not require repeating the full parameter scans.

## A. Model and normalization

- [ ] Check the forward diffusion operator, interface continuity of concentration and flux, Robin signs, and unit point-source normalization.
- [ ] Check the dimensionless groups \(D_i/D_{\rm ref}\), \(\kappa_{\rm phys}L/D_{\rm ref}\), and \(t=t_{\rm phys}D_{\rm ref}/L^2\).
- [ ] Check that \(A_L+A_R=1-\int p\,dx\) and that \(j_L=\kappa_Lp(0,t)\), \(j_R=\kappa_Rp(1,t)\).

## B. Local crossing-count theory

- [ ] Verify the abstract filtered-response criterion, including F(0)=H(0)=0, the first-order integrating-factor identity, positivity of P_L, endpoint/sign conditions on r, and strict log-concavity.
- [ ] Verify the first-mode transformation \(J=(\partial_t+\lambda_1)\Delta_{\rm cap}\) and the normalized derivative-response ratio.
- [ ] Verify the strict log-concavity argument, the X-component identity for \(R_X<0\), and the interval-certified curvature decomposition on \(\mathcal Q_1\), including the moving-threshold endpoint inequality.
- [ ] Check the Rolle reduction, including multiplicity/tangency handling, and the exact-one central benchmark root bracket.
- [ ] Check the static branch-resistance imbalance, the corrected normal component \(\partial_{D_2}d_\infty=128/99\), the one--two crossing classification, and the logarithmic late-root asymptotic.

## C. Finite and late multiple crossings

- [ ] Finite-three benchmark: verify the exact input hash, four source hashes, 120 Sturm-indexed modes, seven interval slabs, three root brackets, late-tail bound, and dual inverse-Laplace checks.
- [ ] Late pair: verify the sign change of \(c_1\) along the static-tie path, the transverse control of \(d_\infty\), the weighted second-mode tail inequality, the sign of \((\partial_t+\lambda_1)\partial_t\Delta_{\rm cap}\), and the Rolle/unimodality upper bound.
- [ ] Late triple: verify the Krawczyk critical point and Jacobian, the reduction to rank three of \(D(d_\infty,c_1,c_2)\), the sign of \(c_3\), Chebyshev interpolation at positive offsets, and the weighted three-factor tail dominance.

## D. General spectral-cancellation theorem

- [ ] Check the stated \(C^1\) rank-\(m\) coefficient map, local Lipschitz continuity of \(\lambda_0,\ldots,\lambda_m\), uniform gaps through \(\lambda_{m+1}-\lambda_m\), Weyl lower bound, and polynomial coefficient bounds.
- [ ] Verify necessity by the first surviving mode and repeated weighted Rolle reduction.
- [ ] Verify sufficiency by the local submersion chart, exponentially scaled low-mode coefficients, \(C^1\) convergence of the rescaled spectral sum, and Chebyshev interpolation.
- [ ] Check that the \(P_m\) operator gives the matching local upper bound on the number of late zeros.

## E. Two-layer obstruction and three-layer minimum

- [ ] Verify \(d_\infty\) is bounded below by \(c_0h|D-1|\) on the compact positive parameter set.
- [ ] Check \(F_k(k_n)=-2N_n/y_n(1)\), the scaled transfer-matrix bounds, and the uniform lower bound on \(N_n\).
- [ ] Check the polynomial mixed derivative bound for \(c_n\), its vanishing on \(h=0\) and \(D=1\), and the resulting uniform Gaussian spectral tail.
- [ ] Confirm the minimality statement is restricted to the stated midpoint-source, equal-Robin, ideal-interface, compact-positive two-layer class.

## F. Physical interpretation and provenance

- [ ] Check \(\mathcal C=A_L+A_R\), \(\Phi_L=A_L/\mathcal C\), \(\Phi_R=A_R/\mathcal C\), \(\mathcal C'=j_L+j_R\), and \(\Delta_{\rm cap}'=j_L-j_R\).
- [ ] Check the physical crossing-time conversion and the branch-resistance formula for eventual allocation.
- [ ] Check the application discussion is framed as a model-based design interpretation, with the bilayer membrane paper cited as related context.
- [ ] Check source/input/output hashes and distinguish current replay environments from historical metadata absent in older runs.
- [ ] Confirm the submitted Journal of Statistical Physics manuscript remains independent.

## Acceptance decision

The integrated paper is ready for promotion after all theorem-level items above are resolved and the reviewer records either approval or a finite list of concrete corrections. The LaTeX build and PDF inspection are already archived in research/UNIFIED_CAPTURE_REVERSAL_PROVENANCE_2026-12-08.json.


## Author-side integration status (2026-12-08)

The current manuscript revision now places the X-component curvature identity, the Q1 moving-threshold endpoint estimate, the second-filtered late-pair upper bound, and the late-triple rank-three reduction directly in Supplementary Sections S4, S8, S10 and S11. The checklist items above remain open for independent reviewer verification.
