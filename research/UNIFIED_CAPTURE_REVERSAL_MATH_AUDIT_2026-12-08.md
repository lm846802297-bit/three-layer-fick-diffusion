# Targeted mathematical consistency audit (2026-12-08)

## Scope

This is a targeted algebraic and proof-structure audit of the theorem interfaces used in the integrated three-layer Fick--Robin manuscript. It checks the static-resistance geometry, the zero-counting reduction, the low-mode cancellation mechanism, and the moving-interface sign convention. It is not presented as an external referee report.

## 1. Static-balance geometry

With
\[
\mathcal R_L=\frac1{\kappa_L}+\frac z{D_1}+\frac{1/2-z}{D_2},
\qquad
\mathcal R_R=\frac1{\kappa_R}+\frac1{2D_3},
\qquad
d_\infty=\frac{\mathcal R_R-\mathcal R_L}{\mathcal R_R+\mathcal R_L},
\]
differentiation at the equal-resistance point \(\mathcal R_L=\mathcal R_R=3/4\) gives
\[
\nabla d_\infty(\theta_0)=
\left(\frac1{2475},\frac{128}{99},-\frac13,
\frac{66}{25},\frac1{24},-\frac1{24}\right).
\]
The \(D_2\) component follows from
\[
\partial_{D_2}\mathcal R_L=-\frac{1/2-z}{D_2^2}
=-\frac{64}{33},
\qquad
\partial_{D_2}d_\infty=-\frac{\partial_{D_2}\mathcal R_L}{3/2}
=\frac{128}{99}.
\]
The exact tie-chart derivative is
\[
\partial_{D_2}\kappa_R
=-\kappa_R^2\partial_{D_2}
\left(\frac1{\kappa_L}+\frac z{D_1}+\frac{1/2-z}{D_2}-\frac1{2D_3}\right)
=\frac{1024}{33}.
\]
The previous \(64/99\) and \(512/33\) entries in the older normal-form note were corrected in the theory branch and superseded by these values in the manuscript.

## 2. Static-imbalance zero count

The two identities
\[
\frac{d}{dt}(e^{\lambda_1t}\Delta_{\rm cap})
=\lambda_1e^{\lambda_1t}\mathscr H,
\qquad
\mathscr H'=\mathscr G_L'(1-\mathscr r)
\]
give two generalized-Rolle reductions. If \(\mathscr G_L'>0\) and \(\mathscr r=1\) has at most two positive zeros counted with multiplicity, then the total multiplicity of positive zeros of \(\Delta_{\rm cap}\) is at most two. The short-time sign and late-time monotonicity then determine whether the count is one or two from the sign of \(d_\infty\). The hypotheses needed for this classification remain explicit in the theorem statement.

## 3. First-mode response-ratio chain

The exact-one and Q1 results use the corrected CDF transfer and the derivative-response ratio
\[
r(t)=\frac{G_R'(t)}{G_L'(t)}.
\]
The left tilted spectral product is a probability law because the half-interval min--max ordering gives \(\lambda_{i+1}\le R_i\). Each tilted factor is a zero-inflated exponential law with log-concave CDF; convolution closure therefore gives \((\log F_X)''\le0\). The corrected right-response transfer gives the exact quotient formula for \(r\).

The full-domain certificate establishes the reverse-hazard gap
\[
\Delta_{\rm rev}=h_X'-h_T'>0
\]
and the final curvature term
\[
\mathcal R_{\rm cap}<0
\]
through the optical origin, optical bridges, corrected-CDF interval boxes, T-shape panels, and the late spectral comparison. Hence \(h_T'<0\), its threshold \(t_\star\) is unique, and \(r\) is strictly log-concave on its positive interval, with \(r(0+)=r(t_\star)=0\). The equation \(r=\gamma\) therefore has at most two positive roots, including multiplicity. The two first-mode Rolle identities transfer this level-set bound to the physical cumulative-capture difference.

At the equal-resistance centre, the weighted-average identity for \(G_R/G_L\), together with the positive first physical spectral coefficient, sharpens the count to exactly one simple crossing. Its certified bracket remains
\[
0.06411105444155<t_{\rm cross}<0.06411105444156.
\]
The Q1 theorem uses the corresponding continuous six-parameter curvature and endpoint certificates to obtain the uniform at-most-two-zero result, including tangencies. The archived Q1 interval ledgers are reused; this audit does not claim a full replay of all 192 pre-threshold panels.

## 4. Early-plus-late pair construction

At the certified critical point, \(d_\infty=c_1=0\), \(c_2>0\), and the static-tie path has an interval-certified sign change of \(c_1\) as \(\kappa\) crosses \(\kappa_*\). Thus arbitrarily small \(c_1=-\varepsilon<0\) are attained along the tie. The slow-layer-width coordinate is transverse to the static-balance surface:
\[
\left.\partial_{z_{\rm slow}}d_\infty\right|_{d_\infty=0}
=-\frac{D_2^{-1}-D_1^{-1}}{\mathcal R_L+\mathcal R_R}\ne0.
\]
A further small displacement therefore sets \(d_\infty=-\delta<0\) while retaining \(c_1<0\) and \(c_2>0\).

Writing \(g_n=\lambda_n-\lambda_1\), the critical weighted-tail certificate gives
\[
R_0:=\sum_{n\ge3}|c_n|e^{-(g_n-g_2)T_0}
\le\frac{1.590\times10^{-5}}{g_2^2}
<4.01\times10^{-6}c_2.
\]
The strict margin persists in a sufficiently small parameter neighbourhood. Hence
\[
G(t)=e^{\lambda_1t}\Delta_{\rm cap}(t)
=-\delta e^{\lambda_1t}+\varepsilon-c_2e^{-g_2t}-R(t),
\quad |R(t)|\le R_0^*e^{-g_2t},\quad R_0^*<c_2^*.
\]
For any cutoff \(T\), choose \(T_1>\max(T,T_0)\), then \(\varepsilon\) small enough that \(G(T_1)<0\), and choose \(L,\delta\) so \(G(T_1+L)>0\). Since \(G(t)\to-\infty\), there are two late roots. The weighted second-mode tail inequality gives
\[
(\partial_t+\lambda_1)\partial_t\Delta_{\rm cap}<0
\qquad(t\ge T_0)
\]
throughout a sufficiently small parameter neighbourhood. Hence the exponentially weighted derivative \(e^{\lambda_1t}\Delta_{\rm cap}'\) is strictly decreasing, giving the uniform two-distinct-late-zero upper bound and simplicity of the two constructed sign-changing roots. The early crossing persists on \(0<t\le1/2\). This closes the local construction of exactly one early plus two arbitrarily late physical reversals.

## 5. Spectral cancellation

For
\[
F_\theta(t)=\sum_{j\ge0}a_j(\theta)e^{-\lambda_j(\theta)t},
\qquad \lambda_0=0,
\]
the integrated theorem now states the regularity and uniformity assumptions explicitly: continuity of each fixed finite set of spectral data, a \(C^1\) rank-\(m\) map \(\theta\mapsto(a_0,\ldots,a_{m-1})\), local Lipschitz continuity of \(\lambda_0,\ldots,\lambda_m\), uniform positive gaps through \(\lambda_{m+1}-\lambda_m\), a Weyl lower bound \(\lambda_n\ge c n^\gamma\), and polynomial coefficient bounds. These hypotheses give uniform \(C^1\) control of the high-mode tail for \(t\ge t_0>0\).

For necessity, if the first nonzero limiting coefficient is \(a_j(\theta_*)\) with \(j<m\), apply
\[
P_j(\theta)=\prod_{\ell=0}^{j-1}
(\partial_t+\lambda_\ell(\theta)).
\]
The first surviving term has a coefficient bounded away from zero near \(\theta_*\); the uniform gap and polynomial tail bound make all higher terms smaller after a common late-time threshold. Repeated Rolle reductions then contradict the presence of \(m\) zeros beyond that threshold.

For sufficiency, the submersion theorem gives a local section on which \(a_0,\ldots,a_{m-1}\) are independent coordinates. Exponentially scaled coefficient targets make \(\theta_T-\theta_*=O(e^{-\delta T})\). After the \(e^{\lambda_m^*T}\) rescaling, the first \(m+1\) real exponentials form a Chebyshev system and the high-mode tail converges uniformly in \(C^1\) on bounded offset intervals. Interpolation at \(m\) distinct positive offsets gives simple limiting zeros, which persist in the physical signal. For the matching local upper bound, \(P_m\) removes the constant and first \(m-1\) modes; the nonzero \(a_m(\theta_*)\) term dominates the uniform tail after a common threshold. The separate weighted-three-derivative certificate supplies the exact-three upper bound for the physical late-triple construction.

## 6. Moving-interface sign

With the common transmission flux
\[
J_u(z)=D_1u'(z-)=D_2u'(z+),
\]
the independently checked shape formula is
\[
\partial_z\lambda_n=
\left(\frac1{D_2}-\frac1{D_1}\right)J_{\phi_n}(z)^2.
\]
At the benchmark \(D_1=25,D_2=1/4\), the coefficient is \(99/25>0\). The same sign is used in the resolvent and heat-kernel Duhamel formulas. This convention uses the common flux and does not replace it by a single one-sided derivative.

## 7. Robin-local-time root sensitivities

The two positive-measure identities give
\[
-\partial_{\kappa_R}\Delta_{\rm cap}
=(1+\Delta_{\rm cap})\mathbb E^R[X_R],\qquad
\partial_{\kappa_L}\Delta_{\rm cap}
=(1-\Delta_{\rm cap})\mathbb E^L[X_L].
\]
At a simple physical crossing, \(\Delta_{\rm cap}(\tau)=0\), so implicit differentiation yields
\[
\boxed{
\partial_{\kappa_R}\tau
=\frac{\mathbb E^R[X_R]}{\partial_t\Delta_{\rm cap}(\tau)},\qquad
\partial_{\kappa_L}\tau
=-\frac{\mathbb E^L[X_L]}{\partial_t\Delta_{\rm cap}(\tau)}.
}
\]
Both tilted means are strictly positive. Hence the early downward root has
\((\partial_{\kappa_L}\tau_1,\partial_{\kappa_R}\tau_1)=(+,-)\), while the late upward root has \((\partial_{\kappa_L}\tau_2,\partial_{\kappa_R}\tau_2)=(-,+)\). This agrees with the pathwise monotonicity and the sign table in Supplementary Material II. The integrated source and current manuscript use these signs.

## 8. Two-layer obstruction

For the midpoint-source two-layer model with equal Robin reactivities,
\[
d_\infty=
\frac{h(1-1/D)}{1+2/\kappa+h(1/D-1)}.
\]
On a compact positive range of \(D,\kappa\), this gives
\[
|d_\infty|\ge c_0h|D-1|.
\]
The integrated Supplementary Material now supplies the uniform modal-coefficient estimate needed near both symmetric limits. With the left-normalized eigenfunction \(y_n\), \(k_n=\sqrt{\lambda_n}\), and \(N_n=\int y_n^2\), the terminal characteristic derivative obeys
\[
F_k(k_n)=-2N_n/y_n(1).
\]
In the scaled state \((y,Dy'/k)\), transfer matrices and their inverses are uniformly bounded on the compact material range. The right-half sinusoidal representation gives a uniform lower bound on \(N_n\) for large modes; continuity handles the finite low modes. The characteristic derivative is consequently bounded away from zero, so implicit differentiation yields polynomial-in-\(n\) bounds for the mixed derivative of each modal coefficient. Since every coefficient vanishes at \(h=0\) and at \(D=1\), integrating the mixed derivative gives
\[
|c_n|\le C(1+n)^Ph|D-1|.
\]
Combining this with \(\lambda_n\ge bn^2\) and the static lower bound yields a parameter-uniform Gaussian tail for
\[
\frac{|\Delta_{\rm cap}(t)-d_\infty|}{|d_\infty|}.
\]
A common finite threshold therefore fixes the final ordering, including sequences approaching \(h=0\) or \(D=1\). The three-layer construction realizes arbitrarily late triple reversals, establishing the stated minimum within the compact positive two-layer class.

## 9. Physical finite-time observables

The physical-interpretation subsection defines
\[
\mathcal C(t)=A_L(t)+A_R(t)=1-\int_0^1p(x,t)\,dx,
\qquad
\Phi_L(t)=\frac{A_L(t)}{\mathcal C(t)}.
\]
Mass balance and the Robin fluxes give
\[
\mathcal C'(t)=j_L(t)+j_R(t),\qquad
\Delta_{\rm cap}'(t)=j_L(t)-j_R(t),
\]
and hence
\[
\Phi_L(t)-\frac12=\frac{\Delta_{\rm cap}(t)}{2\mathcal C(t)}.
\]
The two observables separate total collected yield from the allocation of that yield between the faces. The physical-time conversion \(t_{\rm cross}^{\rm phys}=(L^2/D_{\rm ref})t_{\rm cross}\) follows from the manuscript's nondimensionalization. These identities are algebraic consequences of the model's mass balance and Robin boundary fluxes.

## 9. Evidence boundary

- Exact-one benchmark: archived source, native output, and provenance are retained.
- Q1 at-most-two theorem: full native 192-panel output and ledgers are retained; the independent PR audit replayed a two-panel smoke slice rather than the full panel set.
- Finite-time three-crossing benchmark: proof note, four source files, exact input specification, native replay outputs, and current runtime are retained; local replay passed on 2026-12-08.
- Late-pair and late-triple constructions: source/helper/output fingerprints are recorded; historical hardware and package-version records absent from the original native outputs are not reconstructed.
- The explicit Q1 box remains the continuous-box interval-certified domain; the compact-curvature persistence route is retained for a future quantitative radius extension once \(M_\eta\) is enclosed.

## Conclusion

The corrected static normal form, filtered zero-counting argument, low-mode cancellation mechanism with explicit regularity and tail hypotheses, the early-plus-late pair construction, Robin-local-time root sensitivities, transmission-shape sign, two-layer uniform coefficient estimate, and finite-time yield/allocation identities are consistent with the integrated manuscript statements. The finite-three archive is recovered and reproducibly replayed. The remaining review gate is independent assessment of the integrated proof chain.


## 10. Proof integration for the submission supplement (2026-12-08)

The targeted revision integrates four proof details into the existing Supplementary Material.

1. **X-component curvature.** The identity
   \[
   h_Xh_X''-(h_X')^2
   =h_X^2\{q_X'+h_X(h_X-q_X)\}
   \]
   and the archived score bounds \(q_X'>0\), \(q_X<0\) for \(t\ge0.0231\) now give \(R_X<0\) explicitly on the final-curvature interval.

2. **Q1 moving threshold.** The Q1-specific 192-panel response-jet certificate, not the older fixed-benchmark threshold record, supplies the endpoint data on \(0.10460\le t\le t_*(\theta)<0.10464\). The endpoint identity for \(P_R\), the \(P_R''\) bound, and the \(P_L\) logarithmic-curvature bound yield the uniform estimate
   \[
   g_{tt}<-6.1729\times10^8
   \]
   throughout the threshold neighbourhood. Its driver, input, native output, modal-data hash and panel archive are identified in the Q1 parameter-theory record and PR #9.

3. **Late-pair upper bound.** The archived weighted inequality is converted into the strict physical-signal sign
   \[
   (\partial_t+\lambda_1)\partial_t\Delta_{\rm cap}<0
   \quad(t\ge T_0).
   \]
   Two Rolle reductions give at most two distinct late zeros for either sign of \(d_\infty\); the explicit lower construction gives two simple sign-changing zeros after every prescribed cutoff.

4. **Late-triple rank.** The Krawczyk Jacobian for the four transfer equations is reduced by the two simple spectral roots. The resulting two tangent directions control \(c_1,c_2\) independently on the static-tie surface, while \(D_2\) supplies the nonzero normal derivative of \(d_\infty\). Thus the physical coefficient map \((d_\infty,c_1,c_2)\) has rank three, as required by the late-zero interpolation construction.

The revision uses the already archived spectral roots, residues, interval panels and native outputs. It adds the missing theorem-to-certificate derivations to the existing S4, S8, S10 and S11 sections.
