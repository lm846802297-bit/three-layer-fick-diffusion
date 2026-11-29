# Robin interpolation score derivative: covariance identity and Green-cut localization

## 1. Exact covariance identity

Fix \(t>0\) and the endpoint convolution \(f_T=f_X*f_Z\). Define
\[
p_t(u)=\frac{F_X(u)f_Z(t-u)}{F_T(t)},\qquad 0<u<t,
\]
\[
\ell_Z(s)=(\log f_Z(s))',\qquad
h_T(t)=\frac{f_T(t)}{F_T(t)}.
\]
Integration by parts in the convolution gives
\[
\boxed{
\int_0^t p_t(u)\ell_Z(t-u)\,du=h_T(t).
}
\tag{1.1}
\]
Indeed,
\[
\int_0^tF_X(u)f_Z'(t-u)\,du
=-[F_X(u)f_Z(t-u)]_0^t+\int_0^tf_X(u)f_Z(t-u)\,du
=f_T(t),
\]
with vanishing endpoint terms.

Let \(H_t(u)=W_t(u)\) be the Green transform in the original time coordinate. Its exact cut derivative is
\[
H_t'(u)=p_t(u)[h_T(t)-\ell_Z(t-u)],
\qquad H_t(0)=H_t(t)=0.
\tag{1.2}
\]
The interpolation score identity is
\[
\psi_T'(t)=\int_0^t\psi_X'(u)H_t(u)\,du.
\tag{1.3}
\]
Integration by parts gives
\[
\psi_T'(t)
=-\int_0^t\psi_X(u)H_t'(u)\,du,
\]
because \(\psi_X(u)H_t(u)\to0\) at both endpoints. At \(u=t\), \(H_t(t)=0\) and \(\psi_X(t)\) is finite. At \(u\downarrow0\), the Robin optical asymptotics give \(\psi_X(u)=O(u^{-2})\), while \(H_t(u)=O(p_t(u)u^2)\), with \(p_t(u)\) exponentially flat; hence the product tends to zero.

Substituting (1.2) and using (1.1) yields
\[
\boxed{
\psi_T'(t)
=\operatorname{Cov}_{p_t}
\bigl(\psi_X(U),\ell_Z(t-U)\bigr).
}
\tag{1.4}
\]
This identity is exact for every \(t>0\) for which the convolution densities are defined and the stated endpoint limits hold.

Equivalently, for independent \(U,V\sim p_t\),
\[
\boxed{
\begin{aligned}
\psi_T'(t)
=\int_{0<u<v<t}p_t(u)p_t(v)
&[\psi_X(v)-\psi_X(u)]\\
&\times[\ell_Z(t-v)-\ell_Z(t-u)]\,du\,dv.
\end{aligned}
}
\tag{1.5}
\]
The full Green pairing is thus a one-dimensional covariance, or a symmetric pairwise rearrangement integral.

## 2. A general all-time cut-positivity theorem

Let \(z_*\) be the unique zero of
\[
C_Z(s)=-(\log f_Z(s))'',
\]
with
\[
C_Z(s)>0\ (0<s<z_*),\qquad
C_Z(s)<0\ (s>z_*).
\]
Then \(\ell_Z'=-C_Z\) is strictly increasing on \((z_*,\infty)\). Its first-pole asymptotic is
\[
\ell_Z(s)\to-\rho_2<0.
\]
Therefore
\[
\ell_Z(s)<-\rho_2<0,\qquad s>z_*.
\tag{2.1}
\]

For any fixed cut \(a>z_*\) and any \(t>a\), define
\[
H_t(a)=P_t(a)h_T(t)-\int_0^ap_t(u)\ell_Z(t-u)\,du.
\]
Then
\[
\boxed{H_t(a)>0\qquad(a>z_*,\ t>a).}
\tag{2.2}
\]

### Proof

If \(t\ge a+z_*\), then \(t-u\ge z_*\) for \(0\le u\le a\), so
\[
\ell_Z(t-u)<-\rho_2<0<h_T(t).
\]
By (1.2), \(H_t'(u)>0\) on \((0,a)\), and \(H_t(0)=0\) gives \(H_t(a)>0\).

Now suppose \(a<t<a+z_*\). Put
\[
D_0(t)=\ell_Z(t)-\ell_Z(t-a).
\]
Since \(a>z_*\), one has \(t>z_*\), while \(0<t-a<z_*\). Hence
\[
D_0'(t)=C_Z(t-a)-C_Z(t)>0.
\]
Moreover \(D_0(t)\to-\infty\) as \(t\downarrow a\), and
\[
D_0(t)\to\ell_Z(a+z_*)-\ell_Z(z_*)>0
\]
as \(t\uparrow a+z_*\). There is a unique \(t_0(a)\in(a,a+z_*)\) with \(D_0(t_0)=0\).

For \(a<t\le t_0(a)\), the function \(u\mapsto\ell_Z(t-u)\) is U-shaped, with its minimum at \(t-z_*<a\), and its left endpoint value does not exceed its value at \(a\). Thus
\[
\ell_Z(t-v)\le\ell_Z(t-a)<\ell_Z(t-u)
\]
for \(0\le v\le a<u<t\). The pairwise cut-covariance representation gives \(H_t(a)>0\).

For \(t_0(a)\le t<a+z_*\), U-shape gives
\[
\ell_Z(t-u)\le\max\{\ell_Z(t),\ell_Z(t-a)\}=\ell_Z(t),
\qquad 0\le u\le a.
\]
Since \(t>a>z_*\), (2.1) implies \(\ell_Z(t)<0<h_T(t)\). Thus \(H_t'(u)>0\) on \((0,a)\), and again \(H_t(a)>0\). This proves (2.2).

## 3. Localization of the Green-transform sign change

For the fixed \(\kappa=4\) benchmark, the base score has its unique minimum at
\[
a=u_\psi\in(0.0144,0.0145),
\]
while
\[
z_*\in(0.01102,0.01103).
\]
In particular \(a>z_*\).

The Green transform \(H_t(u)=W_t(u)\) has at most one negative-to-positive sign change by the TP2 property of the Brownian-bridge Green kernel. By (2.2),
\[
\boxed{
W_t(u)>0\qquad(z_*<u<t).
}
\tag{3.1}
\]
Therefore, if \(W_t\) has a zero, it lies at or to the left of \(z_*\), not merely to the left of \(u_\psi\).

This narrows the possible mismatch interval in the product
\[
\psi_X'(u)W_t(u)
\]
to the fixed early-time region \(0<u\le z_*\), together with the interval \(z_*<u<u_\psi\), where \(\psi_X'<0\) and \(W_t>0\). The latter interval has width at most
\[
u_\psi-z_*<0.00348.
\]

## 4. Pairwise covariance interpretation

Equation (1.5) shows that the sign of \(\psi_T'\) is determined by the concordance of the two score profiles
\[
u\longmapsto\psi_X(u),\qquad
u\longmapsto\ell_Z(t-u)
\]
under the same conditional law \(p_t\).

The first profile has its unique minimum at \(u_\psi\). The second has its unique minimum at \(t-z_*\) when \(t>z_*\). Thus the covariance compares two U-shaped profiles whose minima are separated by
\[
|u_\psi-(t-z_*)|.
\]
The all-time cut theorem establishes that the Green transform associated with the second profile is positive at every cut to the right of \(z_*\). It does not by itself prove that the covariance (1.4) is positive.

The remaining quantitative task is now more localized:
- control the contribution from \(0<u\le z_*\), where the Green transform may be negative;
- control the mismatch strip \(z_*<u<u_\psi\), where the base score is decreasing but the Green transform is positive;
- compare these against the positive contribution from \(u>u_\psi\).

A useful sufficient condition is the explicit covariance lower bound
\[
\int_{u_\psi}^t p_t(u)\,[\psi_X(u)-\bar\psi_-]\,
[\ell_Z(t-u)-\bar\ell_-]\,du
>
-\operatorname{Cov}_{p_t(\cdot\mid U<u_\psi)}
(\psi_X(U),\ell_Z(t-U))\,P_t(u_\psi),
\]
where \(\bar\psi_-\) and \(\bar\ell_-\) are the conditional means on \(U<u_\psi\). This is simply the two-block covariance decomposition; the next step is to estimate its within-block and between-block terms using the Robin spectral bounds.

## 5. Status

Established exactly:
- covariance identity (1.4);
- pairwise representation (1.5);
- all-time cut positivity (2.2) for every cut \(a>z_*\);
- Green-transform positivity on \((z_*,t)\) and localization of any Green zero to \([0,z_*]\).

Not established:
- positivity of the full covariance \(\psi_T'(t)\) for all \(t\);
- the quantitative bound needed on the early/mismatch contributions;
- uniformity over the full interpolation parameter family.

No new spectrum calculation or numerical sign scan is claimed.


## 6. Exact two-block covariance decomposition at the base-score minimum

Let \(a=u_\psi\), \(P_L=P_t(a)\), \(P_R=1-P_L\), and define the conditional means and covariances
\[
\mu_{\psi,\pm}=\mathbb E[\psi_X(U)\mid U\lessgtr a],\qquad
\mu_{g,\pm}=\mathbb E[g_t(U)\mid U\lessgtr a],
\]
\[
\operatorname{Cov}_\pm
=\operatorname{Cov}(\psi_X(U),g_t(U)\mid U\lessgtr a).
\]
The law of total covariance gives the exact identity
\[
\boxed{
\begin{aligned}
\psi_T'(t)
={}&P_L\operatorname{Cov}_-
+P_R\operatorname{Cov}_+\\
&+P_LP_R(\mu_{\psi,+}-\mu_{\psi,-})
(\mu_{g,+}-\mu_{g,-}).
\end{aligned}
}
\tag{6.1}
\]
Equivalently,
\[
\boxed{
\psi_T'(t)
=P_L\operatorname{Cov}_-
+\int_a^t p_t(u)
[\psi_X(u)-\mu_{\psi,-}]
[g_t(u)-\mu_{g,-}]\,du.
}
\tag{6.2}
\]
This formulation is useful because the within-block monotonicity is known on one side in each of the two time regimes.

### Regime I: \(a<t<a+z_*\)

Here \(b=t-z_*<a\). On the right block \([a,t]\), both \(\psi_X\) and \(g_t\) are strictly increasing, using the certified sign \(\psi_X'>0\) to the right of \(a=u_\psi\). Therefore
\[
\boxed{\operatorname{Cov}_+\ge0.}
\]
On the left block \([0,a]\), \(g_t\) decreases on \([0,b]\) and increases on \([b,a]\), while \(\psi_X\) is certified decreasing on \([0.0015,a]\). Thus the common-monotonicity part \([0.0015,b]\), when nonempty, contributes nonnegative pairwise covariance. The optical interval \((0,0.0015)\) still needs its independent outward-rounded sign check. The unresolved pieces are the left-block covariance and the between-block mean product.

### Regime II: \(t\ge a+z_*\)

Here \(b=t-z_*\ge a\). On the left block \([0,a]\), \(g_t\) is strictly decreasing, and \(\psi_X\) is certified decreasing on \([0.0015,a]\). The common-monotonicity contribution from that certified subinterval is nonnegative. Therefore
\[
\boxed{\operatorname{Cov}_-\ge0.}
\]
On the right block \([a,t]\), the two monotonicities oppose only on \([a,b]\); after \(b\), both increase. The optical segment \((0,0.0015)\) on the left remains a separate base-score verification item. The remaining terms are localized to the mismatch strip and the between-block means.

The covariance positivity of two monotone functions on the same interval follows from the independent-copy identity
\[
\operatorname{Cov}(r(U),s(U))
=\frac12\mathbb E[(r(U)-r(V))(s(U)-s(V))]\ge0
\]
when \(r,s\) are monotone in the same direction.

## 7. Consequence for the next proof step

The global covariance problem has now been reduced to:
1. one within-block covariance on the side containing the mismatch strip;
2. the between-block mean product in (6.1).

The sign of the right-block covariance in Regime I and the left-block covariance in Regime II is already fixed and nonnegative. A sufficient condition in either regime is
\[
(\mu_{\psi,+}-\mu_{\psi,-})
(\mu_{g,+}-\mu_{g,-})\ge0
\]
together with nonnegativity of the remaining within-block covariance. If the between-block product is negative, its magnitude must be compared with the nonnegative same-monotonicity block contribution.

The remaining estimates should use the explicit conditional density
\[
p_t(u)\propto F_X(u)f_Z(t-u),
\]
not an unweighted comparison of the score curves. In particular, the optical suppression of \(F_X(u)\) near zero controls the left conditional block, while first-pole dominance controls the late part of the right block.

No sign of the full covariance is claimed from (6.1) alone.
