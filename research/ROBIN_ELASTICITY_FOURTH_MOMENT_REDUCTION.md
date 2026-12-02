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

Let \(J_k\) denote the common-scaled contour moment representing \(F_\theta^{(k)}(t)\), \(k=0,\ldots,4\), and put
\[
m_k=\frac{J_k}{J_0}.
\]
The common positive contour scale cancels in these ratios. The logarithmic derivatives are the first four cumulant polynomials:
\[
\begin{aligned}
\kappa_1&=m_1,\\
\kappa_2&=m_2-m_1^2,\\
\kappa_3&=m_3-3m_1m_2+2m_1^3,\\
\kappa_4&=m_4-4m_1m_3-3m_2^2
          +12m_1^2m_2-6m_1^4.
\end{aligned}
\]
They satisfy
\[
h_\theta=\kappa_1,\quad h_\theta'=\kappa_2,\quad
h_\theta''=\kappa_3,\quad h_\theta'''=\kappa_4.
\]
Hence the exact interval target is
\[
\boxed{
\mathcal K_\theta(t)
=t(\kappa_3^2-\kappa_2\kappa_4)-\kappa_2\kappa_3>0.
}
\tag{2.1}
\]
This form avoids differentiating the quotient \(f_\theta/F_\theta\) repeatedly and preserves a common normalization of all five moments.

## 3. Fourth Gaussian moment removed analytically

The current transfer-matrix quadrature uses \(p=u+iy\), with
\[
p^2-u^2=-y^2+2iuy.
\]
The analytic Gaussian contribution to the fourth moment is obtained by averaging
\[
\left(\frac pu\right)^2(p^2-u^2)^4
\]
against \(e^{-y^2}/\sqrt\pi\). Direct expansion gives
\[
\boxed{
P_{2,4}(u)
=12u^4-195u^2+\frac{4305}{16}
-\frac{945}{32u^2}.
}
\tag{3.1}
\]
For reference, the preceding polynomials are
\[
\begin{aligned}
P_{2,0}(u)&=1-\frac1{2u^2},\\
P_{2,1}(u)&=-\frac52+\frac3{4u^2},\\
P_{2,2}(u)&=-2u^2+\frac{39}{4}-\frac{15}{8u^2},\\
P_{2,3}(u)&=21u^2-\frac{375}{8}+\frac{105}{16u^2}.
\end{aligned}
\]
Thus the existing Gaussian polynomial generator can produce the new \(k=4\) term without any new special-function machinery. The moment accumulator must be extended from \(J_0,\ldots,J_3\) to \(J_0,\ldots,J_4\), and its centered-multiplier loop from four to five iterations.

## 4. Quadrature-error budget for the fourth moment

The existing trapezoidal/strip argument bounds the order-three normalized non-Gaussian integrand by
\[
10^4(12+|\Re y|)^9
\]
on the analytic strip \(|\Im y|\le1/3\). On the finite saddle bands \(u\le4\),
\[
|p^2-u^2|=|-y^2+2iuy|
\le |y|^2+8|y|
\le (12+|\Re y|)^2
\]
(the strip width is included in the slack). Thus the fourth centered multiplier adds at most two polynomial degrees; the corresponding target bound is
\[
10^4(12+|\Re y|)^{11}.
\]
Using a separate fourth-moment grid with step \(1/28\), cutoff \(8\), and the same strip width, the alias majorant must use the fourth-order maximum \(121/576\) (rather than the third-order value \(9/64\)). The alias and omitted-tail majorants are
\[
E_{\rm alias}
=
\frac{4\cdot10^4\,12^{11}
\exp(1/9+121/576)}
{\exp(2\pi\cdot28/3)-1},
\]
\[
E_{\rm tail}
=
\frac{2\cdot10^4\,12^{11}
\exp(-64+22/3)}
{16-11/12}.
\]
Direct evaluation gives
\[
E_{\rm alias}<1.394\times10^{-9},\qquad
E_{\rm tail}<2.419\times10^{-10},
\]
so
\[
\boxed{E_4<1.7\times10^{-9}.}
\tag{4.1}
\]
This is an outward-error budget for the finite saddle bands \(u\le4\), derived by multiplying the existing order-three strip majorant by the explicit bound above. It does not cover the optical tail \(u>4\), which needs a separately differentiated endpoint estimate. The old \(10^{-6}\) error radius and \(1/24\) grid are not reused for \(J_4\). The fourth-order driver applies the outward radius \(1.7\times10^{-9}\) to each moment.

The fourth-moment implementation should use its own nodes and error radius; changing the shared interpolation constants would invalidate the already archived output and require all dependent certificates to be rerun.

## 5. Exact leading-optical check

For
\[
F_{\theta,0}(t)=C_\theta t^{-1/2}e^{-\beta_\theta/t},
\]
the log-derivative cumulants are
\[
\begin{aligned}
\kappa_{1,0}&=\beta_\theta t^{-2}-(2t)^{-1},\\
\kappa_{2,0}&=-2\beta_\theta t^{-3}+(2t^2)^{-1},\\
\kappa_{3,0}&=6\beta_\theta t^{-4}-t^{-3},\\
\kappa_{4,0}&=-24\beta_\theta t^{-5}+3t^{-4}.
\end{aligned}
\]
Substitution into (2.1) gives
\[
\boxed{\mathcal K_{\theta,0}(t)=\beta_\theta t^{-6}>0.}
\tag{5.1}
\]
This provides an exact unit test for the fourth-moment conversion. A fourth-order implementation should reproduce (5.1), up to its outward interval error, when all non-leading transfer corrections are set to zero.

## 6. Interval-cover design

For a parameter box \(\Theta\subset[0,1]\) and saddle box \(U\subset(0,\infty)\), define
\[
d_\Theta=d_X+\Theta\delta_\ell,\qquad
T(\Theta,U)=\left(\frac{d_\Theta}{2U}\right)^2.
\]
Evaluate the five moments \(J_0,\ldots,J_4\) over the same \((\Theta,U)\) box, add the common fourth-order quadrature radius to each moment, and form (2.1) using outward Arb operations. A box is accepted only if \(J_0>0\) and the lower endpoint of \(\mathcal K_\Theta(T)\) is strictly positive. Otherwise bisect the wider normalized coordinate and repeat.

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
