# Robin aligned-score covariance: exact distance/sign decomposition

## 1. Setup at the aligned time

Let \(a=u_\psi\), \(t_*=a+z_*\), and \(U\) have density
\[
p_*(u)=\frac{F_X(u)f_Z(t_*-u)}{F_T(t_*)},\qquad 0<u<t_*.
\]
Define the centered U-shaped score profiles
\[
\phi(u)=\psi_X(u)-\psi_X(a),\qquad
\chi(u)=\ell_Z(t_*-u)-\ell_Z(z_*).
\]
The target is
\[
\psi_T'(t_*)=\operatorname{Cov}_{p_*}(\phi(U),\chi(U)).
\]
Both profiles have their unique minimum zero at \(u=a\).

## 2. Fold the interval around the common minimum

Set
\[
R=|U-a|,\qquad S=\operatorname{sgn}(U-a)\in\{-1,+1\}.
\]
For radii at which both branches exist, define
\[
\phi_\pm(r)=\phi(a\pm r),\qquad
\chi_\pm(r)=\chi(a\pm r),
\]
and their even/odd parts
\[
\phi_e(r)=\frac{\phi_+(r)+\phi_-(r)}2,\qquad
\phi_o(r)=\frac{\phi_+(r)-\phi_-(r)}2,
\]
\[
\chi_e(r)=\frac{\chi_+(r)+\chi_-(r)}2,\qquad
\chi_o(r)=\frac{\chi_+(r)-\chi_-(r)}2.
\]
Let \(q(r)\) be the density of \(R\), and
\[
m(r)=\mathbb E[S\mid R=r]
=\frac{p_*(a+r)-p_*(a-r)}
{p_*(a+r)+p_*(a-r)}.
\]
Then
\[
\mathbb E[\phi(U)\mid R=r]=\phi_e(r)+m(r)\phi_o(r),
\]
\[
\mathbb E[\chi(U)\mid R=r]=\chi_e(r)+m(r)\chi_o(r),
\]
and
\[
\operatorname{Cov}(\phi(U),\chi(U)\mid R=r)
=(1-m(r)^2)\phi_o(r)\chi_o(r).
\]
The law of total covariance therefore gives the exact decomposition
\[
\boxed{
\begin{aligned}
\psi_T'(t_*)={}&
\operatorname{Cov}_{q}\bigl(
\phi_e+m\phi_o,\,
\chi_e+m\chi_o
\bigr)\\
&+\mathbb E_q\bigl[(1-m^2)\phi_o\chi_o\bigr].
\end{aligned}
}
\tag{2.1}
\]
This separates:
- covariance of the two conditional radial means;
- a purely left/right asymmetry correction.

It is exact and does not assume symmetry of \(p_*\) or of either score.

The even/odd formulas and (2.1) apply on the common two-branch interval \(0<r<z_*\). For \(z_*<r<a\), only the left branch \(U=a-r\) remains; this one-branch tail must be added separately, as done in §11.

## 3. The Robin conditional sign bias

The density ratio of the two branches is
\[
\frac{p_*(a+r)}{p_*(a-r)}
=\frac{F_X(a+r)}{F_X(a-r)}
\frac{f_Z(z_*-r)}{f_Z(z_*+r)}.
\]
Hence
\[
\boxed{
m(r)=\tanh\!\left[
\frac12\int_{a-r}^{a+r}
\{h_X(u)-\ell_Z(t_*-u)\}\,du
\right].
}
\tag{3.1}
\]
In particular,
\[
m(0)=0,\qquad
m'(0)=h_X(a)-\ell_Z(z_*)>0,
\]
because \(h_X(a)>0\) and the score at its minimum satisfies
\(\ell_Z(z_*)<-\rho_2<0\).

Differentiating the log branch ratio gives
\[
\boxed{
m'(r)=\frac{1-m(r)^2}{2}
\left[
s_*(a+r)+s_*(a-r)
\right],
\qquad
s_*(u)=h_X(u)-\ell_Z(t_*-u).
}
\tag{3.2}
\]
Thus monotonicity of the conditional sign bias is reduced to the scalar Robin inequality
\[
s_*(a+r)+s_*(a-r)>0.
\tag{3.3}
\]
The value at \(r=0\) is strictly positive, but (3.3) over the full radius range has not been established.

## 4. Local expansion at the aligned minimum

Since both scores are stationary at \(a\),
\[
\phi_\pm(r)
=\frac12\psi_X''(a)r^2
\pm\frac16\psi_X'''(a)r^3+O(r^4),
\]
\[
\chi_\pm(r)
=\frac12[-C_Z'(z_*)]r^2
\pm\frac16 C_Z''(z_*)r^3+O(r^4).
\]
Therefore
\[
\phi_e(r)=\frac12\psi_X''(a)r^2+O(r^4),\quad
\phi_o(r)=\frac16\psi_X'''(a)r^3+O(r^5),
\]
\[
\chi_e(r)=\frac12[-C_Z'(z_*)]r^2+O(r^4),\quad
\chi_o(r)=\frac16 C_Z''(z_*)r^3+O(r^5).
\]
The leading radial profiles are both positive quadratic functions. The leading asymmetry correction in (2.1) is
\[
\mathbb E_{q_{\rm com}}[(1-m^2)\phi_o\chi_o]
=\frac{\psi_X'''(a)C_Z''(z_*)}{36}
\mathbb E_q[r^6]+O(\mathbb E_q[r^8]).
\]
Its sign depends on the product of the two cubic asymmetry coefficients. Thus local curvature positivity alone does not determine the sign of the full covariance; the even radial covariance and the cubic asymmetry correction must be compared.

## 5. Exact acceptance inequality

Define
\[
A(r)=\phi_e(r)+m(r)\phi_o(r),\qquad
B(r)=\chi_e(r)+m(r)\chi_o(r).
\]
Then the aligned-time positivity is exactly
\[
\boxed{
\operatorname{Cov}_q(A(R),B(R))
>
-\mathbb E_q[(1-m(R)^2)\phi_o(R)\chi_o(R)].
}
\tag{5.1}
\]
A convenient sufficient condition is:
1. \(A\) and \(B\) are both nondecreasing in \(r\), so their covariance is nonnegative;
2. \(\mathbb E_q[(1-m^2)\phi_o\chi_o]\ge0\).

If the second term is negative, its magnitude must instead be absorbed by a strict positive lower bound for the radial covariance.

## 6. What is established and what remains

Established exactly:
- the folded-distance decomposition (2.1);
- the explicit Robin formula (3.1) for the left/right probability bias;
- the derivative formula (3.2);
- the local even/odd expansions around the common minimum.

Not established:
- global monotonicity of \(m(r)\);
- monotonicity of both radial conditional means \(A,B\);
- the sign of the asymmetry correction;
- positivity of \(\psi_T'(t_*)\).

The next model-specific estimate should target (3.3), or directly certify monotonicity of \(A,B\) and the asymmetry correction using the existing Robin spectral enclosures. No numerical scan or new spectral calculation is claimed here.


## 7. Both even radial profiles are strictly increasing

For \(0<r<z_*\), both branches \(a-r\) and \(a+r\) exist because \(a>z_*\).

The even base-score profile satisfies
\[
\boxed{
\phi_e'(r)
=\frac12[\psi_X'(a+r)-\psi_X'(a-r)]>0,
}
\tag{7.1}
\]
because \(a\) is the unique minimum of \(\psi_X\): the first derivative is positive to the right of \(a\) and negative to its left.

For the delayed score, use
\[
\frac{d}{du}\ell_Z(t_*-u)=C_Z(t_*-u).
\]
Thus
\[
\boxed{
\chi_e'(r)
=\frac12[C_Z(z_*-r)-C_Z(z_*+r)]>0,
\qquad 0<r<z_*,
}
\tag{7.2}
\]
because \(C_Z(z_*-r)>0\) and \(C_Z(z_*+r)<0\).

Therefore, on the common two-branch radial interval \(0<r<z_*\), both even parts are strictly increasing. If \(q_{\rm com}\) denotes the radial law conditioned on \(R<z_*\), then
\[
\boxed{
\operatorname{Cov}_{q_{\rm com}}(\phi_e(R),\chi_e(R))>0.
}
\tag{7.3}
\]
This is a rigorous positive baseline for the aligned-time covariance. It uses only the single-minimum sign structures, not a numerical approximation.

The full radial law also has a one-branch tail \(z_*<R<a\), where only \(U=a-R\) is possible. On this tail the folded conditional sign is \(m=-1\), and the radial profiles coincide with the left-branch values. The full covariance can be decomposed into the positive common-branch covariance, the one-branch tail covariance, and the between-region mean term. The latter two need separate control.

## 8. Exact separation of the positive baseline and asymmetry corrections

On the common-branch interval, let (q_{\rm com}) denote the conditional radial law given (R<z_*\), and write
\[
A(r)=\phi_e(r)+m(r)\phi_o(r),\qquad
B(r)=\chi_e(r)+m(r)\chi_o(r).
\]
Expanding the radial covariance gives
\[
\begin{aligned}
\operatorname{Cov}_{q_{\rm com}}(A,B)
={}&\operatorname{Cov}_{q_{\rm com}}(\phi_e,\chi_e)
+\operatorname{Cov}_{q_{\rm com}}(\phi_e,m\chi_o)\\
&+\operatorname{Cov}_{q_{\rm com}}(m\phi_o,\chi_e)
+\operatorname{Cov}_{q_{\rm com}}(m\phi_o,m\chi_o).
\end{aligned}
\tag{8.1}
\]
The conditional-sign contribution is
\[
\mathbb E_{q_{\rm com}}[(1-m^2)\phi_o\chi_o].
\]
Thus the first term in (8.1) is strictly positive by (7.3), while all remaining terms are explicit asymmetry corrections. The target inequality becomes
\[
\boxed{
\operatorname{Cov}_{q_{\rm com}}(\phi_e,\chi_e)
>
-\Bigl[
\operatorname{Cov}_{q_{\rm com}}(\phi_e,m\chi_o)
+\operatorname{Cov}_{q_{\rm com}}(m\phi_o,\chi_e)
+\operatorname{Cov}_{q_{\rm com}}(m\phi_o,m\chi_o)
+\mathbb E_q((1-m^2)\phi_o\chi_o)
\Bigr],
}
\tag{8.2}
\]
with the additional one-branch tail and between-region terms included when using the full radial law.

This is a sharper target than an unconstrained positive-association claim: the positive baseline is now rigorously identified, and only the four asymmetry terms need to be bounded.


## 9. The one-branch radial tail is positively ordered

The support of \(U\) is \(0<U<t_*=a+z_*\). For \(r>z_*\), the right branch \(a+r\) lies outside this support. Thus only the left branch \(U=a-r\) remains, and
\[
m(r)=-1,\qquad z_*<r<a.
\]
On this tail,
\[
A(r)=\phi(a-r),\qquad
B(r)=\chi(a-r)=\ell_Z(z_*+r)-\ell_Z(z_*).
\]
Because \(\psi_X\) is strictly decreasing on \(u<a\),
\[
A'(r)=-\psi_X'(a-r)>0.
\]
Because \(C_Z(s)<0\) for \(s>z_*\),
\[
B'(r)=\ell_Z'(z_*+r)=-C_Z(z_*+r)>0.
\]
Therefore
\[
\boxed{
\operatorname{Cov}(A(R),B(R)\mid R>z_*)>0.
}
\tag{9.1}
\]
The within-tail covariance sign is thus settled. In the full law of total covariance, the remaining coupling between \(R<z_*\) and \(R>z_*\) is the between-region mean product. Its sign depends on the ordering of the conditional means of \(A\) and \(B\) on the two regions.

## 10. The conditional sign bias is necessarily nonmonotone

The derivative test (3.3) cannot hold on the whole common-branch interval. This follows directly from the optical endpoint.

Define the log branch odds
\[
L(r)=\log\frac{p_*(a+r)}{p_*(a-r)}.
\]
The exact density ratio gives
\[
\boxed{
L(r)=
\log\frac{F_X(a+r)}{F_X(a-r)}
+\log\frac{f_Z(z_*-r)}{f_Z(z_*+r)},
\qquad m(r)=\tanh\frac{L(r)}2.
}
\tag{9.1}
\]
Differentiation yields
\[
\boxed{
L'(r)=h_X(a+r)+h_X(a-r)
-\ell_Z(z_*-r)-\ell_Z(z_*+r),
}
\tag{9.2}
\]
and
\[
m'(r)=\frac12(1-m(r)^2)L'(r).
\tag{9.3}
\]

At the origin,
\[
L(0)=0,\qquad
L'(0)=2[h_X(a)-\ell_Z(z_*)]>0,
\]
so
\[
m'(0)=h_X(a)-\ell_Z(z_*)>0.
\tag{9.4}
\]

At the other endpoint, \(a-z_*>0\), so \(F_X(a-r)\) tends to the positive number \(F_X(a-z_*)\). The Robin optical short-time asymptotic gives
\[
f_Z(z_*-r)\to0,\qquad
\ell_Z(z_*-r)\to+\infty
\quad(r\uparrow z_*),
\]
whereas \(f_Z(z_*+r)\to f_Z(2z_*)>0\), and all \(X\)-factors remain finite. Therefore
\[
\boxed{
L(r)\to-\infty,\qquad m(r)\to-1.
}
\tag{9.5}
\]
Equation (9.2) also gives
\[
\boxed{L'(r)\to-\infty,\qquad m'(r)<0
\quad\text{for all sufficiently large }r<z_*.
}
\tag{9.6}
\]

It follows that \(m\) initially increases from zero, is positive for sufficiently small \(r>0\), but eventually becomes negative and tends to \(-1\). In particular:
- \(m\) has at least one interior maximum;
- \(m\) has at least one zero in \((0,z_*)\) after its initial positive segment;
- a global monotonicity proof for \(m\) is impossible.

No uniqueness of the maximum or of the nonzero root is asserted. Establishing either would require a sign-variation bound for \(L'\), which is not supplied by the one-zero theorem for \(C_Z\) alone.

## 11. Consequence for the covariance decomposition

The sign change of \(m\) is directly relevant to the asymmetry terms:
\[
m\phi_o,\qquad m\chi_o,\qquad
(1-m^2)\phi_o\chi_o.
\]
Their signs cannot be inferred from a presumed monotone left/right bias. Any proof based on \(m'\ge0\) over \(0<r<z_*\) must be discarded.

The even-profile result in §7 remains valid:
\[
\phi_e'(r)>0,\qquad \chi_e'(r)>0,\qquad 0<r<z_*.
\]
Thus the positive radial baseline is intact. The next useful decomposition is to split the common-branch radius at the first zero of \(m\), and bound the asymmetry corrections separately on the \(m>0\) and \(m<0\) subintervals. A rigorous count of the zeros of \(m\) is not yet available.


## 12. Second-derivative criterion for a unique sign-bias reversal

Recall
\[
L(r)=\log\frac{p_*(a+r)}{p_*(a-r)},\qquad
m(r)=\tanh\frac{L(r)}2.
\]
Differentiating (9.2) gives
\[
\boxed{
L''(r)=
A_X(a-r)-A_X(a+r)
-C_Z(z_*-r)+C_Z(z_*+r),
}
\tag{12.1}
\]
where \(A_X=-h_X'\).

The two terms have opposite signs under the established score-shape and curvature results:
\[
A_X(a-r)-A_X(a+r)
=\int_{a-r}^{a+r}h_X''(u)\,du\ge0,
\]
whereas
\[
C_Z(z_*-r)-C_Z(z_*+r)>0.
\]
Consequently the following is a sufficient model-specific condition:
\[
\boxed{
C_Z(z_*-r)-C_Z(z_*+r)
>
\int_{a-r}^{a+r}h_X''(u)\,du,
\qquad 0<r<z_*.
}
\tag{12.2}
\]
If (12.2) holds, then \(L''(r)<0\) on the whole common-branch interval. Since
\[
L'(0)=2[h_X(a)-\ell_Z(z_*)]>0,\qquad
L'(r)\to-\infty\quad(r\uparrow z_*),
\]
\(L'\) has exactly one zero. Thus \(L\) first increases and then decreases. Together with
\[
L(0)=0,\quad L(r)>0\text{ for small }r>0,\quad
L(r)\to-\infty\text{ as }r\uparrow z_*,
\]
this proves that \(L\), and hence \(m\), has exactly one nontrivial zero in \((0,z_*)\), with \(m\) changing from positive to negative there.

The criterion has a useful local form. As \(r\downarrow0\),
\[
L''(r)=2r\,[h_X''(a)+C_Z'(z_*)]+O(r^3).
\]
Thus a necessary local condition for strict concavity immediately to the right of zero is
\[
\boxed{-C_Z'(z_*)>h_X''(a).}
\tag{12.3}
\]
The corrected 100-mode exploratory evaluation uses the actual root \(a=u_\psi\) of \(\psi_X'=0\), and gives
\[
-C_Z'(z_*)\approx1.6392\times10^6
< h_X''(a)\approx3.0591\times10^6.
\]
Thus the local strict-concavity condition fails with a substantial margin, and \(L''(r)>0\) for sufficiently small \(r>0\) is the numerical prediction. The global criterion (12.2) is therefore ruled out by this local test. A different route remains possible: prove that
\[
\mathcal D(r)=C_Z(z_*-r)-C_Z(z_*+r)-\int_{a-r}^{a+r}h_X''(u)\,du
\]
has exactly one zero, changing from negative to positive. Then \(L''=-\mathcal D\) changes from positive to negative, so \(L'\) first increases and then decreases; since \(L'(0)>0\) and \(L'(r)\to-\infty\), this would still give exactly one zero of \(L'\), and hence a unique nonzero zero of \(L\). This one-crossing property of \(\mathcal D\) is not yet proved.

The spectral input for a direct interval test is already available in principle:
- \(C_Z\) and its derivative are obtained from the exact Robin residue series and the existing \(z_*\) root enclosure;
- \(h_X''\) is obtained from the certified score-shape derivatives and \(h_X=f_X/F_X\).
No new eigenvalue computation is required. A rigorous implementation must use interval enclosures for the complete sums and their infinite tails, especially near \(r=z_*\), where \(C_Z(z_*-r)\) has an optical singularity.

## 13. Exact equation for the sign-bias zero

The unique nonzero zero of \(m\), if the criterion (12.2) is established, is the unique solution \(r_m\in(0,z_*)\) of
\[
\boxed{
\frac{F_X(a+r_m)}{F_X(a-r_m)}
=
\frac{f_Z(z_*+r_m)}{f_Z(z_*-r_m)}.
}
\tag{13.1}
\]
This equation has a direct interpretation: the right-to-left cumulative-mass ratio of the \(X\)-factor balances the inverse right-to-left density ratio of the \(Z\)-factor.

The equation is better suited to interval root isolation than differentiating the hyperbolic tangent \(m\). Once \(r_m\) is enclosed, the common-branch asymmetry corrections in (8.2) can be split into the two intervals \((0,r_m)\) and \((r_m,z_*)\), on which the sign of \(m\) is fixed.

Current status: (12.1) and (13.1) are exact; (12.2) and uniqueness of \(r_m\) remain unproved.


## 14. Simplification of the local concavity test at the base-score minimum

Let
\[
q_X=(\log f_X)',\qquad h_X=f_X/F_X,\qquad
\psi_X=f_X'/F_X=h_Xq_X.
\]
At \(a=u_\psi\), the defining equation is \(\psi_X'(a)=0\). Since
\[
h_X'=h_X(q_X-h_X),
\]
we obtain
\[
0=\psi_X'(a)
=h_X(a)\{q_X'(a)+q_X(a)[q_X(a)-h_X(a)]\}.
\]
Therefore
\[
\boxed{
q_X'(a)=q_X(a)[h_X(a)-q_X(a)].
}
\tag{14.1}
\]
A direct differentiation gives
\[
h_X''
=h_X\{(q_X-h_X)(q_X-2h_X)+q_X'\}.
\]
Substituting (14.1) and simplifying yields
\[
\boxed{
h_X''(a)=2h_X(a)^2[h_X(a)-q_X(a)].
}
\tag{14.2}
\]
Consequently the local condition (12.3) is exactly
\[
\boxed{
-C_Z'(z_*)>
2h_X(a)^2[h_X(a)-q_X(a)].
}
\tag{14.3}
\]
This is a useful reduction for interval certification: the right-hand side only requires enclosures of \(h_X(a)\) and \(q_X(a)\), while the left-hand side requires the derivative of the \(Z\)-curvature at its certified zero.

For completeness, the required derivative can be evaluated directly from the density:
\[
\boxed{
C_Z'(s)=
\frac{3f_Z'(s)f_Z''(s)}{f_Z(s)^2}
-\frac{2f_Z'(s)^3}{f_Z(s)^3}
-\frac{f_Z'''(s)}{f_Z(s)}.
}
\tag{14.4}
\]
All terms are computable from the same Robin spectral residues:
\[
f_Z^{(k)}(s)=\sum_{j\ge2}A_j(-\rho_j)^k e^{-\rho_js}.
\]
The existing gamma certificate encloses \(C_Z\) itself on short and middle intervals, but it does not provide an interval enclosure of \(C_Z'(z_*)\). The existing score exploration gives candidate values of the \(X\)-score, but not interval enclosures of \(h_X(a)\) and \(q_X(a)\). Thus (14.3) is now the exact first acceptance test, not a numerically verified inequality.

### Certification status correction

The archived score-convexity note contains a summary sentence claiming the full \(h_X''\ge0\) result, while its companion short-time derivation explicitly says that the differentiated reflection-tail estimates of orders two and three have not been independently checked by an outward-rounded checker. The Q3 middle certificate and Q2 late certificate are executed interval certificates; the short-time Q3 argument remains analytic with this separate verification outstanding. Accordingly, any use of \(h_X''\ge0\) in (12.2) must be labelled conditional until that short-time checker is completed. This does not affect the algebraic identities (12.1), (14.1)--(14.4), or the endpoint asymptotics.


## 15. Endpoint structure of the curvature-difference function

Recall
\[
\mathcal D(r)=C_Z(z_*-r)-C_Z(z_*+r)
-\int_{a-r}^{a+r}h_X''(u)du,
\qquad L''(r)=-\mathcal D(r).
\]
At the origin,
\[
\mathcal D(0)=0,\qquad
\boxed{
\mathcal D'(0)=-2[C_Z'(z_*)+h_X''(a)].
}
\tag{15.1}
\]
The archived benchmark evaluations give
\[
-C_Z'(z_*)\simeq1.6392\times10^6,\qquad
h_X''(a)\simeq3.0591\times10^6,
\]
so the coefficient in brackets is positive and the local prediction is
\[
\mathcal D'(0)<0,\qquad
\mathcal D(r)<0\quad\text{for sufficiently small }r>0.
\]
This is the opposite of the global concavity condition (12.2).

At the optical endpoint, put \(\varepsilon=z_*-r\). The stable short-time asymptotics are
\[
C_Z(\varepsilon)=\frac{\delta^2}{2\varepsilon^3}
-\frac{3}{2\varepsilon^2}+O(\varepsilon^{-1}),
\]
\[
C_Z'(\varepsilon)=-\frac{3\delta^2}{2\varepsilon^4}
+\frac{3}{\varepsilon^3}+O(\varepsilon^{-2}).
\]
Since \(z_*+r\to2z_*>0\) and \(a-r\to a-z_*>0\), all the other terms in \(\mathcal D\) and their derivatives remain finite. Hence
\[
\boxed{
\mathcal D(r)=\frac{\delta^2}{2(z_*-r)^3}
+O((z_*-r)^{-2})\to+\infty,
}
\tag{15.2}
\]
and
\[
\boxed{
\mathcal D'(r)=\frac{3\delta^2}{2(z_*-r)^4}
+O((z_*-r)^{-3})\to+\infty.
}
\tag{15.3}
\]
Therefore \(\mathcal D\) is negative immediately to the right of zero and positive near \(z_*\). It has at least one zero in \((0,z_*)\).

This proves existence of at least one turning point of \(L'\), but not uniqueness: \(\mathcal D\) could in principle have additional sign changes in the interior. The remaining task is a one-crossing proof for \(\mathcal D\), or a direct interval isolation of all its zeros with a global exclusion bound.

## 16. Exact derivative and a useful decomposition

Differentiating gives
\[
\boxed{
\mathcal D'(r)=
-C_Z'(z_*-r)-C_Z'(z_*+r)
-h_X''(a-r)-h_X''(a+r).
}
\tag{16.1}
\]
Write
\[
\mathcal D'(r)=
\underbrace{-C_Z'(z_*-r)}_{\text{optical positive term}}
-\underbrace{C_Z'(z_*+r)}_{\text{delayed-side term}}
-\underbrace{h_X''(a-r)-h_X''(a+r)}_{\text{base curvature penalty}}.
\]
The first term diverges positively as \(r\uparrow z_*\), while the last two remain bounded. Thus \(\mathcal D'\) is strictly positive on some terminal interval \((z_*-\varepsilon_0,z_*)\).

Near \(r=0\), (15.1) gives \(\mathcal D'<0\) for the benchmark. Consequently \(\mathcal D'\) has at least one zero. If one can show that the positive optical term \(-C_Z'(z_*-r)\) overtakes the bounded remainder exactly once, then \(\mathcal D\) has a unique minimum and, because of (15.2), exactly one positive zero. The exact remainder to control is
\[
R(r)=C_Z'(z_*+r)+h_X''(a-r)+h_X''(a+r).
\]
A sufficient condition would be that
\[
\frac{-C_Z'(z_*-r)}{R(r)}
\]
crosses the level one only once on the region \(R(r)>0\). This is a precise comparison target; no monotonicity of this ratio is assumed.

## 17. Status

Newly established analytically:
- \(\mathcal D'(0)<0\) for the benchmark, using the archived approximate values (the sign has a large margin);
- \(\mathcal D(r)\to+\infty\) and \(\mathcal D'(r)\to+\infty\) at the optical endpoint;
- at least one interior zero of \(\mathcal D\);
- strict increase of \(\mathcal D\) sufficiently close to the optical endpoint.

Still open:
- uniqueness of the zero of \(\mathcal D\);
- uniqueness of the nonzero sign-bias root \(r_m\);
- the full aligned score covariance sign.

The endpoint result is analytic and reuses the existing short-time Robin asymptotics; no new spectral roots or scans are involved.


## 17. Strict convexity of the side-bias curvature difference near the optical endpoint

Recall
\[
\mathcal D(r)=C_Z(z_*-r)-C_Z(z_*+r)
-\int_{a-r}^{a+r}h_X''(u)du.
\]
Differentiating twice gives
\[
\boxed{
\mathcal D''(r)=
C_Z''(z_*-r)-C_Z''(z_*+r)
+h_X'''(a-r)-h_X'''(a+r).
}
\tag{17.1}
\]
Put \(\varepsilon=z_*-r\). The Robin optical expansion
\[
C_Z(\varepsilon)
=\frac{\delta^2}{2\varepsilon^3}
-\frac{3}{2\varepsilon^2}
+O(\varepsilon^{-1})
\]
implies, after differentiating the controlled short-time expansion,
\[
C_Z''(\varepsilon)
=\frac{6\delta^2}{\varepsilon^5}
-\frac9{\varepsilon^4}
+O(\varepsilon^{-3}).
\]
Since \(z_*+r\to2z_*>0\), \(a-r\to a-z_*>0\), and \(a+r\to a+z_*>0\), the remaining terms in (17.1) stay bounded. Hence
\[
\boxed{
\mathcal D''(r)
=\frac{6\delta^2}{(z_*-r)^5}
+O((z_*-r)^{-4})\longrightarrow+\infty.
}
\tag{17.2}
\]
In particular, there exists \(\varepsilon_1>0\) such that
\[
\mathcal D''(r)>0,\qquad z_*-\varepsilon_1<r<z_*.
\]
Thus \(\mathcal D'\) is strictly increasing on a terminal interval. Together with
\[
\mathcal D'(r)\to+\infty,
\]
this proves that on that terminal interval \(\mathcal D'\) has at most one zero. Therefore \(\mathcal D\) has at most one local minimum there and is strictly increasing after that minimum.

This is stronger than the previous endpoint statement, which only established \(\mathcal D'>0\) sufficiently close to \(z_*\). It still leaves a compact interior interval on which additional extrema of \(\mathcal D\) have not been excluded.

## 18. Global uniqueness reduced to one compact interval

The endpoint data now have the form
\[
\mathcal D(0)=0,\quad \mathcal D'(0)<0,
\]
\[
\mathcal D(r)\to+\infty,\quad
\mathcal D'(r)\to+\infty,\quad
\mathcal D''(r)>0
\quad(r\uparrow z_*).
\]
Hence \(\mathcal D\) is initially negative and eventually strictly convex and increasing. Its zero set is nonempty and bounded away from both endpoints.

To prove that it has exactly one positive zero, it is sufficient to establish that \(\mathcal D\) has a unique minimum on the whole interval. A convenient sufficient condition is
\[
\mathcal D''(r)>0\quad(0<r<z_*),
\]
but the local expansion shows this is not true near the origin: \(\mathcal D'(0)<0\) alone does not determine \(\mathcal D''(0)\), and no global convexity claim is made.

The remaining task is therefore localized to a compact interval
\[
[r_0,z_*-\varepsilon_1],
\]
where \(r_0>0\) is chosen so that the origin expansion fixes \(\mathcal D'<0\) on \((0,r_0]\), and \(\varepsilon_1\) is chosen so that (17.2) fixes \(\mathcal D''>0\) on the terminal interval. On the compact interval, the exact expression (16.1) can be bounded using the existing Robin residue enclosures for \(C_Z'\) and the base score enclosures for \(h_X''\). A one-crossing interval proof for \(\mathcal D'\) there would finish uniqueness of the minimum and then uniqueness of the nonzero root of \(\mathcal D\).

No compact-interval sign certification is claimed in this note.
