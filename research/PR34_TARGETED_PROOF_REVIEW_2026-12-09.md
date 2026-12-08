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

The author-side audit of the finite-three benchmark, two-layer obstruction, Q1 six-dimensional theorem, and S10--S12/S18 proof interfaces is complete at the stated level. The remaining independent-review work is:

1. Obtain an external reviewer to inspect the integrated proof chain and the exact-source manuscript.
2. If a single-repository release archive is required, add the 3 MB Q1 native-data bundle currently held in the persistent Library to a GitHub release or another repository-attached archive.

The numerical and mathematical checks already completed remain closed. Reopen them only if the external review identifies a concrete issue or new evidence changes a certificate.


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


## 8. Q1 six-dimensional theorem and archive integrity

The Q1 evidence bundle was recovered from the persistent Library archive and independently checked in the local Linux environment.

- Archive: Q1_AT_MOST_TWO_CROSSINGS_2026-12-08_bundle.zip; 3,026,315 bytes; SHA-256 e3aa87ed3af9bc39aec5e656cdb67298686a76601984243abc5805ca480146d2.
- The bundle contains 46 files, including the exact historical source scripts, inputs, full 169/192/768/960 panel arrays, per-panel slices, native outputs, proof documents, and the verified short-time replay ZIP.
- Every entry in the bundle's SHA256SUMS.txt passed sha256sum -c (41 checksum entries).
- The nested verified short-time replay archive has SHA-256 2ca3ae4c72876204ce9db0d27bb9fa8c8230462bb513e126c4c6eefd9ebc7dff and matches the manifest's archive fingerprint.
- The bundled q1_final_acceptance_audit.py was executed against the extracted archive. It returned PASS_Q1_AT_MOST_TWO_CROSSINGS_FINAL_ACCEPTANCE, 11/11 checks, zero failures. The exact lower bounds reproduce: 169-panel short-time minimum \(>3591.8244106521615\), and 960-panel compact minimum \(>13.0535615320362788\).
- The separate PR #9 review record states 19/19 PASS and covers the 192-, 768-, and 960-panel ledgers, threshold/curvature certificates, and modal provenance. This 19-item audit record was inspected but not rerun.
- The source SHA-256 values in the Q1 manifest refer to the historical run sources inside the archive. Several current branch working scripts are later/different snapshots; the exact historical sources are preserved in the bundle and all archive checksums pass. This is not a source-hash failure once the correct archive source snapshot is used.

**Status:** Q1 theorem/manifest-to-archive mapping and archive integrity verified. The full interval panels and spectral calculations were not rerun.

**Archive-location note:** the full 3 MB reproducibility bundle is currently present in the persistent ChatGPT Library and is not a tracked blob in the GitHub repository tree. The repository contains the proof, manifest, scripts, and compact ledgers; adding the full raw-data bundle to a GitHub release/archive remains a storage follow-up if a single-repository release package is required.


## 9. S4.1: analytic X-component curvature sign

The identities
\[
h_X'=h_X(q_X-h_X),\qquad q_X=(\log f_X)',
\]
differentiate to
\[
h_Xh_X''-(h_X')^2
=h_X^2\{q_X'+h_X(h_X-q_X)\}.
\]
On \(t\ge0.0231\), the interval certificate gives \(q_X'>0\) and a negative enclosure for \(q_X(0.0231)\). The first-pair asymptotic gives \(q_X(t)\to-\eta_2<0\). Since \(q_X\) is increasing to a negative limit, it remains negative on the whole half-line. Thus the bracket is strictly positive and \(h_X''>0\); adding \(\beta>0\) preserves the strict curvature inequality used in the X-component sign argument.

**Status:** differentiation and monotonic-limit inference checked; the underlying interval score certificate is reused.

## 10. S8.3: moving-threshold endpoint

On the full bracket \(0.10460\le t_*\le0.10464\), the interval response jet gives \(P_R'<0\), a bound on \(|P_R''|\), and positive lower/upper controls for \(P_L\) and its derivatives. With \(A=-P_R'\) and \(\delta=t_*-t\), the exact endpoint identity
\[
P_R(t)=\int_t^{t_*}A(s)\,ds
\]
implies \(A_{\min}\delta\le P_R(t)\le A_{\max}\delta\). Substitution into
\[
(\log P_R)''=\frac{P_R''}{P_R}
-\left(\frac{P_R'}{P_R}\right)^2
\]
gives the stated \(\delta^{-1}-\delta^{-2}\) upper bound. The critical scale \(0.01430970638468\ldots\) exceeds the full bracket width \(4\times10^{-5}\), so the upper bound is increasing over the bracket and its endpoint value is the maximum. Combining the left-response curvature estimate yields the strict bound \(g_{tt}<-6.1729\times10^8\).

**Status:** endpoint identity, monotonicity of the bounding expression, and final sign inference checked algebraically; interval values reused.

## 11. Review closure

The author-side review now covers S4.1, S5, S8.3, S10--S13, S18, the finite-three benchmark, the two-layer obstruction, and the Q1 six-dimensional theorem/archive. No additional mathematical inconsistency was identified in these targeted checks. Numerical interval certificates and modal data remain the recorded authorities; no high-cost calculation was repeated.
