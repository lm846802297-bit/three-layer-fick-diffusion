# Robin score covariance: three-region decomposition around the two minima

## 1. Exact covariance and the two turning points

For fixed \(t\), let
\[
p_t(u)=\frac{F_X(u)f_Z(t-u)}{F_T(t)},\qquad
g_t(u)=\ell_Z(t-u),
\]
and
\[
\psi_T'(t)=\operatorname{Cov}_{p_t}(\psi_X(U),g_t(U)).
\]
The pairwise representation is
\[
\boxed{
\psi_T'(t)=
\int_{0<u<v<t}p_t(u)p_t(v)
[\psi_X(v)-\psi_X(u)]
[g_t(v)-g_t(u)]\,du\,dv.
}
\tag{1.1}
\]
For the fixed benchmark, the base score \(\psi_X\) has one minimum at \(a=u_\psi\), with \(a>z_*\). For \(t>z_*\), \(g_t\) has one minimum at \(b=t-z_*\).

Set
\[
m=\min(a,b),\qquad M=\max(a,b).
\]
Then both functions are decreasing on \((0,m)\) and increasing on \((M,t)\). Their monotonicities oppose on the mismatch interval \((m,M)\).

## 2. Exact sign classification of pair contributions

Partition pairs \((u,v)\), \(u<v\), by the three intervals
\[
I_-=(0,m),\qquad I_0=(m,M),\qquad I_+=(M,t).
\]
For pairs lying entirely in \(I_-\) or entirely in \(I_+\), the product in (1.1) is nonnegative:
\[
[\psi_X(v)-\psi_X(u)][g_t(v)-g_t(u)]\ge0.
\]
For pairs lying entirely in \(I_0\), it is nonpositive:
\[
[\psi_X(v)-\psi_X(u)][g_t(v)-g_t(u)]\le0.
\]
For pairs from different intervals, the sign is not fixed in general. Thus the full covariance has the exact decomposition
\[
\psi_T'=P_{--}+P_{00}+P_{++}
+P_{-0}+P_{-+}+P_{0+},
\tag{2.1}
\]
where
\[
P_{IJ}=
\int_{u\in I}\int_{\substack{v\in J\\v>u}}
p_t(u)p_t(v)
[\psi_X(v)-\psi_X(u)]
[g_t(v)-g_t(u)]\,dv\,du
\]
for \(I,J\in\{-,0,+\}\), with the natural restriction \(u<v\). The three diagonal terms have signs
\[
P_{--}\ge0,\qquad P_{00}\le0,\qquad P_{++}\ge0.
\]
This identifies the mismatch penalty as the within-middle-block covariance, but the cross-block terms cannot be assigned signs from the two minima alone.

## 3. A sharper decomposition using the minimum values

Let
\[
\psi_a=\psi_X(a),\qquad g_b=g_t(b).
\]
Define the nonnegative profile increments
\[
\phi(u)=\psi_X(u)-\psi_a\ge0,\qquad
\chi(u)=g_t(u)-g_b\ge0.
\]
Then
\[
\operatorname{Cov}(\psi_X,g_t)
=\operatorname{Cov}(\phi,\chi),
\]
because adding constants does not change covariance.

The exact identity
\[
\boxed{
\operatorname{Cov}_{p_t}(\phi,\chi)
=\mathbb E_{p_t}[\phi\chi]
-\mathbb E_{p_t}[\phi]\mathbb E_{p_t}[\chi]
}
\tag{3.1}
\]
shows that positivity is equivalent to
\[
\boxed{
\mathbb E_{p_t}[\phi\chi]>
\mathbb E_{p_t}[\phi]\mathbb E_{p_t}[\chi].
}
\tag{3.2}
\]
Both factors are nonnegative U-shaped profiles. This removes irrelevant score offsets and makes the problem one of positive association of the two distance-from-minimum profiles under the special density \(p_t\).

For an arbitrary probability law, two nonnegative U-shaped functions need not have positive covariance. The Robin conditional density is essential.

## 4. Exact density geometry

The logarithmic derivative of the conditional density is
\[
\boxed{
(\log p_t)'(u)=h_X(u)-g_t(u).
}
\tag{4.1}
\]
Its derivative is
\[
\boxed{
(\log p_t)''(u)=-A_X(u)-C_Z(t-u).
}
\tag{4.2}
\]
On the region \(u>t-z_*\), one has \(t-u<z_*\), so \(C_Z(t-u)>0\); hence
\[
(\log p_t)''(u)<0
\]
provided \(A_X(u)\ge0\). Thus \(p_t\) is strictly log-concave on the increasing branch of \(g_t\).

On the region \(u<t-z_*\), \(C_Z(t-u)<0\), and (4.2) becomes
\[
(\log p_t)''=-A_X+|C_Z|.
\]
Its sign is a genuine competition. The early optical profile of \(X\) and the negative late curvature of \(Z\) must be compared quantitatively.

This is a useful structural localization: the conditional density is automatically log-concave on the right branch, while any failure of log-concavity is confined to the left branch.

## 5. A covariance lower bound from conditional log-concavity

If a probability density is log-concave on an interval and \(r,s\) are increasing there, then their covariance is nonnegative. This follows from the independent-copy identity and does not actually require log-concavity; log-concavity is useful for controlling conditional masses and tails.

On \(I_+=(M,t)\), both \(\phi\) and \(\chi\) are increasing, so
\[
\operatorname{Cov}(\phi,\chi\mid U\in I_+)\ge0.
\]
On \(I_-=(0,m)\), both are decreasing, so the analogous conditional covariance is nonnegative.

The negative contribution is confined to the mismatch block \(I_0\) and cross-block mean differences. A three-block law-of-total-covariance expansion gives
\[
\operatorname{Cov}(\phi,\chi)
=\sum_{J\in\{-,0,+\}}P_J\operatorname{Cov}_J(\phi,\chi)
+\sum_{J<K}P_JP_K
(\mu_{\phi,J}-\mu_{\phi,K})
(\mu_{\chi,J}-\mu_{\chi,K}).
\tag{5.1}
\]
The within-block terms on \(I_-\) and \(I_+\) are nonnegative. Formula (5.1) is an exact finite decomposition, but the between-block products are not automatically nonnegative because the ordering of the two conditional means can differ.

## 6. Fixed next target

A route that could close the covariance without resolving every cross-block term is a quantitative positive-association inequality for the two profiles \(\phi,\chi\) under
\[
p_t(u)\propto F_X(u)f_Z(t-u).
\]
The density geometry (4.1)--(4.2) suggests the following split:

- On \(u>t-z_*\), use strict log-concavity and increasing-profile covariance.
- On \(u<t-z_*\), use the optical small-\(u\) suppression of \(F_X(u)\), together with the certified \(X\)- and \(Z\)-curvature envelopes.
- On the mismatch strip between \(a\) and \(b\), bound the negative product by a local quadratic estimate around the two minima.

The natural local quantities are
\[
\psi_X(u)-\psi_X(a)
\sim \frac12\psi_X''(a)(u-a)^2,
\qquad
g_t(u)-g_t(b)
\sim -\frac12 C_Z'(z_*)(u-b)^2.
\]
The two minima can be separated by at most \(|a-b|\), so a local mismatch estimate should scale with a fourth-order power of that separation, while the outer same-direction regions contribute positive quadratic-profile covariance.

No universal positive-association theorem is claimed here. A quantitative comparison using the actual Robin density is still required.

## 7. Status

Established:
- exact covariance and pairwise representations;
- two-minimum geometry and sign classification on pairs wholly contained in each of the three regions;
- exact conditional-density curvature formula;
- strict log-concavity of \(p_t\) on the right branch, given \(A_X\ge0\).

Not established:
- signs of the cross-block pair terms;
- a quantitative positive-association bound for the Robin conditional density;
- positivity of the full interpolation score derivative.

No new numerical computation or spectrum recalculation is claimed.


## 8. Derivative-kernel representation: the four sign quadrants

For \(U\sim p_t\), let
\[
K_t(u,v)=P_t(u\wedge v)[1-P_t(u\vee v)].
\]
The one-dimensional covariance identity for absolutely continuous \(r,s\) is
\[
\boxed{
\operatorname{Cov}_{p_t}(r(U),s(U))
=\int_0^t\int_0^t r'(u)s'(v)K_t(u,v)\,du\,dv.
}
\tag{8.1}
\]
It follows by writing \(r(U)-\mathbb E r(U)\) and \(s(U)-\mathbb E s(U)\) as integrated centered indicators, or by two integrations by parts. The kernel is symmetric and strictly positive in the open square.

Apply (8.1) to \(r=\psi_X\) and \(s=g_t\):
\[
\boxed{
\psi_T'(t)=
\int_0^t\int_0^t
\psi_X'(u)C_Z(t-v)K_t(u,v)\,du\,dv.
}
\tag{8.2}
\]
The two derivative sign changes are at \(u=a=u_\psi\) and \(v=b=t-z_*\). Thus (8.2) splits into four exact quadrants:
\[
\begin{aligned}
\psi_T'={}&
\underbrace{\int_{u<a,v<b}|\psi_X'(u)|C_Z(t-v)K_t}_{++}\\
&+\underbrace{\int_{u>a,v>b}\psi_X'(u)|C_Z(t-v)|K_t}_{++}\\
&-\underbrace{\int_{u<a,v>b}|\psi_X'(u)||C_Z(t-v)|K_t}_{-}\\
&-\underbrace{\int_{u>a,v<b}\psi_X'(u)C_Z(t-v)K_t}_{-}.
\end{aligned}
\tag{8.3}
\]
All integrals are over the indicated rectangles. The first two are positive; the last two are negative.

This is a sharper accounting than the three-region pair decomposition: it isolates the entire difficulty into two cross-quadrant integrals. Moreover, the same symmetric kernel \(K_t\) weights both, so comparison can exploit its TP2 structure.

## 9. A useful symmetry reduction of the two negative quadrants

By symmetry \(K_t(u,v)=K_t(v,u)\), the second negative term in (8.3) can be rewritten as
\[
\int_{u>a,v<b}\psi_X'(u)C_Z(t-v)K_t(u,v)\,du\,dv
=
\int_{u<b,v>a}\psi_X'(v)C_Z(t-u)K_t(u,v)\,du\,dv.
\]
Hence the two negative rectangles can be combined on the common region
\[
0<u<\min(a,b),\qquad \max(a,b)<v<t
\]
only when the two cut orderings permit such a mapping; in general their domains are distinct and must remain separate.

The useful consequence is that TP2 comparisons should be applied to the ratios
\[
\frac{K_t(u_2,v)}{K_t(u_1,v)}
\quad\text{or}\quad
\frac{K_t(u,v_2)}{K_t(u,v_1)},
\]
which are monotone in the other coordinate. A possible proof strategy is to compare each negative rectangle against a corresponding slice of one of the positive rectangles by monotone likelihood ratio, rather than bounding the four integrals independently.

No such rectangle domination is asserted yet. The exact acceptance target is
\[
\boxed{
I_{++}^{(1)}+I_{++}^{(2)}
>
I_{-+}+I_{+-}.
}
\tag{9.1}
\]
This is the derivative-kernel form of the original positive-area comparison and is the most localized form currently available.


## 10. Integrated TP2 determinant inequality and its exact limitation

Assume first \(b\ge a\), and retain the four positive quadrant masses \(P,Q,R,S\) from (8.3), ordered so that
\[
\psi_T'=P+Q-R-S.
\]
For \(u<a<u'\) and \(v<b<v'\), TP2 gives
\[
K_t(u,v)K_t(u',v')
\ge K_t(u,v')K_t(u',v).
\]
Multiply by
\[
|\psi_X'(u)|\,\psi_X'(u')\,
|C_Z(t-v)|\,C_Z(t-v')
\]
and integrate over
\[
0<u<a<u'<t,\qquad 0<v<b<v'<t.
\]
Tonelli's theorem applies because all factors are nonnegative. The two sides factor into products of the quadrant integrals, giving
\[
\boxed{PQ\ge RS.}
\tag{10.1}
\]
For \(a\ge b\), the same argument with the roles of the two coordinates interchanged gives the corresponding determinant-product inequality after relabelling the two positive and two negative quadrants.

This is a genuine strengthening of the bare sign decomposition: the positive quadrant masses have geometric mean at least that of the negative quadrant masses.

However, (10.1) alone does not imply the required sum inequality. For example,
\[
P=1,\quad Q=1,\quad R=5,\quad S=0.1
\]
satisfies \(PQ=1>0.5=RS\), while \(P+Q=2<5.1=R+S\). Thus a product comparison cannot be substituted for the additive acceptance condition.

An exact way to isolate the missing information is to write
\[
P+Q=2\sqrt{PQ}\,\cosh\!\left(\frac12\log\frac PQ\right),
\]
\[
R+S=2\sqrt{RS}\,\cosh\!\left(\frac12\log\frac RS\right).
\]
Hence
\[
\boxed{
\psi_T'>0
\iff
\sqrt{\frac{PQ}{RS}}>
\frac{\cosh\!\left(\frac12\log(R/S)\right)}
{\cosh\!\left(\frac12\log(P/Q)\right)}.
}
\tag{10.2}
\]
The TP2 determinant controls the left-hand side by making it at least one. The remaining issue is the imbalance of the two positive quadrant masses relative to the imbalance of the two negative quadrant masses.

A sufficient condition, now sharply separated into a TP2 part and a balance part, is
\[
\boxed{
\frac12\log\frac{PQ}{RS}>
\log\cosh\!\left(\frac12\log\frac RS\right)
-\log\cosh\!\left(\frac12\log\frac PQ\right).
}
\tag{10.3}
\]
This suggests the next useful estimates: obtain upper/lower bounds on the quadrant ratios \(P/Q\) and \(R/S\), rather than attempting to compare all four integrals independently.

No claim that (10.2) or (10.3) has yet been verified for the Robin benchmark is made.
