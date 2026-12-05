# Robin elasticity scaling correction and compact-band counterexamples

## 1. Correct scaled-cumulant identity

The CDF power-zero contour uses the centered multiplier
\[
st-u^2=-y^2+2iuy.
\]
If \(m_k=J_k/J_0\), the cumulants \(\kappa_2,\kappa_3,\kappa_4\) obtained from \(m_0,\ldots,m_4\) are
\[
\kappa_2=t^2(\log F_\theta)'',\qquad
\kappa_3=t^3(\log F_\theta)''',\qquad
\kappa_4=t^4(\log F_\theta)''''.
\]
The exact sign numerator is therefore
\[
D_\theta=\kappa_3^2-\kappa_2\kappa_4-\kappa_2\kappa_3,
\qquad
\mathcal K_\theta(t)=D_\theta/t^5.
\]
The increasing-elasticity derivative is
\[
e_\theta'(t)=D_\theta/(t\kappa_2^2)
\]
when \(\kappa_2<0\).

The former fourth-moment driver omitted the scaling conversion and used an incorrect formula. The source has been patched; a negative interval box now raises a counterexample rather than being accepted.

## 2. Interval counterexample to global elasticity positivity

Using the existing CDF power-zero transfer factor, frozen intervals for GROUND, B, and L, 60-digit mpmath.iv, Gaussian step \(1/32\), cutoff \(8\), and the archived outward radius \(1.3\times10^{-10}\) for each raw moment gives, on
\[
\theta\in[0.999999,1],\qquad u\in[0.799999,0.800001],
\]
\[
J_0>0,\qquad \kappa_2<0,\qquad
D_\theta\in[-2.109426,-0.982518]<0.
\]
Hence \(\mathcal K_\theta<0\) on this box. The old formula is positive on the same box, so the previous driver could falsely accept it.

A neighboring box, \(\theta\in[0.999999,1]\), \(u\in[0.839999,0.840001]\), gives \(D_\theta>0\). The corrected numerator changes sign within the compact band.

## 3. Interval sign witness for the conditional-age primitive

At \(\theta=1\), \(t=0.14\), the bracket
\[
B_t(x)=[h_\theta(x)-h_\theta(t)]^2+A_\theta(t)-A_\theta(x)
\]
has the following outward intervals:
\[
\begin{array}{c|c}
x & B_t(x)\\ \hline
0.02 &[3273.6816700,3273.6817037]\\
0.04 &[-869.0364948,-869.0364855]\\
0.12 &[5.53877517,5.53878042]
\end{array}
\]
Since \(F_\theta(x)/F_\theta(t)>0\), \(H_{\theta,t}\) has sign sequence \(+,-,+\). The common \(e^{ct}\) factor omitted from the reduced contour expression adds a constant to \(h\), which cancels from \(h(x)-h(t)\); it also contributes only a positive factor to \(F(x)/F(t)\).

Thus the unrestricted global one-crossing statement for this auxiliary primitive is false. This does not determine the weighted spectral integral or the original unimodality theorem.

## 4. Research consequence

Do not continue the global \(\mathcal K_\theta>0\) proof or an unrestricted \(H_{\theta,t}\) one-crossing proof. The original target is the sign of
\[
\Delta(t)=-\int_0^1\int_0^t
\Pi_Z(t-x)H_{\theta,t}(x)\,dx\,d\theta.
\]
The next task is a quantitative comparison of the positive and negative lobes after multiplication by the exact Robin spectral kernel. Reuse the existing spectral-root intervals, residue bounds, and Weyl-plus-staircase decomposition. No spectral roots need to be recomputed.

The numerical result here is an mpmath.iv interval diagnostic, not an Arb run. It certifies the displayed small-box signs using the archived quadrature radius; it does not certify the full weighted integral or the final theorem.


## 5. Endpoint checks of the original curvature difference

To distinguish the auxiliary \(H_{\theta,t}\) sign pattern from the actual theorem target, I also evaluated
\[
\Delta(t)=h_X'(t)-h_T'(t)=A_T(t)-A_X(t)
\]
directly at the two interpolation endpoints \(\theta=0,1\), using the same 60-digit interval CDF moment engine. The resulting lower bounds are
\[
\begin{array}{c|c}
t&\underline{\Delta(t)}\\ \hline
0.02&8876.3322920\\
0.05&454.9453602\\
0.10&26.12498787\\
0.14&35.24234026
\end{array}
\]
All four sampled boxes are strictly positive. In particular, the \(+,-,+\) sign pattern of the auxiliary primitive at \(t=0.14\) coexists with a positive endpoint curvature difference. The positive and negative lobes are therefore being reweighted by the spectral kernel in a way that cannot be inferred from the number of zeros of \(H_{\theta,t}\).

These are four interval spot checks, not a uniform-in-time proof. They support returning to the exact weighted spectral integral as the next target.


## 6. Scope correction for the original theorem

The current main-theorem gap recorded in the research PR is \(0.0231\le t\le0.025\). The sufficient condition \(e_\theta'(x)\ge0\) for a target time \(t\) is only needed on \(0<x\le t\). Therefore the relevant compact domain for the bridge is
\[
0<t\le0.025,\qquad
u\ge\frac{d_\theta}{2\sqrt{0.025}},\qquad u\le4,
\]
with the optical \(u>4\) tail handled separately.

The negative-\(D\) box has \(t\simeq0.097656\), and the \(H\) sign witness uses \(t=0.14\). Both lie outside the theorem-relevant time window. They invalidate the unrestricted global auxiliary claims, but do not refute the sufficient condition on the required bridge. The fourth-moment Arb driver and its input have now been narrowed to this theorem wedge. The actual Arb cover remains unrun in the current Linux environment.


## 7. New theorem-window route: two-sided elasticity rather than monotonicity

The negative-\(D_\theta\) boxes now extend into the original finite-time bridge. In the \(5\times3\) point grid \(\theta\in\{0,0.25,0.5,0.75,1\}\), \(t\in\{0.0231,0.024,0.025\}\), 12 boxes are negative and 3 positive. This definitively rules out \(e_\theta'\ge0\) as the uniform bridge condition.

A sharper sufficient condition is available. If
\[
2.9\le e_\theta(s)\le3.2\qquad(0<s\le t),
\]
then
\[
-\frac{B_{\theta,t}(x)}{A_\theta(x)^2}
\ge\frac6{19}\left[1-\left(\frac xt\right)^{19/10}\right]>0.
\]
Therefore \(\Xi_{\theta,t}\) decreases strictly and \(H_{\theta,t}\) has exactly one positive-to-negative crossing.

The current point-parameter interval diagnostics give \(2.9435319\le e\le3.0954564\) on 40 points including the \(u=4\) seam. A separate 42-point interval grid gives \(B<0\) throughout its sampled early, middle and near-diagonal points; the largest upper endpoint is below \(-939.39\). These diagnostics support the two-sided criterion. The continuous compact Arb cover and complete optical-tail transfer bounds remain to be executed.

The next calculation is now the four-moment Arb ratio cover, not another fourth-moment scan. The weighted spectral integral and original unimodality theorem remain the final targets.
