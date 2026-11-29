# Robin score convexity: exact third-cumulant spectral reduction

## 1. Target

For
\[
f_X(t)=\sum_{j\ge2}B_j e^{-\eta_jt},\qquad
q_X(t)=(\log f_X(t))',
\]
the score-convexity lemma requires
\[
q_X''(t)>0\quad\hbox{wherever }q_X'(t)<0,
\]
together with \(q_X(t_c)<0\) at the score minimum.

The existing interval certificates establish the one-crossing pattern of
\[
\psi_X'(t)=\left(\frac{f_X'}{F_X}\right)'
\]
on the certified middle and late intervals. They do not certify the distinct quantity \(q_X''\). The latter is the remaining direct score-shape target.

## 2. Exact spectral moment identities

Define
\[
S_k(t)=\sum_{j\ge2}B_j\eta_j^k e^{-\eta_jt}.
\]
Whenever the differentiated residue series converge locally uniformly,
\[
f_X=S_0,\quad f_X'=-S_1,\quad
f_X''=S_2,\quad f_X'''=-S_3.
\]
Consequently
\[
\boxed{q_X=-\frac{S_1}{S_0},}
\]
\[
\boxed{q_X'=\frac{S_2S_0-S_1^2}{S_0^2},}
\]
and
\[
\boxed{
q_X''=
-\frac{S_3S_0^2-3S_1S_2S_0+2S_1^3}{S_0^3}.
}
\tag{2.1}
\]
Thus the desired convexity is exactly the signed spectral-moment inequality
\[
\boxed{
\mathcal M_3(t):=
S_3S_0^2-3S_1S_2S_0+2S_1^3<0.
}
\tag{2.2}
\]
The condition \(q_X'<0\) is equivalently
\[
S_2S_0-S_1^2<0.
\tag{2.3}
\]

These are exact identities for the full spectrum, not finite-mode approximations.

## 3. Cumulant interpretation and its boundary

If all \(B_j\) were nonnegative, then
\[
p_j(t)=\frac{B_je^{-\eta_jt}}{S_0(t)}
\]
would be a probability distribution on the spectral rates. In that special case,
\[
q_X'=\operatorname{Var}_{p_t}(\eta),\qquad
q_X''=-\mathbb E_{p_t}
[(\eta-\mathbb E_{p_t}\eta)^3].
\]
This gives a useful interpretation: score convexity corresponds to negative third central moment of the rate distribution.

For the Robin benchmark the residues are signed. Therefore \(p_j\) is not a probability distribution, and ordinary variance/skewness inequalities cannot be invoked. The cumulant interpretation is a guide to the algebra, not a proof.

## 4. A rigorous low-mode / high-mode strategy

Split
\[
S_k=S_k^{\le N}+S_k^{>N}.
\]
Then expand (2.2) exactly:
\[
\mathcal M_3
=S_3S_0^2-3S_1S_2S_0+2S_1^3.
\]
The proposed certification has three ingredients:

1. Enclose the low-mode contribution using the already isolated characteristic roots and exact residues.
2. Bound each high-mode moment
   \[
   |S_k^{>N}(t)|
   \le \sum_{j>N}|B_j|\eta_j^k e^{-\eta_jt}
   \]
   with the existing Robin residue-growth and Gaussian spectral-tail bounds.
3. Propagate the moment enclosures through the polynomial \(\mathcal M_3\), retaining correlations where possible rather than applying independent absolute bounds to all three products.

The third point is important. The leading short-time terms in \(S_0,S_1,S_2,S_3\) are large and strongly correlated; a crude independent interval product may lose the cancellation that leaves the sign of \(\mathcal M_3\). A Taylor model or centered polynomial enclosure around a common time-box midpoint is preferable.

The existing root brackets, residue formulas, and high-frequency tail estimates can be reused. No new physical spectrum is required.

## 5. Three time regions and fixed acceptance criteria

The candidate score minimum is near \(t_c=0.0230993\), and the candidate zero of \(q_X''\) is near \(0.0314067\). These are exploratory locations only.

The certification target is:

- Short time: prove \(\mathcal M_3(t)<0\) from a differentiated reflection-path expansion, with a nonzero overlap with the existing residue interval.
- Middle time: use common-centered Taylor boxes for \(\mathcal M_3\), reusing the existing interval root/residue data and analytic tail.
- Late time: prove \(q_X'(t)>0\) by first-pole dominance, so the score-convexity lemma no longer requires \(q_X''\ge0\) there.

The acceptance condition for this stage is a strict enclosure of \(\mathcal M_3<0\) on the entire region where \(q_X'<0\), together with \(q_X(t_c)<0\). A finite grid or a finite residue truncation without an infinite-tail bound does not meet the criterion.

## 6. Relation to the two proof routes

For route A, (2.2) supplies the missing score-shape hypothesis for \(h_X''\ge0\). The final renewal comparison still requires the separate Brascamp--Lieb harmonic-curvature inequality
\[
\mathbb E_{\pi_t}\left[
\frac{A_X(U_t)C_Z(t-U_t)}
{A_X(U_t)+C_Z(t-U_t)}
\right]>A_X(t).
\]

For route B, the all-interpolation negative-Schwarzian condition remains a distinct target:
\[
3(A_\theta')^2-2A_\theta A_\theta''>0.
\]
The \(\theta=0\) third-cumulant certificate would be useful input, but it does not by itself transfer to \(\theta>0\). The conditional covariance and third-cumulant transport terms must still be controlled.

## 7. Current status

Established:
- exact identities (2.1)--(2.3);
- existing certified one-crossing information for \(\psi_X'\) on the archived middle and late intervals;
- existing spectral roots, residues, and analytic tail machinery that can be reused.

Not established:
- \(\mathcal M_3<0\) on the full region \(q_X'<0\);
- a complete score-shape theorem for \(X_c\);
- the Brascamp--Lieb harmonic-curvature comparison;
- the all-\(\theta\) negative-Schwarzian condition.

No new numerical computation or interval certificate is claimed in this note.


## 8. Completed short- and middle-time certificates

The optical interval has now been closed analytically in ROBIN_SCORE_THIRD_CUMULANT_SHORT_TIME_ANALYTIC.md:
\[
q_X''(t)>2.65\times10^{10}>0,\qquad 0<t\le0.0015.
\]
The proof differentiates the exact high-frequency transfer-matrix factorization through three orders and bounds the longer reflected paths.

The middle interval has now been closed by the outward-rounded Taylor-box certificate ROBIN_SCORE_QPP_MIDDLE_INTERVAL_CERTIFICATE.md:
\[
Q_3(t)=f_X'''f_X^2-3f_X'f_X''f_X+2(f_X')^3
=f_X^3q_X''>278.82635598
\]
for \(0.0015\le t\le0.0231\). It uses 82 interval-enclosed global roots, 79 exact residues, the analytic Gaussian infinite tail, and 2,161 degree-8 common-centre Taylor boxes.

Combining the two gives the model-specific result
\[
\boxed{
q_X''(t)>0,\qquad 0<t\le0.0231,
}
\]
or, equivalently,
\[
\boxed{
S_3S_0^2-3S_1S_2S_0+2S_1^3<0,
\qquad 0<t\le0.0231.
}
\]

The remaining score-shape task is to certify \(q_X'(t)\ge0\) for all \(t\ge0.0231\), with a strict positive bridge immediately after its first zero. Once this is established, the already available \(f_X'<0\) late-time bound supplies \(q_X<0\), and the score-convexity lemma closes \(h_X''\ge0\) for the fixed benchmark.

This still does not by itself close the original renewal inequality: the separate Brascamp--Lieb harmonic-curvature comparison remains necessary. The all-\(\theta\) spectral-edge route is also independent.


## 9. Completed global score-shape criterion for the fixed benchmark

The short-time transfer-matrix derivation and the middle-time interval certificate together establish
\[
q_X''(t)>0,\qquad 0<t\le0.0231.
\]
The new Q2 bridge and first-pair certificate establish
\[
q_X'(t)>0,\qquad t\ge0.0231,
\]
and
\[
q_X(0.0231)<0.
\]
The short-time score asymptotic gives \(q_X'(t)<0\) near zero. Since \(q_X''>0\) up to \(0.0231\), \(q_X'\) is strictly increasing there and has exactly one zero \(t_c\in(0,0.0231)\). Since \(q_X\) decreases before \(t_c\),
\[
q_X(t_c)<q_X(0.0231)<0.
\]
For \(t\ge t_c\), \(q_X'>0\) and \(q_X(t)\) increases to the negative limit \(-\eta_2\), hence \(q_X(t)<0\) throughout that region.

Therefore the score-shape hypothesis of ROBIN_SCORE_CONVEXITY_LEMMA.md is established for the fixed \(\kappa=4\) benchmark:
\[
\boxed{
q_X''\ge0\text{ wherever }q_X'<0,\qquad
q_X\le0\text{ wherever }q_X'\ge0.
}
\]
The lemma consequently yields
\[
\boxed{h_X''(t)\ge0\quad(t>0).}
\]

This closes the score-shape part of route A. It does not yet close the renewal comparison, whose separate Brascamp--Lieb harmonic-curvature inequality remains to be completed.
