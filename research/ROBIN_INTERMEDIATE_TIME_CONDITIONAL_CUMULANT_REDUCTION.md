# Intermediate-time conditional-cumulant reduction for the Robin Schwarzian condition

## 1. Exact interpolation identities

For \(0<\theta\le1\), let
\[
\pi^0_{t,\theta}(du)
=\frac{f_X(u)f_{Z_\theta}(t-u)}{f_\theta(t)}\,du,
\qquad 0<u<t,
\]
and write \(q_X=(\log f_X)'\), \(q_\theta=(\log f_\theta)'\). The convolution score identities are
\[
q_\theta=\mathbb E_{\pi^0}q_X,
\]
\[
q_\theta'=\mathbb E_{\pi^0}q_X'
+\operatorname{Var}_{\pi^0}(q_X),
\tag{1.1}
\]
\[
q_\theta''=\mathbb E_{\pi^0}q_X''
+3\operatorname{Cov}_{\pi^0}(q_X,q_X')
+\kappa_{3,\pi^0}(q_X).
\tag{1.2}
\]
These are exact; the issue is the sign of the third-cumulant correction.

## 2. A rigorous sign for the covariance term on the decreasing-score interval

Suppose that on \((0,T_0]\),
\[
q_X'(u)<0,\qquad q_X''(u)>0.
\tag{2.1}
\]
Here \(q_X\) is decreasing but \(q_X'\) is increasing. They are oppositely monotone. For any probability law \(\mu\) on \((0,t)\), \(t\le T_0\), the independent-copy identity gives
\[
\operatorname{Cov}_\mu(q_X(U),q_X'(U))
=\frac12\mathbb E[
(q_X(U)-q_X(V))(q_X'(U)-q_X'(V))]
\le0.
\tag{2.2}
\]
The inequality is strict for a non-degenerate law when both monotonicities are strict.

Applying this to \(\pi^0_{t,\theta}\), equation (1.2) gives the upper reduction
\[
\boxed{
q_\theta''(t)\le
\mathbb E_{\pi^0_{t,\theta}}q_X''(U)
+\kappa_{3,\pi^0_{t,\theta}}(q_X(U)),
\qquad 0<t\le T_0.
}
\tag{2.3}
\]
Thus the covariance term is adverse for a lower bound on \(q_\theta''\). Its magnitude must be retained or bounded from below; the favorable base curvature and the conditional third cumulant must overcome this negative covariance.

The sign of this third cumulant is not determined by monotonicity and convexity alone. It must be bounded quantitatively for the actual Robin conditional law.

## 3. Insert the reduction into the Schwarzian functional

Set
\[
r_\theta=h_\theta-q_\theta,\qquad
\mathcal R_\theta=
3\left(q_\theta'+\frac{2h_\theta r_\theta}{3}\right)^2
+r_\theta^2\left(q_\theta^2-\frac43h_\theta^2\right)
+2r_\theta q_\theta''.
\]
The negative-Schwarzian condition is \(\mathcal R_\theta>0\), since
\[
\mathfrak S_\theta/h_\theta^2=\mathcal R_\theta.
\]
On \(0<t\le T_0\), (2.3) gives the sufficient condition
\[
\boxed{
3\left(q_\theta'+\frac{2h_\theta r_\theta}{3}\right)^2
+r_\theta^2\left(q_\theta^2-\frac43h_\theta^2\right)
+2r_\theta\left[
\mathbb E_{\pi^0}q_X''+
\kappa_{3,\pi^0}(q_X)
\right]>0.
}
\tag{3.1}
\]
This keeps the positive covariance contribution rather than bounding it in absolute value.

A convenient scalar acceptance condition, when the bracket in the middle term is negative, is
\[
\kappa_{3,\pi^0}(q_X)>
-\mathbb E_{\pi^0}q_X''
-\frac{1}{2r_\theta}
\left[
3\left(q_\theta'+\frac{2h_\theta r_\theta}{3}\right)^2
+r_\theta^2\left(q_\theta^2-\frac43h_\theta^2\right)
\right].
\tag{3.2}
\]
The right-hand side is explicit in the same conditional law. No global sign is assumed for the third cumulant.

## 4. What this does and does not cover

The base-density certificate establishes \(q_X''>0\) on \([0.0015,0.0231]\), and the middle/late score certificates establish the relevant sign pattern for \(q_X'\) from \(0.0015\) onward. The short-time differentiated reflection estimate for \(q_X''\) is recorded as an analytic derivation, but its third-derivative reflected-tail constants still lack a separate outward-rounded checker. Therefore this reduction is immediately rigorous on any subinterval where (2.1) has independently certified full coverage; it should not be silently extended to \(0<u<0.0015\).

The main theorem already has \(\Delta(t)>0\) for \(0<t\le z_*<0.01103\), and uniform late-time positivity for sufficiently large \(t\). This Schwarzian route is intended for the remaining finite-time interval above \(z_*\). The present note does not claim \(\mathfrak S_\theta>0\) for \(\theta>0\).

## 5. Next proof target

The next quantitative task is to enclose the covariance and third cumulant jointly, together with the positive mean curvature term
\[
\kappa_{3,\pi^0_{t,\theta}}(q_X)
=\mathbb E[(q_X-\mathbb E q_X)^3]
\]
together with \(\mathbb E q_X''\), retaining their common conditional measure. Use the same X-\(Z_\theta\) convolution partition for the first three raw moments of \(q_X\), and use centered-moment evaluation to avoid cancellation:
\[
\kappa_3
=\mathbb E[q_X^3]
-3\mathbb E[q_X]\mathbb E[q_X^2]
+2(\mathbb E[q_X])^3.
\]
The acceptance test is (3.1) uniformly on a compact \((t,\theta)\)-rectangle. The covariance is nonpositive on the decreasing-score/convex-score interval, so it must be included with its correct sign rather than discarded.
