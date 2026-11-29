# Robin renewal inequality: Green operator and spectral-factor interpolation

## 1. Purpose

This note develops both structural routes for
\[
\Delta(t)=h_X'(t)-h_T'(t)>0.
\]
No time-grid scan or numerical threshold is introduced. The first route identifies the exact Sturm–Liouville Green operator behind the cross-curvature kernel. The second uses the common intermediate half-spectrum \(\rho_i\) to pair the \(X_c\) and \(Z_c\) Laplace factors mode by mode.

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
with the established ordering
\[
0<\eta_i\le\rho_i\le\sigma_i.
\]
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

If (4.4) is established for the infinite leave-one-factor-out laws, then every spectral-factor contribution in (4.2) is nonnegative and any one strict contribution gives \(\Delta(t)>0\). Alternatively, one can first prove the finite-\(N\) inequalities and then establish locally uniform convergence of \(h_{X_N}'\) and \(h_{T_N}'\) on compact subsets of \(t>0\), retaining a strict contribution in the limit.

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
- the exact common-intermediate-spectrum factorization \(\eta_i\le\rho_i\le\sigma_i\);
- the zero-inflated exponential representation and modewise telescoping identity;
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
