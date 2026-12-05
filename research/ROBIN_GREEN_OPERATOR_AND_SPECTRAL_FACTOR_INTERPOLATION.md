# Robin renewal inequality: Green operator and conditional spectral-factor interpolation

> **Status (2026-12-06):** Sections 1–2 give exact Green-operator and covariance identities. The probability-law, zero-inflated-exponential, activation-interpolation, and positive Lévy-count constructions in Sections 3–5 and 9–12 are conditional on the additional all-index ordering \(R_i\le L_i\) for every \(i\ge2\). This ordering has not been established for the present benchmark. The active manuscript theorem does not use these conditional constructions; its accepted CDF-moment certificates establish the required reverse-hazard sign directly. The Weyl-scale calculation in Section 11 is a formal leading-order calculation within the same conditional spectral-count representation, not an independent global certificate.


## 1. Purpose

This note develops both structural routes for
\[
\Delta(t)=h_X'(t)-h_T'(t)>0.
\]
No time-grid scan or numerical threshold is introduced. The first route identifies the exact Sturm–Liouville Green operator behind the cross-curvature kernel. The second explores a common intermediate half-spectrum \(\rho_i\) to pair the \(X_c\) and \(Z_c\) Laplace factors mode by mode, conditional on an additional all-index ordering stated in Section 3.

The exact cross-curvature identity already established is
\[
\boxed{
\Delta(t)+A(t)=
\iint_{[0,t]^2}K_t(u,v)A(u)C(t-v)\,du\,dv,
}
\tag{1.1}
\]
where
\[
A(u)=-h_X'(u),\qquad
C(v)=-(\log f_Z(v))'',
\]
\[
p_t(u)=\frac{F_X(u)f_Z(t-u)}{F_T(t)},\qquad
w_t(u)=\int_0^u p_t(s)\,ds,
\]
and
\[
K_t(u,v)=w_t(u\wedge v)[1-w_t(u\vee v)].
\]

## 2. Green-operator formulation

Define
\[
(\mathcal G_t\varphi)(u)=\int_0^tK_t(u,v)\varphi(v)\,dv.
\]
For fixed \(v\), the derivative of the kernel satisfies
\[
\frac{\partial_uK_t(u,v)}{p_t(u)}
=
\begin{cases}
1-w_t(v),&u<v,\\
-w_t(v),&u>v.
\end{cases}
\]
It has a downward jump of one at \(u=v\). Therefore
\[
\boxed{
\mathcal L_t:=-\frac{d}{du}
\left(\frac1{p_t(u)}\frac{d}{du}\right),
\qquad
\mathcal L_t\mathcal G_t\varphi=\varphi,
}
\tag{2.1}
\]
with Dirichlet values \((\mathcal G_t\varphi)(0)=(\mathcal G_t\varphi)(t)=0\). Thus \(K_t\) is the positive Green kernel of a one-dimensional Sturm–Liouville operator.

Let
\[
g_A=\mathcal G_t A,\qquad g_C=\mathcal G_t C_t,
\qquad C_t(v)=C(t-v).
\]
The exact identities
\[
\boxed{
g_A'(u)=p_t(u)[h_X(u)-h_T(t)],
}
\tag{2.2}
\]
\[
\boxed{
g_C'(u)=p_t(u)[h_T(t)-(\log f_Z)'(t-u)]
}
\tag{2.3}
\]
follow by integrating the Green equation once and using
\[
\mathbb E_{\pi_t}h_X(U_t)
=\mathbb E_{\pi_t}(\log f_Z)'(t-U_t)=h_T(t).
\]
In particular,
\[
\boxed{
\Delta(t)+A(t)=\int_0^t A(u)g_C(u)\,du.
}
\tag{2.4}
\]
This is a one-dimensional Green-potential formula for the desired cross term.

The total conditional potential
\[
V_t(u)=-\log p_t(u)
\]
satisfies
\[
V_t''(u)=A(u)+C(t-u).
\]
Since
\[
\mathcal G_t V_t''=p_t,
\]
we have
\[
g_C=p_t-g_A.
\]
The Dirichlet energy identity gives
\[
\boxed{
\langle A,\mathcal G_t A\rangle
=\int_0^t\frac{g_A'(u)^2}{p_t(u)}\,du
=\operatorname{Var}_{\pi_t}(h_X(U_t)).
}
\tag{2.5}
\]
Consequently
\[
\boxed{
\Delta(t)=
\mathbb E_{\pi_t}A(U_t)-A(t)
-\int_0^t\frac{g_A'(u)^2}{p_t(u)}\,du.
}
\tag{2.6}
\]
The variance is exactly the Green energy of the source \(A\).

Because \(K_t\) is a continuous symmetric positive kernel on the compact interval, it has a compact positive-operator spectral resolution. If \(K_t e_n=\mu_n e_n\), \(\mu_n>0\), then
\[
\boxed{
\Delta(t)+A(t)
=\sum_{n\ge1}\mu_n
\langle A,e_n\rangle
\langle C_t,e_n\rangle.
}
\tag{2.7}
\]
For \(t<z_*\), \(A>0\) and \(C_t>0\), so the kernel integral is positive. The unresolved issue is its size relative to \(A(t)\). For \(t>z_*\), the signed projections in (2.7) must retain the Robin spectral cancellations.

## 3. Exact pairing of the Robin Laplace factors

Use the shifted spectral rates
\[
\eta_i=\lambda_{i+1}-c,\qquad
\rho_i=R_i-c,\qquad
\sigma_i=L_i-c,
\]
with the established min--max inequality and a separate additional hypothesis:
\[
0<\eta_i\le\rho_i,\qquad
\text{(H)}\quad \rho_i\le\sigma_i\quad\text{for every }i\ge2.
\]
The first inequality is established by the min--max argument used in the manuscript. Hypothesis (H), equivalent to \(R_i\le L_i\) for every \(i\ge2\), is an additional spectral comparison and remains open for this benchmark. All probability-law representations involving \(Y_{\rho_i,\sigma_i}\), the activation ordering, and the nonnegative spectral counting measure below are conditional on (H). The algebraic quotient of the Laplace products remains valid without (H), but its interpretation as a probability law or positive Lévy measure requires (H).
The Laplace products are
\[
\boxed{
\widehat f_X(s)=
\prod_{i\ge2}\frac{1+s/\rho_i}{1+s/\eta_i},
\qquad
\widehat f_Z(s)=
\prod_{i\ge2}\frac{1+s/\sigma_i}{1+s/\rho_i},
}
\tag{3.1}
\]
and hence
\[
\boxed{
\widehat f_T(s)=
\prod_{i\ge2}\frac{1+s/\sigma_i}{1+s/\eta_i}.
}
\tag{3.2}
\]
The intermediate right-half rate \(\rho_i\) cancels exactly in the product for \(T_c=X_c+Z_c\).

For \(0<a<b\), define \(Y_{a,b}\) by
\[
\Pr(Y_{a,b}=0)=\frac ab,
\qquad
f_{Y_{a,b}}(x)=\frac{a(b-a)}b e^{-ax}\mathbf1_{x>0}.
\]
Its Laplace transform is
\[
\mathbb E e^{-sY_{a,b}}
=\frac{1+s/b}{1+s/a}.
\]
Therefore the factorization (3.1) is the independent-sum representation
\[
X_c\overset d=\sum_{i\ge2}Y_{\eta_i,\rho_i},
\qquad
Z_c\overset d=\sum_{i\ge2}Y_{\rho_i,\sigma_i},
\]
with independence between the two families. Mode by mode,
\[
\boxed{
Y_{\eta_i,\rho_i}+Y_{\rho_i,\sigma_i}
\overset d=Y_{\eta_i,\sigma_i}.
}
\tag{3.3}
\]
This identity is exact, not asymptotic.

Equivalently, a \(Y_{a,b}\) variable is a zero-inflated exponential:
\[
Y_{a,b}=B E_a,\qquad
\Pr(B=1)=1-\frac ab,\quad E_a\sim\operatorname{Exp}(a).
\]
Thus the \(i\)-th factor of \(X_c\) has activation probability
\[
p_i^X=1-\frac{\eta_i}{\rho_i},
\]
whereas the corresponding factor of \(T_c\) has
\[
p_i^T=1-\frac{\eta_i}{\sigma_i}.
\]
Since \(\rho_i\le\sigma_i\),
\[
\boxed{p_i^T\ge p_i^X.}
\tag{3.4}
\]
There is an explicit monotone coupling of the two marginal factors: use the same \(E_{\eta_i}\) and a common uniform variable to activate the \(T\)-factor at the lower threshold \(\eta_i/\sigma_i\) and the \(X\)-factor at the higher threshold \(\eta_i/\rho_i\). This gives \(Y_{\eta_i,\sigma_i}\ge Y_{\eta_i,\rho_i}\) in that coupling. The coupling is a statement about the factor marginals; the independent convolution identity (3.3) supplies the law of \(T_c\).

## 4. A factor-by-factor interpolation identity for the target

First truncate the products at \(N\). Let \(F_{\mathbf p}\) be the CDF of
\[
S_{\mathbf p}=\sum_{i=2}^N B_iE_{\eta_i},
\qquad
\Pr(B_i=1)=p_i,
\]
where the \(B_i\) and exponentials are independent. The \(X_N\) and \(T_N\) products correspond to the activation vectors \(\mathbf p^X\) and \(\mathbf p^T\).

Change the activation coordinates one at a time. During the change of coordinate \(i\), let \(W_i\) be the sum of all other factors and denote its CDF by \(F_i\). Let
\[
G_i(t)=\Pr(W_i+E_{\eta_i}\le t)
=\eta_i\int_0^t e^{-\eta_i(t-u)}F_i(u)\,du.
\]
For activation probability \(p\), the CDF of \(W_i+B_iE_{\eta_i}\) is
\[
F_{i,p}(t)=(1-p)F_i(t)+pG_i(t).
\]
Define the exact ratio
\[
R_i(t)=1-\frac{G_i(t)}{F_i(t)},\qquad 0<R_i(t)<1.
\]
Then
\[
\boxed{
F_{i,p}(t)=F_i(t)[1-pR_i(t)],
\qquad
\partial_p\log F_{i,p}(t)
=-\frac{R_i(t)}{1-pR_i(t)}.
}
\tag{4.1}
\]
Telescoping the coordinate changes gives the exact identity
\[
\boxed{
\Delta_N(t)
=
\sum_{i=2}^N
\int_{p_i^X}^{p_i^T}
\left[
\frac{R_i(t)}{1-pR_i(t)}
\right]''dp.
}
\tag{4.2}
\]
Here each \(R_i\) is formed from the leave-one-factor-out distribution at the corresponding stage of the interpolation path.

The second derivative in (4.2) is
\[
\boxed{
\left[\frac{R_i}{1-pR_i}\right]''
=
\frac{
R_i''(1-pR_i)+2p(R_i')^2
}{
(1-pR_i)^3
}.
}
\tag{4.3}
\]
Thus a sufficient factorwise positivity criterion is
\[
\boxed{
R_i''(t)[1-pR_i(t)]+2p[R_i'(t)]^2>0
}
\tag{4.4}
\]
for each leave-one-factor-out law and every \(p\in[p_i^X,p_i^T]\).

This is a purely symbolic criterion. It has no prescribed numerical constants.

## 5. The remaining scalar lemma in terms of the reverse hazard

The ratio \(G_i/F_i\) satisfies a first-order equation. Put
\[
h_i(t)=\frac{F_i'(t)}{F_i(t)},\qquad
A_i(t)=-h_i'(t),\qquad H_i(t)=\frac{G_i(t)}{F_i(t)}=1-R_i(t).
\]
Since \(G_i'=\eta_i(F_i-G_i)\),
\[
H_i'=\eta_i-(\eta_i+h_i)H_i.
\]
Consequently
\[
\boxed{
R_i'=h_i-(\eta_i+h_i)R_i,
}
\tag{5.1}
\]
\[
\boxed{
R_i''=
\eta_i(\eta_i+h_i)
-(1-R_i)\big[(\eta_i+h_i)^2+A_i\big].
}
\tag{5.2}
\]
Equations (4.4), (5.1), and (5.2) reduce the spectral-factor route to a one-dimensional shape lemma for the leave-one-factor-out CDF.

For the empty leave-one-out sum, \(F_i\equiv1\), so \(R_i(t)=e^{-\eta_i t}\), and
\[
\left[\frac{R_i}{1-pR_i}\right]''
=
\frac{\eta_i^2e^{-\eta_i t}(1+pe^{-\eta_i t})}
{(1-pe^{-\eta_i t})^3}>0.
\]
The first factor is therefore strictly positive. For a nonempty leave-one-factor-out sum, (4.4) is the remaining condition; it has not yet been proved for the full Robin family.

The criterion (4.4) is a useful diagnostic, but it is not a valid global termwise proof target in the atomless infinite-product limit. Indeed, removing one fixed spectral factor does not change the short-time optical length. If
\[
F_i(t)\sim C_i t^{-1/2}e^{-\beta_X/t},
\qquad h_i(t)\sim\frac{\beta_X}{t^2},
\qquad \beta_X=\frac{d_X^2}{4},
\]
then for fixed \(\eta_i\)
\[
\frac{G_i(t)}{F_i(t)}
\sim\frac{\eta_i}{h_i(t)}
\sim\frac{\eta_i t^2}{\beta_X},
\qquad
R_i(t)=1-\frac{G_i(t)}{F_i(t)}
\sim1-\frac{\eta_i t^2}{\beta_X}.
\]
For any fixed \(p_i<1\),
\[
\frac{R_i(t)}{1-p_iR_i(t)}
=
\frac1{1-p_i}
-\frac{\eta_i t^2}{\beta_X(1-p_i)^2}
+o(t^2),
\]
so its second derivative is negative for sufficiently small \(t\). Thus the individual mode contributions need not be positive. The finite-product atom at zero changes this endpoint asymptotic, and the limits \(N\to\infty\) and \(t\downarrow0\) do not commute. The correct spectral strategy is to aggregate the mode contributions before taking the infinite-product limit.

## 6. How the two routes fit together

The Green route gives the continuous operator identity
\[
\Delta+A(t)=\langle A,\mathcal G_t C_t\rangle,
\qquad
\mathcal G_t=\mathcal L_t^{-1}.
\]
The spectral-factor route gives a discrete decomposition of the same \(\Delta\) into changes of individual activation probabilities:
\[
\Delta_N=\sum_i\int_{p_i^X}^{p_i^T}\varphi_{i,p}''(t)\,dp.
\]
They are complementary:

- The Green kernel describes how the conditional law distributes the two curvature sources in physical time.
- The factor interpolation describes how the \(X_c\) to \(T_c\) change is assembled from the common intermediate Robin half-spectrum.
- A proof of the scalar convexity criterion (4.4) would give a sign decomposition before taking the infinite spectral limit; the Green representation would then provide its continuum interpretation.

## 7. Literature boundary

The following established tools were checked:

1. Y. Yu, “Stochastic Ordering of Exponential Family Distributions and Their Mixtures,” *Journal of Applied Probability* **46** (2009), 244–254, DOI [10.1239/jap/1238592127](https://doi.org/10.1239/jap/1238592127). Its relative-log-concavity theorem converts log-concavity of a density ratio into reversed-hazard ordering under an endpoint condition. It does not establish the derivative ordering \(h_T'<h_X'\).
2. A. Saumard and J. A. Wellner, “Log-concavity and strong log-concavity: A review,” *Statistics Surveys* **8** (2014), 45–114, DOI [10.1214/14-SS107](https://doi.org/10.1214/14-SS107). Efron's theorem gives preservation of log-concavity under convolution; it does not by itself give the third-order curvature comparison required here.
3. M. Ernst, G. Reinert and Y. Swan, “First-order covariance inequalities via Stein's method,” *Bernoulli* **26** (2020), 2051–2081, DOI [10.3150/19-BEJ1182](https://doi.org/10.3150/19-BEJ1182). This supplies the general covariance/Stein representation used in the Green-kernel derivation.

No general closure theorem for convexity of the reverse hazard under convolution is being assumed.

## 8. Current status and next proof target

Established in this note:

- the Sturm–Liouville Green operator and its Dirichlet-energy representation;
- the algebraic common-intermediate spectral product factorization; the probability-law interpretation additionally assumes (H), which remains open;
- the zero-inflated exponential representation and modewise telescoping identity, conditional on (H);
- the finite-product activation interpolation formula (4.2);
- the exact scalar criterion (4.4) that would make every factor contribution nonnegative.

Still open:

\[
\boxed{
R_i''(t)[1-pR_i(t)]+2p[R_i'(t)]^2>0
}
\]
for the nonempty leave-one-factor-out Robin distributions.

This scalar lemma is now the preferred target for the spectral-factor route. In parallel, the Green route should study the sign of the cross projections in (2.7), retaining the full Robin spectral pairing rather than bounding individual residues by absolute values.

No numerical certificate is claimed and no full spectrum has been recomputed.


## 9. Conditional continuous Lévy interpolation: the aggregate spectral-pairing identity

This section is conditional on (H), namely \(R_i\le L_i\) for all \(i\ge2\). Under (H), the spectral intervals \([\rho_i,\sigma_i)\) define a nonnegative counting function and hence a positive Lévy measure. Without (H), the interval-counting expression is signed and the subordinator/probability interpretation below is unavailable.

The modewise factorization has a continuous counterpart which keeps the entire spectral interval count together.

Let \(Z_\theta\), \(0\le\theta\le1\), be the subordinator with Laplace transform
\[
\mathbb E e^{-sZ_\theta}=e^{-\theta\phi_Z(s)},
\qquad
\phi_Z(s)=\int_0^\infty(1-e^{-sx})\Pi_Z(x)\,dx.
\]
Set
\[
F_\theta(t)=\Pr(X_c+Z_\theta\le t).
\]
The generator of this finite-variation subordinator gives
\[
\partial_\theta F_\theta(t)
=\int_0^\infty[F_\theta(t-x)-F_\theta(t)]\Pi_Z(x)\,dx.
\]
Define
\[
R_{x,\theta}(t)=1-\frac{F_\theta(t-x)}{F_\theta(t)},
\]
where \(F_\theta(s)=0\) for \(s\le0\). Then
\[
\partial_\theta\log F_\theta(t)
=-\int_0^\infty R_{x,\theta}(t)\Pi_Z(x)\,dx.
\]
Integrating from \(\theta=0\) to \(1\), and differentiating twice in \(t\), yields the exact identity
\[
\boxed{
\Delta(t)=
\int_0^1\int_0^\infty
\partial_t^2R_{x,\theta}(t)\,
\Pi_Z(x)\,dx\,d\theta.
}
\tag{9.1}
\]
The interchange is justified on compact \(t\)-intervals by the Robin endpoint suppression and the Lévy integrability \(\int_0^1x\Pi_Z(x)\,dx<\infty\).

Now use the exact Robin spectral counting representation
\[
\Pi_Z(x)=\int_0^\infty e^{-ux}m(u)\,du,
\qquad
m(u)=\sum_{i\ge2}\mathbf1_{[\rho_i,\sigma_i)}(u)\ge0.
\]
For fixed \(u,\theta\), let
\[
G_{u,\theta}(t)
=u e^{-ut}\int_0^t e^{us}F_\theta(s)\,ds
=\Pr(X_c+Z_\theta+E_u\le t),
\]
where \(E_u\sim\operatorname{Exp}(u)\), and put
\[
R_{u,\theta}(t)=1-\frac{G_{u,\theta}(t)}{F_\theta(t)}.
\]
Fubini's theorem gives
\[
\int_0^\infty e^{-ux}R_{x,\theta}(t)\,dx
=\frac1u R_{u,\theta}(t).
\]
Therefore (9.1) becomes
\[
\boxed{
\Delta(t)=
\int_0^1\int_0^\infty
\frac{m(u)}u\,R_{u,\theta}''(t)\,du\,d\theta.
}
\tag{9.2}
\]
This is the continuous spectral-factor pairing: all modes are aggregated into the nonnegative counting weight \(m(u)/u\), rather than estimated one at a time.

The scalar function \(R_{u,\theta}\) satisfies
\[
R_{u,\theta}'=h_\theta-(u+h_\theta)R_{u,\theta},
\]
\[
R_{u,\theta}''
=u(u+h_\theta)
-(1-R_{u,\theta})[(u+h_\theta)^2+A_\theta],
\]
where \(h_\theta=F_\theta'/F_\theta\) and \(A_\theta=-h_\theta'\). Thus the remaining proof is a signed integral comparison:
\[
\boxed{
\int_0^\infty\frac{m(u)}u R_{u,\theta}''(t)\,du
}
\]
must be shown positive after the full spectral count is retained.

Importantly, \(R_{u,\theta}''\) is not pointwise nonnegative in \(u\). For fixed \(u\) and short \(t\), the optical asymptotic gives
\[
R_{u,\theta}(t)
=1-\frac{u t^2}{\beta_\theta}+o(t^2),
\qquad
\beta_\theta=\frac{(\text{optical length of }X_c+Z_\theta)^2}{4},
\]
so
\[
R_{u,\theta}''(t)\sim-\frac{2u}{\beta_\theta}<0.
\]
The positive short-time result therefore comes from the aggregate integral over \(u\), with its \(u\sim t^{-2}\) region retained. This rules out a naive termwise positivity argument and identifies the correct place for the Robin Weyl counting asymptotic
\[
m(u)=\frac{\delta_\ell}{\pi}\sqrt u+O(1).
\]

## 10. Updated proof target

The two routes now meet at the same object:

- Green route: \(\Delta+A(t)=\langle A,\mathcal G_t C_t\rangle\).
- Spectral interpolation route:
  \[
  \Delta(t)=\int_0^1\int_0^\infty\frac{m(u)}uR_{u,\theta}''(t)\,du\,d\theta.
  \]

The next analytic task is to control the aggregate \(u\)-integral using the exact interval-counting function \(m(u)\), its Weyl asymptotic, and its finite low-frequency staircase. No pointwise sign of \(R_{u,\theta}''\) is assumed.


## 11. Weyl-scale evaluation: the spectral interpolation reproduces the short-time coefficient

The continuous representation (9.2) identifies the dominant spectral scale as \(u\asymp t^{-2}\). For fixed \(\theta\), the high-frequency Laplace exponent gives the optical length
\[
d_\theta=d_X+\theta\delta_\ell,\qquad
\beta_\theta=\frac{d_\theta^2}{4}.
\]
The short-time CDF therefore has the leading form
\[
F_\theta(t)\asymp t^{-1/2}e^{-\beta_\theta/t}.
\]
For \(u=y/t^2\), the exponential-convolution ratio has the leading profile
\[
\frac{G_{u,\theta}(t)}{F_\theta(t)}
\sim\frac{y}{\beta_\theta+y},
\qquad
R_{u,\theta}(t)\sim\frac{\beta_\theta}{\beta_\theta+ut^2}.
\]
Differentiating with respect to \(t\) at fixed \(u\),
\[
R_{u,\theta}''(t)
\sim
\frac{2\beta_\theta u(-\beta_\theta+3ut^2)}
{(\beta_\theta+ut^2)^3}.
\]
The conditional Robin Weyl count is
\[
m(u)\sim\frac{\delta_\ell}{\pi}\sqrt u.
\]
Substituting these leading terms into (9.2), and setting \(u=y/t^2\), gives
\[
\begin{aligned}
\int_0^\infty\frac{m(u)}uR_{u,\theta}''(t)\,du
&\sim\frac{\delta_\ell}{\pi t^3}
\int_0^\infty
\frac{2\beta_\theta\sqrt y(-\beta_\theta+3y)}
{(\beta_\theta+y)^3}\,dy\\
&=\frac{2\delta_\ell\sqrt{\beta_\theta}}{t^3}
=\frac{\delta_\ell d_\theta}{t^3}.
\end{aligned}
\]
Here the dimensionless integral is exact:
\[
\int_0^\infty
\frac{2\beta\sqrt y(-\beta+3y)}{(\beta+y)^3}\,dy
=2\pi\sqrt\beta.
\]
Integrating over \(\theta\in[0,1]\) yields
\[
\boxed{
\Delta(t)\sim
\frac{\delta_\ell}{t^3}
\int_0^1(d_X+\theta\delta_\ell)\,d\theta
=
\frac{d_T^2-d_X^2}{2t^3}.
}
\tag{11.1}
\]
For the present geometry \(d_X=7/22\), \(\delta_\ell=2/11\), and \(d_T=1/2\), so the coefficient is
\[
\frac{d_T^2-d_X^2}{2}=\frac9{121}.
\]
This independently recovers the established short-time asymptotic coefficient directly from the positive Robin spectral counting function. The calculation is a leading-order Weyl/Laplace asymptotic; a uniform remainder estimate for the \(u\sim t^{-2}\) scaling is still needed if it is to replace the existing short-time certificate.

## 12. Remaining global spectral comparison

The global sign is now isolated in
\[
\mathfrak I_\theta(t)=
\int_0^\infty\frac{m(u)}uR_{u,\theta}''(t)\,du.
\]
The Weyl term gives the correct positive short-time leading coefficient. The full function \(R_{u,\theta}''\) changes sign in \(u\), so positivity must come from the aggregate against the exact staircase \(m(u)\), not from pointwise positivity of the integrand.

A natural next decomposition is
\[
m(u)=\frac{\delta_\ell}{\pi}\sqrt u+\mathfrak m_{\rm osc}(u),
\]
with the low-frequency staircase retained exactly and the high-frequency discrepancy \(\mathfrak m_{\rm osc}\) bounded through Sturm counting/Prüfer phase estimates. The objective is to control
\[
\int_0^\infty
\frac{\mathfrak m_{\rm osc}(u)}uR_{u,\theta}''(t)\,du
\]
against the explicit Weyl contribution. This is the current structural target for the intermediate-time region.
