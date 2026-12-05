# A convex reverse-hazard route to the Robin renewal inequality

## 1. Objective

For independent \(X_c,Z_c\), let \(T_c=X_c+Z_c\) and define
\[
h_X(t)=\frac{f_X(t)}{F_X(t)},\qquad
h_T(t)=\frac{f_T(t)}{F_T(t)}.
\]
The target is
\[
h_T'(t)<h_X'(t).
\]
Previous work rewrote this as a weighted integral involving \(\psi_X=f_X'/F_X\). A simpler route is available if the reverse hazard \(h_X\) is convex.

## 2. Exact convexity reduction

Let \(U_t=t-Z_c\) under the conditional law \(X_c+Z_c\le t\). Its density and CDF are
\[
p_t(u)=\frac{F_X(u)f_Z(t-u)}{F_T(t)},\qquad
w_t(u)=\int_0^u p_t(v)\,dv.
\]
Then
\[
h_T(t)=\mathbb E[h_X(U_t)].
\]
Since \(f_X(0+)=0\), differentiation of the convolution gives
\[
h_T'(t)=\mathbb E[\psi_X(U_t)]-h_T(t)^2,
\qquad
\psi_X=h_X'+h_X^2.
\]
Using Fubini,
\[
\psi_X(t)-\mathbb E[\psi_X(U_t)]
=\int_0^t w_t(u)\psi_X'(u)\,du,
\]
and
\[
h_T(t)-h_X(t)
=\int_0^t w_t(u)[-h_X'(u)]\,du.
\]
The exact comparison retains the conditional variance:
\[
\boxed{
\Delta(t):=h_X'(t)-h_T'(t)
=\int_0^t w_t(u)h_X''(u)\,du
-\operatorname{Var}_{\pi_t}(h_X(U_t)).
}
\tag{2.1}
\]
Equivalently, with \(A_X=-h_X'\),
\[
\boxed{
\Delta(t)=\int_0^t w_t(u)
\left[
h_X''(u)+
\bigl(h_T(t)+h_X(t)-2h_X(u)\bigr)A_X(u)
\right]du.
}
\tag{2.2}
\]
Thus \(h_X''\ge0\) is useful but does not by itself imply \(\Delta>0\).

If \(h_X''\ge0\) and \(h_X'(t)\to0\) at infinity, then \(h_X'\le0\), so \(h_X\) is decreasing and \(h_T(t)=\mathbb E[h_X(U_t)]>h_X(t)\). These facts establish the sign of the reverse-hazard slope and the score gap. The remaining task is to absorb the conditional variance.

On intervals where \(C_Z=-(\log f_Z)''>0\), the Brascamp–Lieb inequality gives the useful sufficient bound
\[
\boxed{
\Delta(t)\ge
\mathbb E_{\pi_t}\left[
\frac{A_X(U_t)C_Z(t-U_t)}
{A_X(U_t)+C_Z(t-U_t)}
\right]-A_X(t).
}
\tag{2.3}
\]
The middle-time acceptance condition is therefore the strict positivity of the right-hand side of (2.3), or equivalently the weighted variance inequality in (10.3).

## 3. Why the Robin law has a useful convolution structure

The spectral product is
\[
\widehat f_X(s)=
\prod_{j\ge2}\frac{1+s/\rho_j}{1+s/\eta_j},
\qquad 0<\eta_j<\rho_j.
\]
Each factor is the Laplace transform of a zero-inflated exponential variable:
\[
Y_j=\begin{cases}
0,&\text{with probability }\eta_j/\rho_j,\\
\operatorname{Exp}(\eta_j),&
\text{with probability }1-\eta_j/\rho_j.
\end{cases}
\]
Hence \(X_c\) is the weak limit of sums of independent \(Y_j\).

Each component CDF is
\[
F_j(t)=1-\left(1-\frac{\eta_j}{\rho_j}\right)e^{-\eta_jt},
\]
which is log-concave. The classical closure of decreasing reversed hazard rate (DRHR) under convolution therefore gives \(h_X'\le0\) for finite sums; weak closure of log-concave CDFs gives the limiting monotonicity. This independently supports the monotone part of the convexity route.

The same product has the positive-kernel Lévy representation
\[
-\log\widehat f_X(s)
=\int_0^\infty\frac{s\,m_X(u)}{u(s+u)}\,du,
\qquad
m_X(u)=\sum_{j\ge2}\mathbf1_{[\eta_j,\rho_j)}(u),
\]
with Lévy density
\[
\nu_X(x)=\int_0^\infty e^{-ux}m_X(u)\,du.
\]
This establishes complete monotonicity of the Lévy density. The stronger GGC/Thorin property would require \(x\nu_X(x)\) to be completely monotone; in this representation that requires \(m_X\) to be nondecreasing. For the present benchmark the first spectral intervals have \(\rho_2<\eta_3\), so \(m_X\) drops to zero between these endpoints. The GGC classification is therefore not used in this proof route.

## 4. Literature boundary

Relevant established results:

- Barlow, Marshall and Proschan (1963), *Properties of Probability Distributions with Monotone Hazard Rate*, Annals of Mathematical Statistics. The DRHR convolution-closure result is also summarized as Proposition F.9 in Marshall and Olkin's treatment of nonparametric distribution classes.
- Alimohammadi, Alamatsaz and Cramer (2014), “Some Convexity Properties of the Distribution of Lower \(k\)-Record Values with Extensions,” *Probability in the Engineering and Informational Sciences* 28, 389–399, DOI: 10.1017/S0269964814000060. This establishes implications between log-concavity of reversed hazard and log-concavity of the density, and discusses DRHR; it does not establish \(h''\ge0\).
- Bondesson (1992), *Generalized Gamma Convolutions and Related Classes of Distributions and Densities*, Lecture Notes in Statistics 76. This supplies the Thorin/GGC framework for the product representation.

The convexity claim is model-specific. Log-concavity of a generic density alone is not enough to infer convexity of its reverse hazard.

## 5. Numerical diagnostic (exploratory, not a certificate)

An 80-mode, 70-digit characteristic-root/residue evaluation was used to inspect
\[
h_X''(t)=
\frac{f_X''(t)}{F_X(t)}
-\frac{3f_X(t)f_X'(t)}{F_X(t)^2}
+\frac{2f_X(t)^3}{F_X(t)^3}.
\]
Representative values were positive:
\[
\begin{array}{c|c}
t&h_X''(t)\ \text{(exploratory)}\\\hline
0.0015&2.97007535\times10^{10}\\
0.003&1.83848740\times10^9\\
0.005&2.35569786\times10^8\\
0.010&1.38717821\times10^7\\
0.0144&3.08591671\times10^6\\
0.020&8.12586537\times10^5\\
0.035&8.75460789\times10^4\\
0.070&6.21248287\times10^3\\
0.200&3.30618934\times10^1\\
0.500&4.38403288\times10^{-4}
\end{array}
\]
A logarithmic 400-point scan over \(10^{-3}\le t\le1\) found no negative value. This is diagnostic evidence only: root seeds came from floating-point scans and no interval enclosure of \(h_X''\) has yet been produced.

The low-time truncation warning is important. At \(t=0.001\), 20- and 30-mode truncations give the wrong sign of \(h_X''\), while 60–80 modes stabilize the positive value. Any proof must control the full spectral tail.

## 6. Proof plan with fixed acceptance criteria

The single remaining theorem is (2.2). Use three regions:

1. **Short time.** From the differentiable high-frequency asymptotic
   \[
   f_X(t)\sim C_Xt^{-5/2}e^{-a/t},\qquad a=d_X^2/4,
   \]
   obtain
   \[
   h_X(t)\sim a t^{-2},\qquad
   h_X''(t)\sim 6a t^{-4}>0.
   \]
   The reflection-path remainder must be differentiated sufficiently many times to certify a nonzero interval \((0,t_s]\).

2. **Finite middle interval.** Certify
   \[
   H_X(t):=f_X''F_X^2-3f_Xf_X'F_X+2f_X^3>0
   \]
   on \([t_s,0.020]\), using the existing 100-mode root/residue enclosures and an explicit Gaussian spectral-tail bound. Since \(F_X>0\), this is exactly \(h_X''>0\).

3. **Late time.** The existing first-two-mode certificate gives \(f_X'<0\) and \(f_X''>0\) for \(t\ge0.020\). Then every term in
   \[
   h_X''=\frac{f_X''}{F_X}
   -\frac{3f_Xf_X'}{F_X^2}
   +\frac{2f_X^3}{F_X^3}
   \]
   is positive, so no new late-time spectral calculation is required.

Acceptance is reached only when all three regions have strict analytic/interval bounds and the boundaries overlap. Until then, (2.2) remains a conjectured model-specific lemma, not a proved theorem.

## 7. Conclusion

The score-convexity lemma is a useful reduction for establishing \(h_X''\ge0\), but the corrected variance identity shows that this shape property is not the final acceptance condition. The direct route should combine the score-shape proof with the Brascamp–Lieb harmonic-curvature bound (2.3), then certify its finite middle-time margin. The spectral product supplies an independent-sum representation and a completely monotone Lévy density; no GGC property is required or assumed.


## 8. Literature check: what convolution closure does and does not give

A targeted literature check confirms the standard closure statement needed for monotonicity, but not the stronger convexity claim.

Sangüesa, Badía and Cha (2014), “Preservation of ageing classes in deterioration models with independent increments,” *Journal of Inequalities and Applications* 2014:200, DOI 10.1186/1029-242x-2014-200, defines DRHR by log-concavity of the CDF and explicitly invokes closure of DRHR under convolution (citing the standard reliability text, p. 179). This supports \(h_X'\le0\) for finite convolutions of the zero-inflated exponential factors.

It does **not** assert preservation of
\[
h''(t)\ge0,
\]
nor does it imply it: DRHR is only the second-order condition
\[
(\log F)''=h'\le0,
\]
whereas reverse-hazard convexity is the additional third-order condition
\[
(\log F)'''=h''\ge0.
\]
The latter is a genuinely stronger shape restriction.

The 2014 paper by Alimohammadi, Alamatsaz and Cramer, DOI 10.1017/S0269964814000060, studies log-concavity of reversed hazard and its implications for density shape; it likewise does not provide the needed \(h''\ge0\) theorem.

**Consequence for the proof:** the convolution representation is useful to establish monotonicity \(h_X'\le0\), but the convexity \(h_X''\ge0\) must be proved from the specific Robin spectral structure. No generic DRHR/GGC closure theorem is being used to bridge this gap.


## 9. Corrected identity: the conditional variance does not disappear

A re-derivation from the conditional variance formula reveals an algebraic error in the earlier claimed simplification. The exact identity is
\[
h_T'(t)=\mathbb E_{\pi_t}[h_X'(U_t)]
+\operatorname{Var}_{\pi_t}(h_X(U_t)),
\qquad U_t=t-Z_c.
\]
Since
\[
h_X'(t)-\mathbb E[h_X'(U_t)]
=\int_0^t w_t(u)h_X''(u)\,du,
\]
the correct comparison is
\[
\boxed{
h_X'(t)-h_T'(t)
=\int_0^t w_t(u)h_X''(u)\,du
-\operatorname{Var}_{\pi_t}(h_X(U_t)).
}
\tag{9.1}
\]
Thus \(h_X''\ge0\) alone is **not** sufficient. The curvature integral must dominate the conditional variance.

## 10. Exact positive-kernel representation of the variance

For any absolutely continuous \(g\) and \(U\) with CDF \(w\) on \([0,t]\),
\[
g(U)=g(0)+\int_0^t g'(u)\mathbf1_{\{U\ge u\}}\,du.
\]
Taking the covariance of two such representations gives
\[
\operatorname{Var}(g(U))
=\int_0^t\!\!\int_0^t
g'(u)g'(v)
\operatorname{Cov}(\mathbf1_{\{U\ge u\}},
                    \mathbf1_{\{U\ge v\}})\,du\,dv.
\]
The indicator covariance is exactly
\[
\operatorname{Cov}(\mathbf1_{\{U\ge u\}},
                    \mathbf1_{\{U\ge v\}})
=w(\min\{u,v\})[1-w(\max\{u,v\})].
\]
Taking \(g=h_X\) and \(w=w_t\), we obtain
\[
\boxed{
\begin{aligned}
h_X'-h_T'
={}&\int_0^t w_t(u)h_X''(u)\,du\\
&-\int_0^t\!\!\int_0^t
K_t(u,v)h_X'(u)h_X'(v)\,du\,dv,
\end{aligned}
}
\tag{10.1}
\]
where
\[
\boxed{
K_t(u,v)=w_t(\min\{u,v\})
[1-w_t(\max\{u,v\})]\ge0.
}
\tag{10.2}
\]

This is the correct positive-kernel problem. The first term is a one-dimensional curvature contribution; the second is a positive quadratic form in \(h_X'\), subtracted from it.

Consequently the desired inequality is equivalent to the weighted Poincaré-type estimate
\[
\boxed{
\int_0^t w_t(u)h_X''(u)\,du
>
\int_0^t\!\!\int_0^t
K_t(u,v)h_X'(u)h_X'(v)\,du\,dv.
}
\tag{10.3}
\]
This formulation retains the conditional variance exactly and does not hide it inside a pointwise convexity assumption.

## 11. Revised proof target

The next step is to exploit the specific Robin structure of
\[
w_t'(u)=\frac{F_X(u)f_Z(t-u)}{F_T(t)}
\]
to prove (10.3). The established single-crossing result for \((\log f_Z)''\), together with the spectral representation of \(F_X\), supplies the coefficients of this kernel.

The global convexity \(h_X''\ge0\) remains a useful sufficient shape property, but it is no longer presented as a complete proof of \(h_T'<h_X'\). The actual acceptance criterion is (10.3), with a strict margin.


## 12. A one-dimensional Schur bound for the variance kernel

Assume the already-established DRHR property \(h_X'\le0\), and put \(a(u)=-h_X'(u)\ge0\). Since \(K_t\) is symmetric and nonnegative,
\[
a(u)a(v)\le\frac12(a(u)^2+a(v)^2)
\]
gives
\[
\operatorname{Var}_{\pi_t}(h_X(U_t))
\le\int_0^t R_t(u)h_X'(u)^2\,du,
\]
where the exact row sum is
\[
\boxed{
R_t(u)=
[1-w_t(u)]\int_0^u w_t(v)\,dv
+w_t(u)\int_u^t[1-w_t(v)]\,dv.
}
\tag{12.1}
\]
Consequently, a sufficient (stronger, pointwise) condition for the target is
\[
\boxed{
w_t(u)h_X''(u)>R_t(u)h_X'(u)^2
\quad\text{for }0<u<t.
}
\tag{12.2}
\]
This is a scalar comparison and avoids the original double integral. It is not yet established for the Robin law. In particular, the short-time optical suppression of \(w_t(u)\) must be retained; a uniform bound \(R_t(u)\le t\,w_t(u)\) is too crude near \(u=0\).

The exact variance kernel (10.1), rather than a presumed pointwise positivity of \(h_X''\), is the correct starting point for the next analytic estimate.


## 13. Exact cross-curvature identity: absorption of the conditional variance

A direct score-covariance calculation gives a second exact representation of the target. Under the conditional delay law
\[
p_t(z)=\frac{F_X(t-z)f_Z(z)}{F_T(t)},
\]
put
\[
q_t(z)=h_X(t-z),\qquad \ell_Z(z)=(\log f_Z(z))'.
\]
The vanishing of \(f_X(0+)\) and \(f_Z(0+)\) yields
\[
h_T(t)=\mathbb E q_t(Z_t)=\mathbb E\ell_Z(Z_t),
\qquad
h_T'(t)=\operatorname{Cov}(q_t(Z_t),\ell_Z(Z_t)).
\]
Hoeffding's covariance identity, with
\[
q_t'(z)=A(t-z),\qquad \ell_Z'(z)=-C(z),
\]
therefore gives
\[
\boxed{
h_X'(t)-h_T'(t)
=\iint K_t(u,v)A(u)C(t-v)\,du\,dv-A(t).
}
\]
Here \(K_t\) is the covariance kernel of \(U_t=t-Z_t\).

Equivalently, if \(V_t=-\log p_t^U\), then
\[
V_t''(u)=A(u)+C(t-u),\qquad
\int_0^t K_t(u,v)V_t''(v)\,dv=p_t^U(u).
\]
Multiplication by \(A(u)\), integration in \(u\), and subtraction of
\[
\operatorname{Var}(h_X(U_t))=\iint K_t(u,v)A(u)A(v)\,du\,dv
\]
show that the \(A\times A\) part of the total conditional curvature is exactly the variance term. Only the cross-curvature term \(A\times C\) remains.

The full derivation and pairwise-increment representation are recorded in
`ROBIN_CONDITIONAL_CROSS_CURVATURE_KERNEL_IDENTITY.md`.

This identity is exact for every \(t>0\), subject to the Robin endpoint decay. For \(t<z_*\), \(A\ge0\) and \(C>0\), so the cross-kernel integrand is positive. The remaining strict comparison is
\[
\iint K_t(u,v)A(u)C(t-v)\,du\,dv>A(t).
\]
The identity absorbs the variance exactly; it does not by itself prove this final inequality. For \(t\ge z_*\), \(C\) changes sign and the paired spectral cancellation must be retained.


## 14. Green operator and common-intermediate-spectrum interpolation

The cross-curvature kernel is the Green kernel of
\[
\mathcal L_t=-\frac{d}{du}\left(p_t(u)^{-1}\frac{d}{du}\right)
\]
with Dirichlet endpoint values. This gives the exact Dirichlet-energy identity
\[
\langle A,\mathcal G_tA\rangle
=\int_0^t\frac{[(\mathcal G_tA)'(u)]^2}{p_t(u)}\,du
=\operatorname{Var}_{\pi_t}(h_X(U_t)).
\]
The Green solution also satisfies
\[
(\mathcal G_tA)'=p_t(h_X-h_T),\qquad
(\mathcal G_tC_t)'=p_t[h_T-(\log f_Z)'(t-u)].
\]

Independently, the common intermediate Robin spectrum gives
\[
\widehat f_X=\prod_i\frac{1+s/\rho_i}{1+s/\eta_i},
\quad
\widehat f_Z=\prod_i\frac{1+s/\sigma_i}{1+s/\rho_i},
\quad
\eta_i\le\rho_i\le\sigma_i.
\]
Each factor is a zero-inflated exponential, and
\[
Y_{\eta_i,\rho_i}+Y_{\rho_i,\sigma_i}
\overset d=Y_{\eta_i,\sigma_i}.
\]
For finite products, changing the activation probabilities coordinate by coordinate yields
\[
\Delta_N(t)=
\sum_i\int_{p_i^X}^{p_i^T}
\left[\frac{R_i(t)}{1-pR_i(t)}\right]''dp,
\]
where \(R_i=1-F_{W_i+E_{\eta_i}}/F_{W_i}\) and \(p_i^T\ge p_i^X\). Thus the spectral route reduces to the scalar convexity criterion
\[
R_i''(1-pR_i)+2p(R_i')^2>0.
\]
The exact derivation, the equivalent ODEs for \(R_i\), and the limit passage requirements are recorded in
`ROBIN_GREEN_OPERATOR_AND_SPECTRAL_FACTOR_INTERPOLATION.md`.

This is a new reduction, not yet a proof of the scalar criterion. The finite-product activation interpolation must be combined with locally uniform convergence as the number of spectral factors tends to infinity; strictness in the limit must be retained.


## 15. Continuous spectral interpolation and the Weyl coefficient

The positive spectral interval count
\[
m(u)=\sum_{i\ge2}\mathbf1_{[\rho_i,\sigma_i)}(u)
\]
gives the Lévy density
\[
\Pi_Z(x)=\int_0^\infty e^{-ux}m(u)\,du.
\]
Interpolating the subordinator by \(Z_\theta\), with Laplace transform
\[
\mathbb E e^{-sZ_\theta}=\exp[-\theta\phi_Z(s)],
\]
and differentiating \(\log F_{X+Z_\theta}(t)\) along \(\theta\), yields the exact aggregate identity
\[
\boxed{
\Delta(t)=
\int_0^1\int_0^\infty
\frac{m(u)}u R_{u,\theta}''(t)\,du\,d\theta,
}
\]
where \(R_{u,\theta}=1-F_{X+Z_\theta+E_u}/F_{X+Z_\theta}\). The integrand is not pointwise nonnegative; the exact staircase \(m(u)\) must be retained.

The Weyl asymptotic \(m(u)\sim(\delta_\ell/\pi)\sqrt u\), combined with the optical profile \(F_\theta(t)\sim t^{-1/2}e^{-d_\theta^2/(4t)}\), gives
\[
\Delta(t)\sim\frac{d_T^2-d_X^2}{2t^3}.
\]
For the benchmark this coefficient is \(9/121\), matching the independent short-time certificate. The detailed derivation and the remaining oscillatory-count comparison are in
`ROBIN_GREEN_OPERATOR_AND_SPECTRAL_FACTOR_INTERPOLATION.md`.

This identifies the global intermediate-time problem as a signed integral against a positive spectral counting measure, with the Weyl part explicit and the Prüfer/counting staircase as the remaining correction.


## 16. Conditional-age tail-Lévy sign reduction

The continuous interpolation can be rewritten without the Laplace parameter. Define
\[
\overline\Pi_Z(y)=\int_y^\infty\Pi_Z(x)\,dx
=\int_0^\infty\frac{m(u)}u e^{-uy}\,du.
\]
For \(D_{\theta,t}=t-(X_c+Z_\theta)\mid X_c+Z_\theta\le t\),
\[
J_\theta(t)=\mathbb E[\overline\Pi_Z(D_{\theta,t})],
\qquad
\Delta(t)=\int_0^1J_\theta''(t)\,d\theta.
\]
The second derivative has the exact signed-source representation
\[
J_\theta''(t)=\frac1{F_\theta(t)}
\int_0^t\overline\Pi_Z(t-x)
\{f_\theta''(x)-2h_\theta(t)f_\theta'(x)
+[h_\theta(t)^2+A_\theta(t)]f_\theta(x)\}\,dx.
\]
Its primitive is
\[
H_{\theta,t}(x)=\frac{F_\theta(x)}{F_\theta(t)}
\{[h_\theta(x)-h_\theta(t)]^2+A_\theta(t)-A_\theta(x)\},
\]
and integration by parts gives
\[
\boxed{
J_\theta''(t)=-\int_0^t\Pi_Z(t-x)H_{\theta,t}(x)\,dx.
}
\]
The spectral representation also gives
\[
-\partial_y\log\Pi_Z(y)=\mathbb E_{\nu_y}U\ge\rho_2,\qquad
(\log\Pi_Z)''(y)=\operatorname{Var}_{\nu_y}(U)\ge0.
\]
Thus the exact spectral weight amplifies the terminal part of \(H_{\theta,t}\) at least exponentially in \(x\).

The primitive has a one-crossing diagnostic: with
\[
\Xi_{\theta,t}(x)=
\frac{[h_\theta(x)-h_\theta(t)]^2}{A_\theta(x)-A_\theta(t)},
\]
the sign of \(H_{\theta,t}\) is the sign of \(\Xi_{\theta,t}-1\). The sufficient differential inequality
\[
[h_\theta(x)-h_\theta(t)]h_\theta''(x)
<2A_\theta(x)[A_\theta(x)-A_\theta(t)]
\]
would make \(\Xi_{\theta,t}\) strictly decreasing. This inequality has not yet been established for the Robin family. Even with one crossing, the weighted terminal-lobe dominance remains the central sign problem.

Full derivation and the relation to weighted mean-inactivity-time literature are in
`ROBIN_CONDITIONAL_AGE_LEVY_TAIL_SIGN_REDUCTION.md`.


## 17. Spectral-edge exponential-moment test and uniform late-time positivity

For the conditional-age primitive \(H_{\theta,t}\), the exact transform identity is
\[
\int_0^t e^{ux}H_{\theta,t}(x)\,dx
=-\frac{e^{ut}}uR_{u,\theta}''(t).
\]
If \(H_{\theta,t}\) has one sign change from positive to negative, its exponential moment can only decrease in sign as \(u\) increases. Therefore it is enough to check the first spectral edge:
\[
R_{\rho_2,\theta}''(t)\ge0
\quad\Longrightarrow\quad
J_\theta''(t)\ge0.
\]
The one-crossing condition is equivalent to the weighted future-average inequality
\[
2\int_x^t\Lambda_\theta(s)A_\theta(s)\,ds
>
\Lambda_\theta(x)\int_x^tA_\theta(s)\,ds,
\qquad
\Lambda_\theta=-A_\theta'/A_\theta.
\]
This is the remaining shape condition for the middle-time route.

A separate exact ODE calculation gives, at every zero of \(R_{u,\theta}''\),
\[
\partial_tR_{u,\theta}''
=
\frac{u[(u+h_\theta)h_\theta''-2A_\theta^2]}
{(u+h_\theta)^2+A_\theta}.
\]
Thus positivity of the bracket forces every zero to be an upward crossing. Log-convexity of \(h_\theta\) together with \(h_\theta<u\) is a sufficient condition for this bracket to be positive; it is not asserted globally.

Finally, the first-pole tail \(f_X^{(k)}(t)=(-\eta_2)^kB_Xe^{-\eta_2t}+O(e^{-(\eta_2+\delta)t})\), combined with the exponential-moment gap \(\eta_2<\rho_2\), gives uniformly in \(\theta\in[0,1]\) and \(u\ge\rho_2\)
\[
R_{u,\theta}''(t)
=\frac{\eta_2^2B_\theta}{u-\eta_2}e^{-\eta_2t}
(1+O(e^{-\delta' t}))>0.
\]
Integrating the spectral representation reproduces
\[
h_X'(t)-h_T'(t)
\sim\eta_2B_X(M-1)e^{-\eta_2t},
\qquad M=\mathbb E e^{\eta_2Z_1}.
\]
The full proof and exact coefficient reduction are in
`ROBIN_SPECTRAL_EDGE_MOMENT_TEST_AND_UNIFORM_LATE_TIME_PROOF.md`.


## 18. One scalar negative-Schwarzian condition unifies the two shape tests

Define
\[
\mathfrak S_\theta=3(A_\theta')^2-2A_\theta A_\theta'',
\qquad A_\theta=-h_\theta'.
\]
Under \(A_\theta>0\), \(A_\theta'<0\), the condition \(\mathfrak S_\theta>0\) is equivalent to
\[
(A_\theta^{-1/2})''>0
\quad\text{and}\quad
S(h_\theta)<0.
\]
It implies the differential inequality
\[
\Lambda_\theta'>-\frac12\Lambda_\theta^2,
\qquad \Lambda_\theta=-A_\theta'/A_\theta.
\]
The latter yields the weighted future-average inequality required for the one-crossing of \(H_{\theta,t}\).

The same condition makes
\[
K_\theta(t)=2A_\theta(t)^2/h_\theta''(t)-h_\theta(t)
\]
strictly decreasing. Its optical and first-pole limits are \(+\infty\) and \(0\), respectively. At a zero of \(R_{u,\theta}''\), the derivative sign is the sign of \(u-K_\theta(t)\). The optical sign \(R_{u,\theta}''<0\) and the first-pole sign \(R_{u,\theta}''>0\) then imply exactly one zero, from negative to positive, for every \(u>0\).

The complete derivation is in
`ROBIN_NEGATIVE_SCHWARZIAN_UNIFIED_SHAPE_LEMMA.md`.

This unifies the one-crossing and unique-zero subproblems, but the negative-Schwarzian inequality itself remains to be proved on the intermediate-time Robin family. Moreover, the first-spectral-edge test applies only after its unique zero; the optical interval requires the existing short-time aggregate argument, and the interval between that certificate and the edge zero remains open.


## 18. First spectral-edge curvature: endpoint signs and conditional uniqueness

For
\[
Q_{u,\theta}(t)=R_{u,\theta}''(t),
\]
the differentiated optical saddle gives
\[
Q_{u,\theta}(t)\sim-\frac{2u}{\beta_\theta}<0
\quad(t\downarrow0),
\qquad \beta_\theta=\frac{(d_X+\theta\delta_\ell)^2}{4},
\]
for fixed \(u>0\). The uniform first-pole expansion gives
\[
Q_{u,\theta}(t)\sim
\frac{\eta_2^2B_\theta}{u-\eta_2}e^{-\eta_2t}>0
\quad(t\to\infty),\quad u\ge\rho_2.
\]
Thus the first-edge quantity has at least one zero.

At every zero its derivative is
\[
Q'=
\frac{u[(u+h_\theta)h_\theta''-2A_\theta^2]}
{(u+h_\theta)^2+A_\theta}.
\]
If \(h_\theta<\rho_2\) and \((\log h_\theta)''\ge0\), the numerator is strictly positive for \(u=\rho_2\). Therefore every zero after that point is an upward crossing. Combined with the negative short-time and positive late-time signs, a global log-convexity theorem on the region \(h_\theta<\rho_2\) would give a unique first-edge zero.

The differentiated short-time saddle remainder is required here; weak convergence of the scaled conditional age alone does not imply the derivative asymptotic. Full details and the conditional theorem are in
`ROBIN_FIRST_EDGE_CURVATURE_UNIQUE_CROSSING.md`.


## 19. First-edge score factorization: log-convexity is stronger than needed

Let \(\ell_\theta=(\log f_\theta)'\), \(\psi_\theta=f_\theta'/F_\theta\), and \(A_\theta=-h_\theta'\). At every zero of \(Q_{u,\theta}=R_{u,\theta}''\), the upward-crossing numerator factors exactly as
\[
\boxed{
(u+h_\theta)h_\theta''-2A_\theta^2
=(u+h_\theta)\psi_\theta'
+2A_\theta h_\theta(u+\ell_\theta).
}
\]
Thus the exact sufficient condition is
\[
(u+h_\theta)\psi_\theta'
+2A_\theta h_\theta(u+\ell_\theta)>0,
\]
which permits \(\psi_\theta'<0\) and is weaker than global log-convexity of \(h_\theta\).

The convolution score satisfies
\[
\ell_\theta(t)
=\mathbb E[\ell_X(X_c)\mid X_c+Z_\theta=t].
\]
Hence the single score-floor condition \(\ell_X>-\rho_2\) transfers to every interpolation parameter. The remaining term is controlled by the exact conditional identity
\[
\psi_\theta'
=\mathbb E_{\pi_{t,\theta}}[\psi_X'(U_t)]
+\operatorname{Cov}_{\pi_{t,\theta}}(\psi_X(U_t),h_X(U_t)).
\]
The covariance can be negative, so the sign of \(\psi_X'\) alone is not sufficient.

The full derivation and the direct alternative via \(h_X''\ge0\) are in
`ROBIN_FIRST_EDGE_SCORE_FACTOR_REDUCTION.md`.


## 20. Unified score coordinates for the Schwarzian and first-edge tests

Let \(q_\theta=(\log f_\theta)'\) and \(r_\theta=h_\theta-q_\theta=A_\theta/h_\theta\). The negative-Schwarzian functional has the exact form
\[
\frac{3(A_\theta')^2-2A_\theta A_\theta''}{h_\theta^2}
=
3\left(q_\theta'+\frac{2h_\theta r_\theta}{3}\right)^2
+r_\theta^2\left(q_\theta^2-\frac43h_\theta^2\right)
+2r_\theta q_\theta''.
\]
The first-edge zero-crossing numerator has the companion form
\[
\frac{(\rho_2+h_\theta)h_\theta''-2A_\theta^2}{h_\theta}
=
(\rho_2+h_\theta)q_\theta'
+r_\theta[2h_\theta\rho_2+(h_\theta-\rho_2)q_\theta].
\]
These identities put the one-crossing and first-edge criteria in the same density-score coordinates. The square term in the first identity should be retained; discarding it produces a stronger sufficient condition than necessary.

Full derivation and pointwise sufficient conditions are in
`ROBIN_SCORE_COORDINATE_NEGATIVE_SCHWARZIAN_AND_EDGE_TEST.md`.


## 21. Conditional-cumulant transport of the interpolation score

For the equality-conditioned law
\[
\pi^0_{t,\theta}(du)=
\frac{f_X(u)f_{Z_\theta}(t-u)}{f_\theta(t)}\,du,
\]
the density score of the convolution satisfies
\[
q_\theta=\mathbb E_{\pi^0}q_X,\qquad
q_\theta'=\mathbb E_{\pi^0}q_X'+\operatorname{Var}_{\pi^0}(q_X),
\]
\[
q_\theta''=\mathbb E_{\pi^0}q_X''
+3\operatorname{Cov}_{\pi^0}(q_X,q_X')
+\kappa_{3,\pi^0}(q_X).
\]
For the sublevel-conditioned law
\[
\pi^-_{t,\theta}(du)=
\frac{F_X(u)f_{Z_\theta}(t-u)}{F_\theta(t)}\,du,
\]
the reverse hazard and its derivative satisfy
\[
h_\theta=\mathbb E_{\pi^-}h_X,\qquad
A_\theta=\mathbb E_{\pi^-}A_X-\operatorname{Var}_{\pi^-}(h_X).
\]
These exact identities put the score-coordinate Schwarzian residual into conditional moments of the original \(X_c\) score. The variance correction in \(q_\theta'\) is positive; the covariance and third-cumulant terms in \(q_\theta''\) determine the remaining sign. Full derivation is in
`ROBIN_SCORE_COORDINATE_NEGATIVE_SCHWARZIAN_AND_EDGE_TEST.md`.


## 8. Updated score-shape status

The score-convexity hypothesis for the fixed \(\kappa=4\) Robin benchmark is now established:
\[
q_X''(t)>0\quad(0<t\le0.0231),\qquad
q_X'(t)>0\quad(t\ge0.0231),\qquad
q_X(0.0231)<0.
\]
The short-time score asymptotic fixes \(q_X'<0\) near zero, so the score has a unique minimum while remaining negative. The score-convexity lemma therefore proves
\[
h_X''(t)\ge0\quad(t>0).
\]

This removes the score-shape obstruction from route A. The remaining route-A acceptance condition is the strict Brascamp--Lieb harmonic-curvature comparison
\[
\mathbb E_{\pi_t}\left[
\frac{A_X(U_t)C_Z(t-U_t)}
{A_X(U_t)+C_Z(t-U_t)}
\right]>A_X(t)
\]
on the time range where the conditional density is log-concave, together with the required treatment of the remaining times. The existing short-time BL certificate covers \(0<t\le10^{-4}\); the middle-time merge result must be checked against its actual source and dependency files before it is used as a completed certificate.


## 9. Updated Brascamp--Lieb status

The archived \(\alpha_X\), \(\gamma_Z\), phase-mass, and score-ratio envelope outputs give a positive Brascamp--Lieb margin through the first curvature zero \(z_*<0.01103\). An independent interval checker of the deterministic merge arithmetic gives
\[
\boxed{
\frac{\mathbb E_{\pi_t}[\mathcal H_t(U)]}{A_X(t)}
>1.0369359057,\qquad 0<t\le z_*.
}
\]
Thus
\[
\boxed{\Delta(t)>0,\qquad 0<t\le z_*<0.01103.}
\]
The new checker and its provenance are archived in ROBIN_BRASCAMP_LIEB_MERGE_RECHECK.md and the four robin_bl_merge_recheck_* files.

Dependency boundary: the original alpha-X and gamma-Z source files are absent from the current branch tree, although their native outputs and provenance records remain. The new checker verifies the merge arithmetic conditional on those archived envelope outputs; it does not recompute those upstream interval certificates.

The remaining time range \(t>z_*\) is still open for the full renewal comparison. The first-edge/interpolation route remains the main candidate for this range.
