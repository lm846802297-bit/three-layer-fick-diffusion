# Targeted proof review for PR #34 (2026-12-09)

## Scope and standard

This is an author-side mathematical audit of the integrated proof interfaces. It is not an external referee report. Existing interval and spectral certificates are reused; no spectral roots, modal scans, or interval panels are recomputed.

## 1. S18: one-dimensional crossing count

**Finding:** the earlier S18 proof bounded the number of distinct positive zeros, while the theorem also asserted simplicity. The argument needed to propagate zero multiplicity through the two Rolle reductions.

**Correction integrated:** the proof now sets
\[
F(t)=e^{\lambda_1t}\Delta_{\rm cap}(t),\qquad
H(t)=G_L(t)-G_R(t),
\]
with
\[
F'=\lambda_1e^{\lambda_1t}H,\qquad
H'=G_L'(1-r_{\kappa_R}).
\]
Because \(F(0)=F'(0)=0\) and \(H(0)=0\), generalized Rolle gives at least \(m\) positive zeros of \(1-r_{\kappa_R}\), counted with multiplicity, whenever the positive zeros of \(\Delta_{\rm cap}\) have total multiplicity \(m\).

The interval certificate establishes that \(r_{\kappa_R}\) increases to one nondegenerate maximum and then decreases to zero before becoming negative. Thus \(r_{\kappa_R}=1\) has at most two roots counted with multiplicity: two simple roots, one double root at the maximum, or none. Consequently
\[
\sum_{t>0:\Delta_{\rm cap}(t;\kappa_R)=0}
\operatorname{mult}_t(\Delta_{\rm cap})\le2.
\]
The certified first root is simple, so all positive-time roots are simple. This also closes the possible tangency gap in the \(\kappa_R\ge4\) branch.

**Status:** corrected, compiled, text-extracted, and visually inspected. The exact supplement source is Git blob 301bc7bf652c9e0e165e1014de9bfd3f4eac6d4a; the updated PDF has 36 pages and SHA-256 10d50a65689968473dd085e42ebb853dbf4fccc24db7c68ebe90614d69b0f590.

## 2. S12 / main Theorem 2.2: general spectral-cancellation theorem

The proof interfaces were checked algebraically:

- \(P_j(\theta)=\prod_{\ell<j}(\partial_t+\lambda_\ell(\theta))\) annihilates exactly the first \(j\) modes; the first surviving coefficient is \(a_j\prod_{\ell<j}(\lambda_\ell-\lambda_j)\).
- Uniform finite spectral gaps and the polynomial coefficient/Weyl bounds control the differentiated high-mode tail relative to the first surviving mode.
- The rank-\(m\) coefficient map gives a \(C^1\) local section. Exponentially scaled coefficient targets make the parameter displacement \(O(e^{-\delta T})\), so the Lipschitz eigenvalue shifts satisfy \(T(\lambda_j(\theta_T)-\lambda_j^*)\to0\).
- The \(m+1\) real exponentials form a Chebyshev system. Interpolation at \(m\) distinct positive offsets gives \(m\) simple limiting zeros, which persist by \(C^1\) convergence.
- \(P_m\) removes the constant and first \(m-1\) modes; the nonzero \(a_m(\theta_*)\), uniform gap, and spectral tail give the local upper bound.

**Status:** no algebraic inconsistency found in this targeted review. The Krawczyk/rank and spectral-tail numerical certificates remain provenance-backed and were not independently replayed in this pass.

## 3. S10: late-pair upper bound

The filtered operator
\[
\mathcal P_2=(\partial_t+\lambda_1)\partial_t
\]
annihilates the static mode and first mode. The weighted tail estimate
\[
\sum_{n\ge3}|c_n|g_n^2e^{-(\lambda_n-\lambda_2)T_0}
<c_2g_2^2
\]
combined with
\[
\frac{\lambda_ng_n}{\lambda_2g_2}\le
\frac{g_n^2}{g_2^2}
\]
makes the second-mode contribution dominate and yields
\(\mathcal P_2\Delta_{\rm cap}<0\). Therefore
\(Z=e^{\lambda_1t}\Delta_{\rm cap}'\) is strictly decreasing, giving the two-late-zero upper bound and simplicity of the constructed sign-changing pair.

**Status:** operator algebra and weighted-tail implication checked; the native interval tail certificate is reused, not recomputed.

## 4. S11: late-triple rank reduction

At the critical point, differentiating the full characteristic equation and the right half-root equation gives
\[
d\,a(\lambda_{\rm eig})
=\frac{b\,c_\lambda}{W_\lambda}\,dQ.
\]
The prefactor is nonzero by simplicity of the full and half eigenvalues. This identifies the second modal coefficient differential with the reduced function \(Q\). Together with the first-mode wall-value difference and the nonzero normal derivative of \(d_\infty\), the stated rank-three map follows.

The sign of the third-mode term under \(\mathcal P_3\) is consistent with \(c_3<0\); the stated higher-mode bound then preserves the sign on the late half-line.

**Status:** differential and operator algebra checked; Krawczyk and modal-tail interval certificates reused, not independently replayed.

## 5. Remaining independent-review items

The following are the next bounded review targets:

1. Finite-three benchmark: independently inspect the Sturm index ledger, seven interval slabs, root brackets, late tail, and dual inverse-Laplace checks.
2. Two-layer obstruction: inspect the transfer-matrix characteristic derivative, the uniform lower bound on \(N_n\), and the mixed modal-coefficient derivative estimate leading to the Gaussian tail.
3. Q1 six-dimensional theorem: inspect the 19-check manifest and its panel-to-theorem mapping; the original interval certificate remains the numerical authority.

No current finding invalidates the integrated results reviewed in Sections S10--S12 or S18. The remaining items are separate verification tasks, not blockers to the already completed exact-source LaTeX/PDF acceptance.


## 6. Finite three-crossing benchmark

The input, four executable sources, three native outputs, and runtime record were checked against the archived provenance:

- The four source Git blob IDs match the provenance: verify.py, upper.py, spectral.py, and times.py.
- The exact input SHA-256 matches ac772250431d8b8b04c44ff9bc3f9541a3322b94dcd2f38f1ef06c8a93605d75.
- All three native replay-output SHA-256 values and the runtime JSON SHA-256 match the provenance.
- The exact-rational transform check contains four strictly alternating real-axis signs.
- The spectral driver isolates 120 ordered roots; each interval bracket has a sign change and the Sturm node count identifies the corresponding eigenvalue index.
- The seven Taylor slabs certify the signs of \(\Delta_{\rm cap}\) or its derivative on the stated intervals. The three root brackets lie in derivative-sign slabs, so each contains exactly one simple crossing.
- The tail bound at \(t=1\), \(6.6260030693\times10^{-6}<8.4783399401\times10^{-5}=|d_\infty|\), fixes the sign for all later times.
- The optional inverse-Laplace check evaluates four times by both de Hoog and Cohen methods for both orientations; the recorded pairs agree within \(10^{-29}\).

**Status:** provenance and certificate logic checked against the exact archived source and native outputs. The 120-mode interval calculation and eight inverse-Laplace evaluations were not rerun.

## 7. Two-layer obstruction

The main estimates were checked algebraically:

- The static resistance formula gives \(|d_\infty|\ge c_0h|D-1|\) uniformly on the compact positive parameter range.
- The terminal characteristic derivative identity \(F_k(k_n)=-2N_n/y_n(1)\) follows from the Lagrange identity and the Robin endpoint condition.
- Uniformly bounded transfer matrices and inverses give a uniform lower bound on the midpoint state; the right-half sinusoidal integral then supplies a uniform lower bound on \(N_n\).
- The characteristic derivative lower bound controls implicit parameter derivatives of \(k_n\); transfer-matrix derivative bounds then give polynomial modal-coefficient derivative bounds.
- Since every physical coefficient vanishes on both symmetry sets \(h=0\) and \(D=1\), integrating the mixed derivative gives \(|c_n|\le C(1+n)^P h|D-1|\).
- Dividing the spectral tail by the static imbalance leaves a uniform Gaussian series, which tends to zero uniformly. This proves a common finite time after which the sign is fixed throughout the compact two-layer class.

**Status:** proof structure and identities checked; no contradiction found. The uniform transfer-matrix constants and mixed modal-derivative bounds are analytically stated in the supplement; a separate interval replay of those constants was not part of this review.
