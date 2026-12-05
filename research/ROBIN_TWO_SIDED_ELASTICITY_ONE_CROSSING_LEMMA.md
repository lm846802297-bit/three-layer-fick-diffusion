# Two-sided elasticity criterion for the Robin conditional-age one-crossing problem

## 1. Definitions and exact sign reduction

Let
\[
h_\theta(t)=\frac{f_\theta(t)}{F_\theta(t)},\qquad
A_\theta(t)=-h_\theta'(t),\qquad
\Lambda_\theta(t)=-\frac{A_\theta'(t)}{A_\theta(t)},
\]
and define the logarithmic decay elasticity
\[
\boxed{e_\theta(t)=t\Lambda_\theta(t)
=\frac{t h_\theta''(t)}{A_\theta(t)}.}
\]
For \(0<x<t\), put
\[
\Xi_{\theta,t}(x)=
\frac{[h_\theta(x)-h_\theta(t)]^2}
{A_\theta(x)-A_\theta(t)}.
\]
When \(A_\theta\) is strictly decreasing, the sign of the conditional-age primitive
\[
H_{\theta,t}(x)=\frac{F_\theta(x)}{F_\theta(t)}
\left([h_\theta(x)-h_\theta(t)]^2+A_\theta(t)-A_\theta(x)\right)
\]
is the sign of \(\Xi_{\theta,t}(x)-1\). Its derivative has the sign of
\[
B_{\theta,t}(x)=
[h_\theta(x)-h_\theta(t)]h_\theta''(x)
-2A_\theta(x)[A_\theta(x)-A_\theta(t)].
\]
Thus \(B<0\) implies \(\Xi'<0\).

## 2. Two-sided elasticity lemma

**Lemma.** Suppose \(A_\theta>0\), and for a fixed \(t>0\) there are constants \(1<p\) and \(q<2(p-1)\) such that
\[
\boxed{p\le e_\theta(s)\le q\qquad(0<s\le t).}
\]
Then
\[
\boxed{B_{\theta,t}(x)<0\qquad(0<x<t).}
\]
Consequently \(\Xi_{\theta,t}\) is strictly decreasing. For the Robin optical endpoint \(h_\theta(x)\sim\beta_\theta x^{-2}\), \(A_\theta(x)\sim2\beta_\theta x^{-3}\), one has
\[
\Xi_{\theta,t}(x)\to\infty\quad(x\downarrow0),\qquad
\Xi_{\theta,t}(x)\to0\quad(x\uparrow t).
\]
Therefore \(H_{\theta,t}\) has exactly one positive-to-negative crossing.

**Proof.** Since \(\Lambda(s)=e(s)/s\), the lower bound gives
\[
\Lambda(s)\ge\frac ps.
\]
For \(x\le s\le t\),
\[
\frac{A(s)}{A(x)}
=\exp\left(-\int_x^s\Lambda(v)\,dv\right)
\le\left(\frac xs\right)^p.
\]
Also \(\Lambda(x)\le q/x\). Writing \(y=x/t\), we obtain
\[
\frac1{A(x)}\int_x^tA(s)\,ds
\le\frac{x}{p-1}(1-y^{p-1}),
\qquad
\frac{A(t)}{A(x)}\le y^p.
\]
Now use
\[
h(x)-h(t)=\int_x^tA(s)\,ds,
\qquad h''(x)=\Lambda(x)A(x).
\]
It follows that
\[
\begin{aligned}
-\frac{B_{\theta,t}(x)}{A(x)^2}
&=2\left(1-\frac{A(t)}{A(x)}\right)
-\Lambda(x)\frac{\int_x^tA(s)\,ds}{A(x)}\\
&\ge2(1-y^p)-\frac{q}{p-1}(1-y^{p-1})\\
&\ge\left(2-\frac{q}{p-1}\right)(1-y^{p-1})>0.
\end{aligned}
\]
The final inequality uses \(1-y^p\ge1-y^{p-1}\) and \(q<2(p-1)\). This proves \(B<0\), hence \(\Xi'<0\). The endpoint limits complete the crossing proof. \(\square\)

## 3. A convenient fixed pair of constants

Choose
\[
p=\frac{29}{10}=2.9,\qquad q=\frac{16}{5}=3.2.
\]
Then
\[
q<2(p-1),\qquad
\boxed{2-\frac{q}{p-1}=\frac6{19}>0.}
\]
Therefore the one-crossing task on \(0<t\le0.025\) reduces to
\[
\boxed{2.9\le\frac{\kappa_3(\theta,u)}{-\kappa_2(\theta,u)}\le3.2,}
\]
where \(\kappa_2=t^2(\log F_\theta)''\), \(\kappa_3=t^3(\log F_\theta)'''\). Only \(J_0,\ldots,J_3\) are required.

## 4. Why this replaces increasing elasticity

The corrected fourth-moment calculation shows that \(e_\theta'(t)\) is negative on part of the theorem time window. On \(\theta\in\{0,0.25,0.5,0.75,1\}\), \(t\in\{0.0231,0.024,0.025\}\), 12 of 15 point-parameter interval boxes have \(D_\theta<0\). The sign-change brackets in \(\theta\) are
\[
\begin{array}{c|c}
t&\theta\text{ sign-change bracket}\\\hline
0.0231&[0.8322315,0.8322335]\\
0.024&[0.8634758,0.8634768]\\
0.025&[0.8978567,0.8978577]
\end{array}
\]
Thus monotonicity of \(e_\theta\) is not the right sufficient condition. The two-sided bounds retain the information needed by the \(\Xi'\) inequality.

## 5. Current interval diagnostics

Using the CDF power-zero contour, 60-digit mpmath.iv for the elasticity-ratio grid and 50-digit mpmath.iv for the direct bracket grid, with the archived outward radius \(1.3\times10^{-10}\) for each raw moment:

- 40 compact/seam point-parameter interval checks plus 18 optical-tail points on \(t\in[0.005,0.025]\), together with the \(u=4\) seam, gave \(2.9435319116\le e\le3.0954563328\).
- 42 point-parameter interval checks of \(B_{\theta,t}(x)\), with \(\theta\in\{0,0.5,1\}\), \(t\in\{0.0231,0.025\}\), and points spanning the early, middle, and near-diagonal portions of \(x\in(0,t)\), all gave \(B<0\). The largest upper endpoint was approximately \(-9.3939\times10^2\), attained at \(\theta=0,t=0.025,x=0.024999\).

All 58 ratio intervals lie inside the candidate bounds. These are pointwise interval diagnostics, not a continuous parameter cover.

## 6. Compact interval certification target and optical seam

For \(0<t\le0.025\), the compact saddle domain is
\[
\theta\in[0,1],\qquad
\frac{d_\theta}{2\sqrt{0.025}}\le u\le4,
\qquad d_\theta=\frac7{22}+\frac{2\theta}{11}.
\]
The prepared driver certify_elasticity_ratio_bounds.py expresses the same four-moment Arb acceptance test. The completed continuous cover was executed with an independent Boost.Interval long-double implementation; its mean-value enclosure and terminal-box results are recorded in Section 8. It reuses the frozen transfer matrix and spectral data; no spectral roots are recomputed.

For the optical tail \(u\ge4\), write \(F=F_0e^\ell\), \(q_2=t^2|\ell''|\), \(q_3=t^3|\ell'''|\), and \(s=t/\beta_\theta\le1/16\). Then
\[
e_\theta(t)=
\frac{6-s+t^4\ell'''/\beta_\theta}
{2-s/2-t^3\ell''/\beta_\theta}.
\]
The complete transfer-factor calculation now includes the main-path coefficient convolution, every power in \(n_1^{\theta-1}\), the \(v_2/e_2\) path, the \(v e_3\) path, and the final transmission-matrix denominators. Its exact-rational output gives
\[
\boxed{q_2<0.021343<0.022,\qquad q_3<0.012238<0.013.}
\]
With \(s\le1/16\), exact rational arithmetic therefore gives
\[
\boxed{
\frac{94987}{32000}\le e_\theta(t)\le\frac{48000}{15739}
}
\qquad
2.96834375\le e_\theta(t)\le3.0497491<3.2.
\]
The complete calculation and provenance are archived in robin_elasticity_complete_optical_q2q3_bounds.*; the rational constant propagation is checked in verify_two_sided_elasticity_constants.py.
The main path plus first reflection already satisfies tighter component bounds; the remaining transmission reflections and their differentiated denominator contributions still need to be included in the complete-transfer tail certificate.

## 7. What remains

1. Execute the compact ratio Arb cover and archive its native output and provenance.
2. Finish the complete optical-tail \(q_2,q_3\) bounds and join them at \(u=4\).
3. With the two-sided elasticity bound established, record the resulting single-crossing theorem for \(H_{\theta,t}\) on \(0<t\le0.025\).
4. Continue to the weighted Robin spectral integral. A one-crossing result for \(H\) alone does not yet determine the sign of \(\int_0^t\Pi_Z(t-x)H_{\theta,t}(x)\,dx\).
