# Unique reversal theorem for the aligned-time Robin branch bias

## 1. Setup

Let \(a=u_\psi\) be the unique minimum of
\[
\psi_X(u)=\frac{f_X'(u)}{F_X(u)},
\]
let \(z_*\) be the unique zero of
\[
C_Z(s)=-(\log f_Z(s))'',
\]
and set \(t_{\rm al}=a+z_*\). At this aligned time define
\[
p_*(u)=\frac{F_X(u)f_Z(t_{\rm al}-u)}{F_T(t_{\rm al})},
\qquad 0<u<t_{\rm al},
\]
\[
L(r)=\log\frac{p_*(a+r)}{p_*(a-r)},\qquad
m(r)=\tanh\frac{L(r)}2,\qquad 0\le r<z_*.
\]
The exact branch-odds identity is
\[
L(r)=\log\frac{F_X(a+r)}{F_X(a-r)}
+\log\frac{f_Z(z_*-r)}{f_Z(z_*+r)}.
\]

## 2. Curvature identity

Differentiating the branch odds twice gives
\[
L''(r)=h_X'(a+r)-h_X'(a-r)
-C_Z(z_*-r)+C_Z(z_*+r).
\]
Since
\[
h_X'(a+r)-h_X'(a-r)=\int_{a-r}^{a+r}h_X''(u)\,du,
\]
the curvature-competition function
\[
\mathcal D(r)=C_Z(z_*-r)-C_Z(z_*+r)
-\int_{a-r}^{a+r}h_X''(u)\,du
\]
satisfies the exact identity
\[
\boxed{L''(r)=-\mathcal D(r).}
\]

## 3. Unique maximum and unique nonzero zero

The corrected global strict-convexity certificate for the fixed \(\kappa=4\) benchmark establishes
\[
\mathcal D(0)=0,\quad \mathcal D'(0)<0,\quad
\mathcal D''(r)>0\ (0<r<z_*),\quad
\mathcal D(r)\to+\infty\ (r\uparrow z_*).
\]
Consequently there is a unique \(r_D\in(0,z_*)\) with
\[
\mathcal D(r)<0\ (0<r<r_D),\qquad
\mathcal D(r)>0\ (r_D<r<z_*).
\]
The exact derivative of the log branch odds is
\[
L'(r)=h_X(a+r)+h_X(a-r)
-\ell_Z(z_*-r)-\ell_Z(z_*+r),
\qquad \ell_Z=(\log f_Z)'.
\]
At the origin,
\[
L'(0)=2[h_X(a)-\ell_Z(z_*)]>0,
\]
because \(h_X(a)>0\) and \(\ell_Z(z_*)<0\). At the optical endpoint,
\[
L'(r)\to-\infty\qquad(r\uparrow z_*).
\]
Since \(L''=-\mathcal D\), \(L'\) is strictly increasing on \((0,r_D)\) and strictly decreasing on \((r_D,z_*)\). It is positive on the first interval and tends to \(-\infty\) on the second. Hence there is exactly one
\[
\boxed{r_L\in(r_D,z_*):\quad L'(r_L)=0.}
\]
Thus \(L\) has a unique interior maximum.

Furthermore \(L(0)=0\), \(L(r)>0\) for \(0<r\le r_L\), and \(L(r)\to-\infty\) as \(r\uparrow z_*\). Therefore there is exactly one nonzero zero \(r_m\in(r_L,z_*)\).

## 4. Interval isolation of the sign reversal

Define
\[
G(r)=
\log\frac{F_X(a+r)}{F_X(a-r)}
+\log\frac{f_Z(z_*-r)}{f_Z(z_*+r)}.
\]
Then \(G=L\) and \(m(r)=\tanh(G(r)/2)\). Outward interval bisection using the full root/residue intervals and analytic Gaussian tails gives
\[
\boxed{
\begin{aligned}
r_m\in(&0.0102512769475528722366852729663833088125102221965789794921875,\\
&0.01025127694755287223703221766157867023139260709285736083984375).
\end{aligned}
}
\]
The interval width is \(3.4694469519536142\times10^{-22}\). At the lower endpoint \(G>0\); at the upper endpoint \(G<0\). The direct product difference
\[
F_X(a+r)f_Z(z_*-r)-F_X(a-r)f_Z(z_*+r)
\]
has the same strict endpoint signs.

Since \(\tanh\) is strictly increasing,
\[
\boxed{
m(r)>0\ (0<r<r_m),\qquad
m(r)<0\ (r_m<r<z_*).
}
\]
Thus the right branch dominates before \(r_m\), and the left branch dominates after \(r_m\).

## 5. Consequence for the aligned-time covariance

At \(t_{\rm al}\), fold \(U\sim p_*\) around \(a\), and write \(R=|U-a|\), \(S=\operatorname{sgn}(U-a)\). On \(0<R<z_*\), define the even/odd parts \(\phi_e,\phi_o,\chi_e,\chi_o\) of
\[
\phi(u)=\psi_X(u)-\psi_X(a),\qquad
\chi(u)=\ell_Z(t_{\rm al}-u)-\ell_Z(z_*).
\]
Then
\[
\psi_T'(t_{\rm al})
=
\operatorname{Cov}_q(\phi_e+m\phi_o,\chi_e+m\chi_o)
+\mathbb E_q[(1-m^2)\phi_o\chi_o],
\]
with the one-branch tail \(z_*<R<a\) added separately. The even-profile baseline is strictly positive because
\[
\phi_e'(r)=\tfrac12[\psi_X'(a+r)-\psi_X'(a-r)]>0,
\]
\[
\chi_e'(r)=\tfrac12[C_Z(z_*-r)-C_Z(z_*+r)]>0.
\]
The certified \(r_m\) partitions the common-branch asymmetry terms into a right-branch-dominant interval and a left-branch-dominant interval.

This structural result does not yet determine the sign of the full covariance: the odd-profile factors and the between-region mean term still require a quantitative bound.

## 6. Relation to the original single-peakedness theorem

The aligned-time sign bias \(m(r)\) is an auxiliary conditional-branch quantity at the single time \(t_{\rm al}=a+z_*\). It is distinct from the original time-dependent ratio \(r(t)\). The result supplies a quantitative partition for the aligned-time interpolation-score covariance; the remaining task is to prove the covariance inequality and then connect it to the full-time single-peakedness theorem.
