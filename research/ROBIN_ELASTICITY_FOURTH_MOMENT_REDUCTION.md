# Fourth-moment reduction for the Robin increasing-elasticity certificate

## 1. Target and derivative order

For
\[
h_\theta=(\log F_\theta)',\qquad A_\theta=-h_\theta',
\]
the increasing-elasticity numerator is
\[
\mathcal K_\theta
=t(A_\theta')^2-tA_\theta A_\theta''-A_\theta A_\theta'
=t(h_\theta'')^2-th_\theta'h_\theta'''-h_\theta'h_\theta''.
\]
Therefore a direct CDF-based certificate needs \(F_\theta\) through its fourth time derivative. No fifth derivative is needed.

## 2. Exact conversion from raw CDF moments

Let \(J_k\) denote the common-scaled contour moment with centered multiplier \((st-u^2)^k\), \(k=0,\ldots,4\), and put
\[
m_k=\frac{J_k}{J_0}.
\]
The common positive contour scale cancels in these ratios. The cumulants are the first four cumulant polynomials:
\[
\begin{aligned}
\kappa_1&=m_1,\\
\kappa_2&=m_2-m_1^2,\\
\kappa_3&=m_3-3m_1m_2+2m_1^3,\\
\kappa_4&=m_4-4m_1m_3-3m_2^2
          +12m_1^2m_2-6m_1^4.
\end{aligned}
\]
The actual Laplace multiplier is \(st=u^2+(st-u^2)\). Adding \(u^2\) shifts only the first cumulant, so cumulants of orders two through four are unchanged. For \(h_\theta=(\log F_\theta)'\), these are the scaled derivatives
\[
\kappa_2=t^2h_\theta',\qquad
\kappa_3=t^3h_\theta'',\qquad
\kappa_4=t^4h_\theta'''.
\]
Substituting into
\(\mathcal K=t(h'')^2-th'h'''-h'h''\) gives
\[
\boxed{
D_\theta=\kappa_3^2-\kappa_2\kappa_4-\kappa_2\kappa_3,
\qquad
\mathcal K_\theta(t)=\frac{D_\theta}{t^5}.
}
\tag{2.1}
\]
Equivalently, when \(\kappa_2<0\),
\[
\boxed{
e_\theta'(t)=\frac{D_\theta}{t\kappa_2^2}.
}
\tag{2.2}
\]
This form avoids differentiating the quotient \(f_\theta/F_\theta\) repeatedly and preserves a common normalization of all five moments.

## 3. Fourth Gaussian moment in the CDF normalization

The target moments are CDF derivative moments, with the same contour normalization as `certify_first_edge_continuation.py`. In particular, the Gaussian factor has **power zero**; the centered multiplier is
\[
p^2-u^2=-y^2+2iuy,\qquad p=u+iy.
\]
Thus
\[
P_{0,k}(u)=\mathbb E\left[(-y^2+2iuy)^k\right],
\qquad y\sim\pi^{-1/2}e^{-y^2}dy.
\]
The exact polynomials through fourth order are
\[
\begin{aligned}
P_{0,0}(u)&=1,\\
P_{0,1}(u)&=-\frac12,\\
P_{0,2}(u)&=\frac34-2u^2,\\
P_{0,3}(u)&=9u^2-\frac{15}{8},\\
\boxed{P_{0,4}(u)}&\boxed{=12u^4-45u^2+\frac{105}{16}.}
\end{aligned}
\tag{3.1}
\]
These are the Gaussian terms that must be removed analytically before quadrature. The earlier power-two polynomial \(P_{2,4}\) belongs to a different contour normalization and is not used for the CDF certificate.

## 4. Corrected CDF quadrature-error budget

The existing CDF interpolation/first-edge certificate uses the third-centered-moment strip majorant
\[
2\cdot10^4\,20^8
\exp\left(\frac19+\frac1{25}\right)
\]
on the strip \(|\Im y|\le1/3\). For the compact saddle band \(u\le4\),
\[
|p^2-u^2|=|-y^2+2iuy|
\le |y|^2+8|y|
\le (20+|\Re y|)^2.
\]
Therefore the fourth centered CDF integrand is bounded by the same base majorant with two additional polynomial degrees:
\[
2\cdot10^4(20+|\Re y|)^{10}.
\]
For the \(1/32\) trapezoidal grid and cutoff \(8\), the degree-ten alias exponent is
\[
\max_{x\ge0}\left(-x^2+\frac{10}{20}x\right)=\frac1{16}.
\]
The resulting alias and omitted-tail bounds are
\[
E_{\rm alias}
=
\frac{4\cdot10^4\,20^{10}
\exp(1/9+1/16)}
{\exp(2\pi\cdot32/3)-1},
\]
\[
E_{\rm tail}
=
\frac{2\cdot10^4\,20^{10}
\exp(-64+4)}
{16-1/2}.
\]
An 80-digit Decimal evaluation gives
\[
E_{\rm alias}<3.812\times10^{-12},\qquad
E_{\rm tail}<1.157\times10^{-10},
\]
and hence
\[
\boxed{E_4<1.3\times10^{-10}.}
\tag{4.1}
\]
The corrected CDF Arb driver applies the outward radius \(1.3\times10^{-10}\) to each of \(J_0,\ldots,J_4\). This bound is for the compact region \(u\le4\); it does not cover the optical tail \(u>4\) or late-time region \(u<0.65\).

## 5. Exact leading-optical check

For
\[
F_{\theta,0}(t)=C_\theta t^{-1/2}e^{-\beta_\theta/t},
\]
the scaled leading CDF cumulants are
\[
\begin{aligned}
\kappa_{2,0}&=\frac12-2u^2,\\
\kappa_{3,0}&=6u^2-1,\\
\kappa_{4,0}&=3-24u^2.
\end{aligned}
\]
They give
\[
\boxed{D_{\theta,0}=u^2,\qquad
\mathcal K_{\theta,0}(t)=\frac{u^2}{t^5}
=\beta_\theta t^{-6}>0.}
\tag{5.1}
\]
This provides an exact unit test for the fourth-moment conversion. A fourth-order implementation should reproduce (5.1), up to its outward interval error, when all non-leading transfer corrections are set to zero.

## 6. Interval-cover design

For a parameter box \(\Theta\subset[0,1]\) and saddle box \(U\subset(0,\infty)\), define
\[
d_\Theta=d_X+\Theta\delta_\ell,\qquad
T(\Theta,U)=\left(\frac{d_\Theta}{2U}\right)^2.
\]
Evaluate the five moments \(J_0,\ldots,J_4\) over the same \((\Theta,U)\) box, add the common fourth-order quadrature radius to each moment, and form (2.1) using outward Arb operations. A box is accepted only if \(J_0>0\), \(\kappa_2<0\), and the lower endpoint of \(D_\Theta\) is strictly positive. Otherwise bisect the wider normalized coordinate and repeat.

The finite saddle bands should reuse the existing partition boundaries from the interpolation certificate; the optical \(u\to\infty\) tail and the \(u\to0\) late-time sector require separate analytic endpoint estimates. No sign conclusion is inferred from midpoint samples.

## 7. Fixed acceptance criteria and present status

The fourth-moment stage passes only if:

1. The exact Gaussian polynomial (3.1) is reproduced by an independent symbolic expansion.
2. The fourth-order strip and tail estimates are proved for the same transfer integrand, yielding a valid outward radius.
3. The leading-optical unit test reproduces (5.1).
4. Every finite \((\theta,u)\) box in the selected compact region has \(\underline{\mathcal K}>0\).
5. The optical and late-time tails are closed analytically, with no uncovered seams.

No fourth-order Arb run was performed in this environment: python-flint 0.9.0 is unavailable and package installation cannot reach the package index. The formulas and error budget above are a derivation/specification, not a completed interval certificate. Existing spectral roots and residues are unchanged and are not to be recomputed.


## 8. Reuse boundary with the existing base-score optical certificate

The repository also contains robin_score_optical_fourth_order_constants.py and its output. That calculation bounds fourth-order optical remainders for the base-score Hankel/Laguerre quantity \(P_X\) in the separate \(X\)-only shape certificate. It is not a certificate for the interpolation-family elasticity numerator \(\mathcal K_\theta\). Its transfer estimates may be consulted when deriving the \(u>4\) endpoint, but its numerical constants cannot be copied into the present \(\theta\)-dependent \(\mathcal K_\theta\) proof without a fresh derivation. This avoids treating two distinct fourth-order quantities as interchangeable.


## 4.4 Uniform leading-path margin on the optical tail

For the frozen interpolation geometry,
\[
d_\theta=\frac7{22}+\frac{2\theta}{11}\in\left[\frac7{22},\frac12\right],
\qquad
\beta_\theta=\frac{d_\theta^2}{4}
\in\left[\frac{49}{1936},\frac1{16}\right].
\]
Since \(t=\beta_\theta/u^2\), the optical tail \(u\ge4\) satisfies
\[
\frac{t}{\beta_\theta}\le\frac1{16},
\qquad
t\le\frac1{256}.
\]
The leading elasticity derivative can be written
\[
e_{\theta,0}'(t)
=\frac{4}{\beta_\theta(4-u^{-2})^2}.
\]
It follows that
\[
\boxed{e_{\theta,0}'(t)\ge4\qquad(u\ge4,\ 0\le\theta\le1).}
\tag{4.9}
\]
Likewise,
\[
\mathcal K_{\theta,0}(t)=\frac{u^{12}}{\beta_\theta^5}
\ge4^{12}16^5
=\boxed{2^{44}=17592186044416}.
\tag{4.10}
\]
Thus the optical leading path has a large uniform positive margin throughout the entire \(u\ge4\) tail.

A convenient relative perturbation estimate follows directly from (4.7). Put
\[
a=\ell_\theta'',\qquad b=\ell_\theta''',\qquad c=\ell_\theta''''.
\]
On \(u\ge4\), the leading derivatives obey
\[
|h_{\theta,0}'|\le\frac{2\beta_\theta}{t^3},\quad
0<h_{\theta,0}''\le\frac{6\beta_\theta}{t^4},\quad
|h_{\theta,0}'''|\le\frac{24\beta_\theta}{t^5}.
\]
Consequently,
\[
\boxed{
\frac{|\mathcal K_\theta-\mathcal K_{\theta,0}|}
{\mathcal K_{\theta,0}}
\le
30t^2|a|+14t^3|b|+2t^4|c|
+\frac{t^6}{\beta_\theta}|ab|
+\frac{t^7}{\beta_\theta}(b^2+|ac|).
}
\tag{4.11}
\]
Define dimensionless correction jets
\[
q_2=t^2|a|,\qquad q_3=t^3|b|,\qquad q_4=t^4|c|.
\]
Since \(t/\beta_\theta\le1/16\), (4.11) simplifies to
\[
\boxed{
\frac{|\mathcal K_\theta-\mathcal K_{\theta,0}|}
{\mathcal K_{\theta,0}}
\le
30q_2+14q_3+2q_4
+\frac1{16}(q_2q_3+q_3^2+q_2q_4).
}
\tag{4.12}
\]
Therefore the optical-tail proof has a concrete acceptance target: establish the right-hand side of (4.12) below one, uniformly in \(\theta\) and \(u\ge4\). This uses the exact large leading margin and requires only dimensionless bounds on the second through fourth derivatives of the logarithmic transfer correction. The base-score optical constants in the separate \(X\)-only certificate are not substituted for these interpolation-family bounds.


## 9. Correction: scaled cumulants and counterexamples to global positivity

The original fourth-moment driver used
\[
t\frac{\kappa_3^2-\kappa_2\kappa_4}{\kappa_2^2}
-\frac{\kappa_3}{\kappa_2}
\]
as \(e_\theta'(t)\). This is incorrect for the scaled cumulants generated by the centered multiplier \(st-u^2\). The correct formula is (2.2), with numerator \(D_\theta\) from (2.1). The driver has been patched to use this formula and to report a certified negative box.

An independent 60-digit \(\texttt{mpmath.iv}\) calculation, using the same CDF power-zero transfer factor and the archived outward raw-moment radius \(1.3\times10^{-10}\), gives
\[
\theta\in[0.999999,1],\qquad
u\in[0.799999,0.800001],
\]
with
\[
J_0>0,\quad \kappa_2<0,\quad
D_\theta\in[-2.109426,-0.982518]<0.
\]
Thus the global condition \(\mathcal K_\theta>0\) on the full compact band is false. The legacy formula is positive on this same box and would falsely accept it.

There is also a direct sign witness for the conditional-age primitive. At \(\theta=1\), \(t=0.14\), the bracket in
\[
H_{\theta,t}(x)=\frac{F_\theta(x)}{F_\theta(t)}
\left[(h_\theta(x)-h_\theta(t))^2+A_\theta(t)-A_\theta(x)\right]
\]
has outward intervals
\[
\begin{array}{c|c}
x& (h(x)-h(t))^2+A(t)-A(x)\\ \hline
0.02 &[3273.6816700,3273.6817037]\\
0.04 &[-869.0364948,-869.0364855]\\
0.12 &[5.53877517,5.53878042]
\end{array}
\]
and hence the sign sequence of \(H_{1,0.14}(x)\) is \(+,-,+\). The omitted common factor \(e^{ct}\) only adds a constant to \(h\), which cancels in \(h(x)-h(t)\), and multiplies \(F(x)/F(t)\) by a positive factor. This witness rules out an unrestricted global one-crossing statement for this auxiliary primitive.

The original unimodality theorem is not decided by these counterexamples. The exact remaining target is the weighted spectral integral
\[
\int_0^t\Pi_Z(t-x)H_{\theta,t}(x)\,dx,
\]
and its \(\theta\)-average. The sign-changing primitive must be treated by quantitative lobe weights; global monotonicity of \(e_\theta\) and a global one-crossing theorem for \(H_{\theta,t}\) are no longer valid proof targets.


## 10. Theorem-window correction: the fourth-moment positivity route is superseded

The corrected scaled-cumulant numerator \(D_\theta\) changes sign inside the theorem-relevant wedge. On the point grid \(\theta\in\{0,0.25,0.5,0.75,1\}\), \(t\in\{0.0231,0.024,0.025\}\), 12 of 15 interval boxes have \(D_\theta<0\). Thus the condition \(e_\theta'>0\) cannot be used as the uniform sufficient condition for the finite-time bridge.

A new two-sided elasticity lemma replaces it. If \(p\le e_\theta(s)\le q\) on \(0<s\le t\) and \(q<2(p-1)\), then the exact \(\Xi'\) bracket is negative. The fixed choice \(p=2.9,q=3.2\) gives margin \(6/19\). This requires only \(J_0,\ldots,J_3\), so the compact Arb target is now
\[
2.9<\kappa_3/(-\kappa_2)<3.2
\]
on \(\theta\in[0,1]\), \(0<t\le0.025\), \(u\le4\).

The new source is certify_elasticity_ratio_bounds.py; its input and provenance are archived separately. The continuous Arb cover has not yet been run. The optical tail requires complete-transfer bounds \(q_2<0.022\), \(q_3<0.013\). The fourth-moment driver remains useful for sign diagnostics, but its global-positive acceptance target is no longer the selected proof route.
