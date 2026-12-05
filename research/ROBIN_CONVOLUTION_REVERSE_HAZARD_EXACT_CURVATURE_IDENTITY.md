# Exact convolution-curvature identity for the Robin reverse hazard

## 1. Setup

Let
\[
F_\theta=F_X*f_{Z_\theta},\qquad f_\theta=F_\theta',
\qquad h_\theta=\frac{f_\theta}{F_\theta},
\qquad A_\theta=-h_\theta'.
\]
For fixed \(t>0\), define the probability density
\[
\pi^-_{t,\theta}(du)
=\frac{F_X(u)f_{Z_\theta}(t-u)}{F_\theta(t)}
\,\mathbf1_{(0,t)}(u)\,du.
\]
Write
\[
h_X(u)=\frac{f_X(u)}{F_X(u)},\qquad
\ell_\theta(s)=(\log f_{Z_\theta}(s))'.
\]
Then
\[
\mathbb E_{\pi^-}h_X
=\frac{\int_0^t f_X(u)f_{Z_\theta}(t-u)\,du}{F_\theta(t)}
=h_\theta(t).
\]
Integration by parts in the convolution gives
\[
\mathbb E_{\pi^-}\ell_\theta(t-U)=h_\theta(t).
\]
The boundary terms vanish by the Robin optical endpoint behavior.

## 2. Reverse-hazard derivative as an exact covariance

Differentiate the conditional density:
\[
\partial_t\log\pi^-_{t,\theta}(u)
=\ell_\theta(t-u)-h_\theta(t).
\]
Consequently,
\[
\boxed{
h_\theta'(t)
=\operatorname{Cov}_{\pi^-_{t,\theta}}
\big(h_X(U),\ell_\theta(t-U)\big).
}
\]
Thus
\[
\boxed{
A_\theta(t)
=-\operatorname{Cov}_{\pi^-_{t,\theta}}
\big(h_X(U),\ell_\theta(t-U)\big).
}
\tag{2.1}
\]

This is already a useful structural reduction: the curvature of the reverse hazard of the convolution is exactly a covariance under one explicit conditional law.

## 3. The conditional-curvature identity

The logarithmic derivative of \(\pi^-\) with respect to \(u\) is
\[
\partial_u\log\pi^-_{t,\theta}(u)
=h_X(u)-\ell_\theta(t-u).
\]
Since \(h_X'=-A_X\), integration of
\(\partial_u(h_X\pi^-)\) over \((0,t)\) yields
\[
-\mathbb E_{\pi^-}A_X
+\mathbb E_{\pi^-}h_X^2
-\mathbb E_{\pi^-}[h_X\ell_\theta(t-U)]=0.
\]
Using \(\mathbb E_{\pi^-}h_X=h_\theta\), we obtain
\[
\mathbb E_{\pi^-}[h_X\ell_\theta]
=\mathbb E_{\pi^-}h_X^2-\mathbb E_{\pi^-}A_X.
\]
Substitution into (2.1) gives the exact identity
\[
\boxed{
A_\theta(t)
=\mathbb E_{\pi^-_{t,\theta}}A_X(U)
-\operatorname{Var}_{\pi^-_{t,\theta}}(h_X(U)).
}
\tag{3.1}
\]
Equivalently,
\[
\boxed{
A_\theta(t)
=h_\theta(t)^2
-\mathbb E_{\pi^-_{t,\theta}}
[h_X(U)\ell_\theta(t-U)].
}
\tag{3.2}
\]

The variance term is an exact subtraction. It is the key structural feature that a direct absolute estimate of the convolution derivatives loses.

## 4. Curvature-kernel representation

Let \(P^-_{t,\theta}\) be the CDF of \(\pi^-_{t,\theta}\), and define
\[
K^-_{t,\theta}(u,v)
=P^-_{t,\theta}(u\wedge v)
\left[1-P^-_{t,\theta}(u\vee v)\right].
\]
Hoeffding's covariance identity, together with
\[
h_X'(u)=-A_X(u),\qquad
\frac{d}{du}\ell_\theta(t-u)
=C_{Z_\theta}(t-u),
\quad C_{Z_\theta}=-(\log f_{Z_\theta})'',
\]
turns (2.1) into
\[
\boxed{
A_\theta(t)=
\int_0^t\!\!\int_0^t
K^-_{t,\theta}(u,v)
A_X(u)C_{Z_\theta}(t-v)\,du\,dv.
}
\tag{4.1}
\]
This formula keeps the signed Robin curvature \(C_{Z_\theta}\) intact.

## 5. What the identity proves, and what it does not

Equation (3.1) gives the immediate one-sided estimate
\[
A_\theta(t)\le
\mathbb E_{\pi^-_{t,\theta}}A_X(U).
\]
It does not by itself bound the right-hand side uniformly: \(A_X(u)\) has a singular optical behavior as \(u\downarrow0\), while the conditional density suppresses that endpoint. A proof must exploit this matched suppression or, preferably, retain the variance subtraction in (3.1).

The earlier candidate \(\Lambda=11\) is therefore not assumed here. The required statement remains
\[
\boxed{
\sup_{\theta\in[0,1]}
t_0^2 A_\theta(t_0)\le\Lambda,
\qquad t_0=0.01103,
}
\]
with a value of \(\Lambda\) chosen only after it has been derived from an analytic bound.

## 6. Literature connection and the useful distinction

The covariance representation is compatible with the one-dimensional asymmetric Brascamp--Lieb framework of Carlen, Cordero-Erausquin and Lieb (2013, DOI: 10.1214/11-AIHP462). That framework gives upper bounds on covariances for log-concave measures. Here the immediate target is an upper bound on
\(-\operatorname{Cov}(h_X,\ell_\theta)\), so the potential curvature
\[
V''(u)=A_X(u)+C_{Z_\theta}(t-u)
\]
must first be positive on the relevant support. Even when it is positive, the generic covariance bound must be sharpened enough to retain the cancellation in (3.1). No such uniform bound is claimed in this note.

## 7. Selected next analytic route

The next step is to derive a matched endpoint estimate for (3.1), not to bound
\(\mathbb E A_X\) and discard the variance.

A natural decomposition is
\[
(0,t)=(0,\varepsilon)\cup[\varepsilon,t].
\]
On \([\varepsilon,t]\), use monotonicity and explicit Robin curvature bounds for \(A_X\). On \((0,\varepsilon)\), combine the optical asymptotics
\[
F_X(u)\asymp u^\alpha e^{-\beta/u},
\qquad A_X(u)\asymp 2\beta u^{-3}
\]
with the conditional factor \(f_{Z_\theta}(t-u)\), keeping the common normalization \(F_\theta(t)\). The same split must be applied to the variance term so that the cancellation is preserved.

The desired output is an analytic inequality
\[
t_0^2\left(
\mathbb E_{\pi^-}A_X-\operatorname{Var}_{\pi^-}(h_X)
\right)\le\Lambda
\]
with explicit constants derived from the Robin transfer product. Once this is obtained, monotonicity
\[
\lambda_\theta'(t)=\frac{\lambda_\theta(t)}t(2-e_\theta(t))<0
\]
propagates it to all later times in the theorem window.

No new spectral roots, mode scans, or numerical bounds are introduced here.
