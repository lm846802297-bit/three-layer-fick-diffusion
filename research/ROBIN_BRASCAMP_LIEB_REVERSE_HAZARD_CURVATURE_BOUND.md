# Brascamp--Lieb curvature comparison for the Robin convolution reverse hazard

## 1. Conditional potential curvature

For
\[
\pi^-_{t,\theta}(du)
=\frac{F_X(u)f_{Z_\theta}(t-u)}{F_\theta(t)}\,du,
\]
write
\[
h_X=\frac{f_X}{F_X},\qquad
\ell_\theta=(\log f_{Z_\theta})',\qquad
A_X=-h_X',\qquad
C_\theta=-(\log f_{Z_\theta})''.
\]
The negative log-density \(V=-\log(F_X(u)f_{Z_\theta}(t-u))+\text{constant}\) has
\[
\boxed{V''(u)=A_X(u)+C_\theta(t-u).}
\tag{1.1}
\]
The exact reverse-hazard curvature identity is
\[
\boxed{
A_\theta(t)
=-\operatorname{Cov}_{\pi^-}(h_X(U),\ell_\theta(t-U))
=\mathbb E_{\pi^-}A_X-\operatorname{Var}_{\pi^-}(h_X).
}
\tag{1.2}
\]

## 2. A sharp consequence when both component curvatures are nonnegative

Assume on \(0<u<t\) that
\[
A_X(u)>0,\qquad C_\theta(t-u)\ge0.
\]
Then \(V''\ge A_X,C_\theta\ge0\), and the one-dimensional asymmetric Brascamp--Lieb covariance inequality applies:
\[
|\operatorname{Cov}_\mu(g,h)|
\le
\left(\int|g'|\,d\mu\right)
\sup\frac{|h'|}{V''},
\]
as well as its version with \(g,h\) interchanged.

Use \(g=h_X\), \(h(u)=\ell_\theta(t-u)\). Since
\[
|g'|=A_X,\qquad |h'|=C_\theta(t-u),
\]
the first orientation gives
\[
A_\theta\le
\mathbb E_{\pi^-}A_X
\sup\frac{C_\theta}{A_X+C_\theta}
\le\mathbb E_{\pi^-}A_X.
\]
The swapped orientation gives the stronger comparison
\[
A_\theta\le
\mathbb E_{\pi^-}C_\theta(t-U)
\sup\frac{A_X}{A_X+C_\theta}
\le\mathbb E_{\pi^-}C_\theta(t-U).
\]
But the last expectation is exactly computable by integration by parts:
\[
\begin{aligned}
\mathbb E_{\pi^-}C_\theta(t-U)
&=-\frac1{F_\theta(t)}
\int_0^tF_X(u)f_{Z_\theta}''(t-u)\,du\\
&=\frac1{F_\theta(t)}
\int_0^tf_X(u)f_{Z_\theta}'(t-u)\,du\\
&=\frac{f_\theta'(t)}{F_\theta(t)}
=h_\theta(t)^2-A_\theta(t).
\end{aligned}
\]
Therefore
\[
\boxed{
C_\theta\ge0\text{ on }(0,t)
\quad\Longrightarrow\quad
A_\theta(t)\le\frac12h_\theta(t)^2.
}
\tag{2.1}
\]
Equivalently,
\[
\boxed{\lambda_\theta(t)=t^2A_\theta(t)
\le\frac12[t h_\theta(t)]^2.}
\tag{2.2}
\]
This uses the variance cancellation and the asymmetric covariance inequality together; it is sharper than dropping the variance in (1.2).

## 3. Quantitative extension when the delayed curvature has a small negative part

The sign condition \(C_\theta\ge0\) can be relaxed. Suppose for some \(0\le\eta<1\),
\[
C_\theta(t-u)\ge-\eta A_X(u)
\qquad(0<u<t).
\]
Then
\[
V''=A_X+C_\theta\ge(1-\eta)A_X>0,
\]
and
\[
\sup\frac{A_X}{V''}\le\frac1{1-\eta}.
\]
The swapped asymmetric Brascamp--Lieb inequality gives
\[
A_\theta
\le\frac1{1-\eta}\,
\mathbb E_{\pi^-}|C_\theta(t-U)|.
\]
Put
\[
N_\theta(t)=
\mathbb E_{\pi^-}\big[(-C_\theta(t-U))_+\big].
\]
Since \(\mathbb E C_\theta=h_\theta^2-A_\theta\),
\[
\mathbb E|C_\theta|
=\mathbb E C_\theta+2N_\theta
=h_\theta^2-A_\theta+2N_\theta.
\]
It follows that
\[
(1-\eta)A_\theta
\le h_\theta^2-A_\theta+2N_\theta,
\]
hence
\[
\boxed{
A_\theta(t)\le
\frac{h_\theta(t)^2+2N_\theta(t)}{2-\eta}.
}
\tag{3.1}
\]
Consequently,
\[
\boxed{
\lambda_\theta(t)\le
\frac{[t h_\theta(t)]^2+2t^2N_\theta(t)}{2-\eta}.
}
\tag{3.2}
\]
This is the useful form for the Robin benchmark: if the negative part of \(C_\theta(t-u)\) is confined to the early-\(u\) optical strip, then the factor \(F_X(u)\) in \(\pi^-\) suppresses \(N_\theta(t)\).

## 4. Exact location of the negative-curvature strip

Suppose \(C_\theta(s)\ge0\) for \(0<s\le z_\theta^*\), with a single sign change thereafter. For a fixed \(t\), the negative part of \(C_\theta(t-u)\) is confined to
\[
0<u<t-z_\theta^*.
\]
Thus
\[
N_\theta(t)
=\frac1{F_\theta(t)}
\int_0^{(t-z_\theta^*)_+}
F_X(u)f_{Z_\theta}(t-u)
[-C_\theta(t-u)]\,du.
\tag{4.1}
\]
This is an exact localized expression, not an absolute-value bound over the full convolution interval.

The next analytic task is to bound (4.1) using the optical endpoint form of \(F_X\), while obtaining a direct upper bound on \(t h_\theta(t)\). No spectral roots or finite-mode sums are required for the structural inequality.

## 5. Relation to the first-edge bridge

The previously selected root-free two-band argument only needs an explicit \(\Lambda\) such that
\[
\sup_{\theta\in[0,1]}t_0^2A_\theta(t_0)\le\Lambda,
\qquad t_0=0.01103.
\]
Equations (2.2) or (3.2) reduce this to bounds on \(t_0h_\theta(t_0)\) and, if needed, the localized negative-curvature defect \(t_0^2N_\theta(t_0)\).

In the subregion \(t\le z_\theta^*\), equation (2.2) applies directly. In the remaining thin strip \(t>z_\theta^*\), equation (3.2) quantifies exactly how much the negative curvature can worsen the bound.

## 6. Literature

The only external inequality used is the one-dimensional asymmetric Brascamp--Lieb covariance estimate of Carlen, Cordero-Erausquin and Lieb, *Asymmetric Covariance Estimates of Brascamp--Lieb Type and Related Inequalities for Log-concave Measures*, Ann. Inst. H. Poincaré Probab. Stat. 49 (2013), DOI: 10.1214/11-AIHP462. The model-specific identities (1.2), (2.1), and (3.1) are derived here from the Robin convolution and its conditional law.

No uniform numerical value for \(t h_\theta(t)\), \(\eta\), or \(N_\theta(t)\) is asserted in this note. The inequalities are exact; their model-specific constants remain to be derived analytically.
