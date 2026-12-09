# Manuscript review remediation — 2026-12-08

## Baseline and scope

The revision branch is based on the then-current `main` manuscript. This pass addresses proof closure, exact formula consistency, the scope of the parameter-space crossing claim, and archival of the explicit one-parameter transition certificate. Existing certified spectra and interval calculations are reused; no spectral roots were recomputed in this pass.

## Accepted mathematical corrections

1. **S5 scalar comparison.** The supplement now gives the weighted identity
   \[
   \Delta(t)=\int_0^t w_t(u)\left\{\psi_X'(u)+[h_T(t)+h_X(t)][-h_X'(u)]\right\}\,du
   \]
   and derives the scalar lower bound by retaining the positive interval \([\varepsilon,2\varepsilon]\) and bounding the negative interval \((0,u_\psi)\). The global single-minimum property of \(\psi_X\) is stated with its complete sign partition. The logarithmic-score bounds for \(f_Z\) are used only at arguments \(s\ge\varepsilon\), since \(t\ge2\varepsilon\) and \(v\le\varepsilon\) imply \(t-v\ge\varepsilon\).

2. **S4.1 score estimate.** The statement \(q_X'(t)>0\) for \(t\ge0.0231\) is supported by the \(Q_2=f_Xf_X''-(f_X')^2\) Taylor-box certificate on \([0.0231,0.025]\), followed by first-pair spectral dominance on \([0.025,\infty)\). The local private-file references have been removed.

3. **Late-pair upper bound.** The main text now uses
   \[
   \mathcal P_2=(\partial_t+\lambda_1)\partial_t,\qquad
   \frac{d}{dt}\left(e^{\lambda_1t}\Delta_{\rm cap}'(t)\right)
   =e^{\lambda_1t}\mathcal P_2\Delta_{\rm cap}(t)<0,
   \]
   rather than the false assertion \(G''<0\) for \(G=e^{\lambda_1t}\Delta_{\rm cap}\). S10 uses the neighbourhood-uniform bounds \(g_2^{\min},g_2^{\max}\) and \(\lambda_1^{\max}\) in the two sign choices.

4. **Q1 claim scope.** The six-dimensional box \(\mathcal Q_1\) is used for the at-most-two-zero theorem and the sign of the eventual capture difference. The exact one-versus-two classification is stated on the explicitly certified one-dimensional \(\kappa_R\) slice. The manuscript no longer promotes the conditional classification theorem to an unverified all-\(\mathcal Q_1\) conclusion.

5. **Q1 moving threshold.** The supplement now records both endpoint enclosures:
   \[
   P_R(0.10460,\theta)>0,\qquad P_R(0.10464,\theta)<0,
   \]
   with the outward-rounded numerical intervals from the response-jet output.

6. **Spectral-cancellation theorem.** The main statement now includes the matching local upper bound of \(m\) distinct late zeros. The coefficient-growth assumption is separated from time differentiation, and local uniform convergence of every fixed finite time derivative is stated explicitly.

7. **S13 spectral growth.** The proof now uses the two-sided min--max comparison
   \[
   D_{\min}\pi^2(n-1)^2\le\lambda_n\le D_{\max}\pi^2n^2,
   \]
   yielding \(k_n\le Cn\) as well as the quadratic lower bound.

8. **Resolvent sign.** The hyperbolic resolvent formula in S2.2 now uses \(\mathsf Y_L(q^2)=Y_L(-q^2)\) and \(\mathsf W(q^2)=W(-q^2)\).

## Scope decisions and source checks

- The S16 factor of two in \(\partial_{\kappa_R}d_\infty\), the S9 denominator \(106259009\), the S15.3 local-time exponential variable, and the Q1 physical-coordinate endpoints were already correct in the current `main` source and were not recalculated.
- The second \(D_1=100\) example remains an auxiliary half-spectrum ordering example; it is not presented as a second full late-triple construction.
- The unused Shaked--Shanthikumar supplement reference and internal Q50/Q30 labels were removed. The undefined reflection symbol \(v\) was replaced by \(r_3\). The unresolved \(M_\eta\) continuation sentence was removed.

## Archived evidence

The explicit \(\kappa_R\)-slice certificate, provenance, exact input, six source programs, six native outputs, and the reused wall-box / local-time proof notes have been copied from the existing research branch into this revision branch. Their original hashes and dependency references are retained in the provenance JSON.

## Remaining acceptance work

1. Compile the revised main and supplement locally and inspect the generated PDF and cross-references.
2. Reconcile the separate Q1 continuous-box certificate PR with the manuscript revision before final submission.
3. Add the final figures from native scientific data and complete the notation-table pass.
4. Freeze the source, inputs, native outputs, runtime manifests, and final PDF together after the PR review.

The present pass is complete for the proof and scope corrections listed above. The remaining items are separate acceptance stages, not reasons to reopen the already-certified spectral calculations.
