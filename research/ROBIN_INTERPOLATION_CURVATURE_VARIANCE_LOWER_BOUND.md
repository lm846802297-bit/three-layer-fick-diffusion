# Quantitative lower bounds for the Robin Lévy spectral variance

## 1. Object

For
\[
\Pi_Z(r)=\int_{\rho_2}^{\infty}e^{-ur}m(u)\,du,
\qquad
m(u)=\sum_{j\ge2}\mathbf1_{[\rho_j,\sigma_j)}(u),
\]
let
\[
\nu_r(du)=\frac{e^{-ur}m(u)}{\Pi_Z(r)}du,
\qquad
V_\Pi(r)=\operatorname{Var}_{\nu_r}(U).
\]
The curvature-zero motion identity contains the positive correction
\[
\mathcal V_\theta
=\int_0^{z_\theta}I(r)V_\Pi(r)\,dr,
\qquad
I(r)=\int_0^r
\frac{f_\theta(z_\theta-x)}{f_\theta(z_\theta)}
\Pi_Z(x)
[q_\theta(z_\theta-x)-q_\theta(z_\theta)]\,dx.
\]
The purpose here is to obtain analytic lower bounds for \(V_\Pi\) without recomputing any spectral roots.

## 2. Two-band variance inequality

Let \(J_1=[a_1,b_1]\), \(J_2=[a_2,b_2]\) be disjoint intervals with \(b_1<a_2\), and suppose
\[
m(u)\ge1\quad\text{on }J_1\cup J_2.
\]
Define
\[
w_i(r)=\int_{J_i}e^{-ru}du
=\frac{e^{-ra_i}-e^{-rb_i}}r,
\qquad
T(r)=\Pi_Z(r).
\]
The probabilities of the two bands under \(\nu_r\) obey
\[
\nu_r(J_i)\ge\frac{w_i(r)}{T(r)}.
\]
For two independent copies \(U,V\sim\nu_r\),
\[
V_\Pi(r)=\frac12\mathbb E(U-V)^2.
\]
The cross-events \(U\in J_1,V\in J_2\) and \(U\in J_2,V\in J_1\) give
\[
\boxed{
V_\Pi(r)\ge
(a_2-b_1)^2
\frac{w_1(r)w_2(r)}{T(r)^2}.
}
\tag{2.1}
\]
This lower bound is exact in structure and uses only two certified spectral bands plus an upper bound on the full Lévy density \(T(r)\).

For the static-tie Robin benchmark, the interlacing data give
\[
\rho_2<\sigma_2<\rho_3<\sigma_3,
\]
so one may take
\[
J_1=[\rho_2,\sigma_2],\qquad
J_2=[\rho_3,\sigma_3],\qquad
d_{\rm gap}=\rho_3-\sigma_2>0.
\]
Then
\[
\boxed{
V_\Pi(r)\ge
d_{\rm gap}^2
\frac{
(e^{-\rho_2r}-e^{-\sigma_2r})
(e^{-\rho_3r}-e^{-\sigma_3r})
}{
r^2\Pi_Z(r)^2
}.
}
\tag{2.2}
\]
The formula is valid for every \(r>0\). It remains useful even though the overlap count \(m(u)\) oscillates: only the two selected bands are used for the lower bound.

## 3. A denominator bound from the Robin Weyl count

The exact counting function has
\[
m(u)=\frac{\delta_\ell}{\pi}\sqrt u+O(1),
\qquad \delta_\ell=\frac2{11}.
\]
An explicit global envelope follows immediately from the already certified right-half Prüfer cells
\[
(2j-1)\pi<k_{R_j}<2j\pi.
\]
If \(\rho_j=R_j-c\le u\), then \(k_{R_j}\le\sqrt{u+c}\), so
\[
(2j-1)\pi<\sqrt{u+c}.
\]
Since every active overlap interval must satisfy \(\rho_j\le u\),
\[
m(u)\le \#\{j\ge2:\rho_j\le u\}
\le\frac{\sqrt{u+c}}{2\pi}+\frac12
\le\frac{\sqrt u}{2\pi}
+\left(\frac12+\frac{\sqrt c}{2\pi}\right).
\]
Thus one may take the fully explicit constants
\[
\boxed{
a=\frac1{2\pi},\qquad
b=\frac12+\frac{\sqrt c}{2\pi},
}
\tag{3.0}
\]
where \(c=\lambda_2\) is already enclosed in the archived root certificate.

Then
\[
\begin{aligned}
\Pi_Z(r)
&\le\int_0^\infty e^{-ru}(a\sqrt u+b)\,du\\
&=a\Gamma(3/2)r^{-3/2}+br^{-1}.
\end{aligned}
\]
Substitution into (2.1) gives the explicit bound
\[
\boxed{
V_\Pi(r)\ge
\frac{d_{\rm gap}^2w_1(r)w_2(r)}
{[a\Gamma(3/2)r^{-3/2}+br^{-1}]^2}.
}
\tag{3.1}
\]
Thus the only additional spectral input required for a fully numerical bound is an explicit global upper envelope for the interval-overlap count. The asymptotic \(O(1)\) Weyl statement alone does not supply numerical \(a,b\); these constants must come from the monotone half-spectrum phase bounds.

## 4. Universal small-\(r\) variance asymptotic

The Weyl expansion
\[
m(u)=a_0\sqrt u+O(1),
\qquad a_0=\frac{\delta_\ell}{\pi},
\]
implies, for \(k=0,1,2\),
\[
M_k(r):=\int_0^\infty u^ke^{-ru}m(u)du
=a_0\Gamma(k+3/2)r^{-(k+3/2)}
+O(r^{-(k+1)}).
\]
Since
\[
V_\Pi(r)=\frac{M_2(r)}{M_0(r)}
-\left(\frac{M_1(r)}{M_0(r)}\right)^2,
\]
we obtain
\[
\begin{aligned}
V_\Pi(r)
&=\left[
\frac{\Gamma(7/2)}{\Gamma(3/2)}
-\left(\frac{\Gamma(5/2)}{\Gamma(3/2)}\right)^2
\right]r^{-2}
+O(r^{-3/2})\\
&=\boxed{\frac{3}{2r^2}+O(r^{-3/2})}.
\end{aligned}
\tag{4.1}
\]
In particular, there exists \(r_0>0\) such that
\[
\boxed{V_\Pi(r)\ge\frac{3}{4r^2},\qquad0<r\le r_0.}
\tag{4.2}
\]
The existence of \(r_0\) follows from the asymptotic expansion. An explicit value requires an explicit Weyl remainder constant.

## 5. Matching the variance singularity to the zero-history weight

Assume a simple curvature switch:
\[
C_\theta(z_\theta)=0,\qquad C_\theta'(z_\theta)<0,
\]
and \(C_\theta(s)>0\) for \(s<z_\theta\). Put
\[
A(x)=q_\theta(z_\theta-x)-q_\theta(z_\theta),
\quad
W(x)=\frac{f_\theta(z_\theta-x)}{f_\theta(z_\theta)}\Pi_Z(x).
\]
As \(x\downarrow0\),
\[
A(x)=-\frac12C_\theta'(z_\theta)x^2+O(x^3),
\]
\[
W(x)=\frac{\delta_\ell}{2\sqrt\pi}x^{-3/2}[1+o(1)].
\]
Therefore
\[
W(x)A(x)
=-\frac{\delta_\ell C_\theta'(z_\theta)}{4\sqrt\pi}
x^{1/2}[1+o(1)]
\]
and
\[
\boxed{
I(r)=
-\frac{\delta_\ell C_\theta'(z_\theta)}
{6\sqrt\pi}r^{3/2}[1+o(1)].
}
\tag{5.1}
\]
Combining (4.1) and (5.1),
\[
\boxed{
I(r)V_\Pi(r)
=
-\frac{\delta_\ell C_\theta'(z_\theta)}
{4\sqrt\pi}r^{-1/2}[1+o(1)].
}
\tag{5.2}
\]
Since \(C_\theta'(z_\theta)<0\), the coefficient is strictly positive. In particular, the variance-compensation integrand is locally integrable and has a definite positive singular profile at the lower endpoint.

Integrating,
\[
\boxed{
\int_0^\varepsilon I(r)V_\Pi(r)dr
=
-\frac{\delta_\ell C_\theta'(z_\theta)}
{2\sqrt\pi}\sqrt\varepsilon\,[1+o(1)].
}
\tag{5.3}
\]
This supplies a local positive contribution to the zero-motion formula. It does not alone dominate a potentially negative endpoint term; that comparison requires finite-\(r\) bounds.

## 6. Updated zero-motion inequality

Combining the exact identity from the preceding note with (2.2) or (3.1), a sufficient quantitative condition for \(z_\theta'>0\) is
\[
\boxed{
I(z_\theta)[q_\theta(z_\theta)+M_\Pi(z_\theta)]
+
\int_0^{z_\theta}
I(r)V_{\Pi,\mathrm{lower}}(r)\,dr>0,
}
\tag{6.1}
\]
where \(V_{\Pi,\mathrm{lower}}\) can be the two-band bound (2.2) or the Weyl-envelope bound (3.1) on its certified range.

This is now a finite one-dimensional integral inequality. Its inputs are:
- the already certified low Robin spectral intervals;
- a global or local Weyl counting envelope;
- the zero-history function \(I(r)\), which is determined by \(f_\theta\) and its score on \(0<s<z_\theta\).

## 7. Literature and status

The variance representation is the standard independent-copy identity. The model-specific contribution is the two-band lower bound using the Robin overlap-counting function and its Weyl asymptotic.

Established:
- the two-band variance lower bound (2.1)–(2.2);
- the Weyl-envelope consequence (3.1);
- the small-\(r\) variance asymptotic \(V_\Pi(r)\sim3/(2r^2)\);
- the matching \(I(r)\sim-\delta_\ell C_\theta'(z_\theta)r^{3/2}/(6\sqrt\pi)\);
- local integrability and the positive asymptotic (5.2).

Still open:
- explicit global constants \(a,b\) for the counting envelope;
- finite-\(r\) lower bound for \(I(r)\);
- verification of (6.1) uniformly over \(0<\theta\le1\);
- exclusion of tangential zero-pair creation and the final Green–Stein signed-area inequality.

No spectral roots were recomputed and no numerical scan was performed.
