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

The global strict-convexity certificate for the fixed \(\kappa=4\) benchmark establishes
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
L'(r)\to-\infty\qquad(r\uparrow z_*),
\]
because \(\ell_Z(z_*-r)\to+\infty\), while the other three terms remain finite.

Since \(L''=-\mathcal D\), the function \(L'\) is strictly increasing on \((0,r_D)\) and strictly decreasing on \((r_D,z_*)\). It is positive on the first interval and tends to \(-\infty\) on the second. Hence there is exactly one
\[
\boxed{r_L\in(r_D,z_*):\quad L'(r_L)=0.}
\]
Thus \(L\) is strictly increasing on \((0,r_L)\) and strictly decreasing on \((r_L,z_*)\), with a unique interior maximum.

Furthermore,
\[
L(0)=0,\qquad L(r)>0\ (0<r\le r_L),\qquad
L(r)\to-\infty\ (r\uparrow z_*).
\]
Therefore there is exactly one nonzero zero
\[
\boxed{r_m\in(r_L,z_*):\quad L(r_m)=0.}
\]
Because \(\tanh\) is strictly increasing,
\[
\boxed{
m(r)>0\ (0<r<r_m),\qquad
m(r)<0\ (r_m<r<z_*).
}
\]
Also \(m\) has a unique maximum at \(r_L\). The unique sign reversal is from right-branch dominance to left-branch dominance.

The zero is equivalently characterized by
\[
\boxed{
\frac{F_X(a+r_m)}{F_X(a-r_m)}
=
\frac{f_Z(z_*+r_m)}{f_Z(z_*-r_m)}.
}
\]

## 4. Consequence for the aligned-time covariance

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
The unique root \(r_m\) now gives an exact two-piece partition of the common-branch asymmetry terms: \(m>0\) on \((0,r_m)\), and \(m<0\) on \((r_m,z_*)\). The one-branch tail has positive within-tail covariance because both radial profiles are increasing there.

This is a new structural reduction. It does not by itself determine the sign of the full covariance: the odd-profile factors and the between-region mean term still require quantitative bounds.

## 5. Relation to the original single-peakedness theorem

The aligned-time sign bias \(m(r)\) is an auxiliary conditional-branch quantity at the single time \(t_{\rm al}=a+z_*\). Its unique reversal is not the original time-dependent ratio \(r(t)\), whose positive interval and logarithmic curvature are separate objects. The result supplies a sharper decomposition for the aligned-time interpolation-score covariance and a possible anchor for the \(t>z_*\) Green-kernel route. The remaining global task is still to prove the required covariance/weighted-curvature inequality uniformly in time.

No spectrum was recomputed for this corollary; it uses the previously certified \(\mathcal D\) theorem, the one-zero theorem for \(C_Z\), and the unique-minimum theorem for \(\psi_X\).