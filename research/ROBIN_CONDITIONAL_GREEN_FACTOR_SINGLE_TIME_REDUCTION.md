# Conditional Green-factor positivity: reduction to a single endpoint score comparison

## 1. Objective

For
\[
p_{t,\theta}(u)=\frac{f_X(u)f_{Z_\theta}(t-u)}{f_\theta(t)},
\qquad
R_{t,\theta}(u)=q_{Z_\theta}(t-u),
\qquad
\mu=q_\theta(t),
\]
the conditional Green factor is
\[
H_{t,\theta}(u)=\int_u^t p_{t,\theta}(v)[R_{t,\theta}(v)-\mu]\,dv,
\]
and
\[
H_{t,\theta}'(u)=p_{t,\theta}(u)[\mu-R_{t,\theta}(u)].
\tag{1.1}
\]
The exact convolution score identities are
\[
\mu=\mathbb E_{\pi^0}q_X(U)
=\mathbb E_{\pi^0}q_{Z_\theta}(t-U).
\tag{1.2}
\]
The base-score proof already establishes a unique \(t_c\in(0.0015,0.0231)\) such that
\[
q_X'<0\quad(0<t<t_c),\qquad q_X''>0\quad(0<t\le0.0231).
\]

The previous sufficient condition for \(H>0\) was the pointwise endpoint gap
\[
q_{Z_\theta}(t)<q_\theta(t).
\tag{1.3}
\]
The purpose of this note is to reduce the time-uniform verification of (1.3) to one fixed-time comparison.

## 2. Conditional proof when \(t\) lies before the curvature switch

Assume for the fixed \(\theta>0\) that \(C_\theta=-(\log f_{Z_\theta})''\) has one zero \(z_\theta\), with
\[
C_\theta(s)>0\quad(0<s<z_\theta),\qquad
C_\theta(s)<0\quad(s>z_\theta).
\]
Since
\[
q_{Z_\theta}'(s)=-C_\theta(s),
\]
the score \(q_{Z_\theta}\) is strictly decreasing on \((0,z_\theta)\) and strictly increasing on \((z_\theta,\infty)\).

If \(0<t\le z_\theta\), then \(t-U<t\) almost surely and both arguments lie on the decreasing branch. Thus
\[
q_{Z_\theta}(t-U)>q_{Z_\theta}(t)
\quad\text{a.s.}
\]
Taking expectations in (1.2) gives
\[
\boxed{q_\theta(t)>q_{Z_\theta}(t).}
\tag{2.1}
\]
Therefore \(H_{t,\theta}(u)>0\) throughout \(0<u<t\) for this entire time sector. No endpoint score comparison is needed there.

## 3. Reduction of the late-curvature sector to the single time \(t_c\)

Now suppose
\[
z_\theta<t\le t_c.
\]
The score \(q_{Z_\theta}\) is strictly increasing on \([z_\theta,\infty)\), so
\[
q_{Z_\theta}(t)\le q_{Z_\theta}(t_c).
\tag{3.1}
\]
On the other hand, \(q_X\) is strictly decreasing on \((0,t_c)\). Since \(U\in(0,t)\) almost surely, (1.2) gives
\[
q_\theta(t)=\mathbb E q_X(U)>q_X(t)\ge q_X(t_c).
\tag{3.2}
\]
Consequently, the single uniform endpoint inequality
\[
\boxed{
q_X(t_c)>
\sup_{0<\theta\le1}q_{Z_\theta}(t_c)
}
\tag{3.3}
\]
implies
\[
q_{Z_\theta}(t)<q_\theta(t)
\]
for every \(z_\theta<t\le t_c\). Combined with Section 2, it proves
\[
\boxed{
H_{t,\theta}(u)>0,\qquad
0<u<t,\quad 0<t\le t_c,\quad 0<\theta\le1.
}
\tag{3.4}
\]

Thus a continuum of endpoint inequalities over both \(t\) and \(\theta\) has been reduced to a single-time, one-parameter bound (3.3).

## 4. Consequence for the remaining Stein integral

The full base-score Laguerre certificate already proves that \(D_{t,\theta}\) has exactly one negative-to-positive zero \(u_D(t,\theta)\) for every \(\theta\) and \(0<t\le t_c\).

If (3.3) and the one-switch property of \(C_\theta\) are established, then \(H>0\) and
\[
q_\theta''(t)=\int_0^tH_{t,\theta}(u)D_{t,\theta}(u)\,du
\]
reduces to the single signed-area inequality
\[
\boxed{
\int_{u_D}^t H_{t,\theta}(u)D_{t,\theta}(u)\,du
>
\int_0^{u_D}H_{t,\theta}(u)|D_{t,\theta}(u)|\,du.
}
\tag{4.1}
\]
There is no Green-factor zero to locate.

## 5. Endpoint information already available

For the fixed endpoint \(\theta=1\), the archived curvature theorem gives
\[
z_1\in(0.01102,0.01103).
\]
The exploratory conditional-score output reports
\[
q_{Z_1}(0.023)\approx-97.0805,
\]
whereas the certified base-score value is
\[
q_X(0.0231)\in[-45.66486751306323,-45.66486751306322].
\]
These values show a substantial candidate margin for the \(\theta=1\) endpoint comparison. The \(q_{Z_1}\) value above is exploratory and is not used as a proof.

At the other end of the interpolation, the fixed-time small-\(\theta\) limit is governed by the Lévy density:
\[
\frac{f_{Z_\theta}(t)}{\theta}\longrightarrow\Pi_Z(t),
\qquad
q_{Z_\theta}(t)\longrightarrow q_{\Pi_Z}(t)
\quad(\theta\downarrow0),
\]
provided the standard one-large-jump density limit and its first derivative hold at the fixed \(t>0\). The exact Robin representation
\[
\Pi_Z(t)=\int_{\rho_2}^\infty e^{-ut}m(u)\,du,
\qquad m(u)\ge0,
\]
implies
\[
\boxed{
q_{\Pi_Z}(t)
=-\frac{\int u e^{-ut}m(u)\,du}
        {\int e^{-ut}m(u)\,du}
\le-\rho_2.
}
\tag{5.1}
\]
Since \(\rho_2=87.7085463258299\) in the fixed benchmark, the small-\(\theta\) endpoint also has a strong candidate margin below \(q_X(t_c)\).

The two endpoint checks do not yet bound the interior of the \(\theta\)-interval. A separate interpolation-shape theorem is needed to reduce the supremum in (3.3) to \(\theta=0\) and \(\theta=1\), or a direct uniform enclosure of \(q_{Z_\theta}(t_c)\) is needed.

## 6. Literature check and precise boundary

Mao and Tian (2026), *Complete monotonicity of Laplace transform ratios: Density criteria for self-decomposability and additive decomposition*, arXiv:2611.24348, gives a density-level criterion for additive decomposition based on log-convexity of one density and monotone likelihood-ratio ordering. It is relevant to comparing subordinator laws across \(\theta\), but the present Robin densities \(f_{Z_\theta}\) have a short-time log-concave sector, so the global log-convexity hypothesis is not available. The theorem therefore does not directly prove (3.3).

The model-specific parameter problem left by this reduction is:
\[
\theta\longmapsto q_{Z_\theta}(t_c).
\]
Useful candidate routes are:
1. prove monotonicity or convexity in \(\theta\) using the subordinator generator;
2. derive a direct upper envelope from the Lévy density \(\Pi_Z\) and the first spectral rate \(\rho_2\);
3. certify the one-dimensional \(\theta\)-supremum using the exact Laplace inversion and an analytic contour tail.

No one of these routes is assumed in this note.

## 7. Status

Established:
- (2.1) for \(t\le z_\theta\);
- the reduction (3.3) for the remaining sector \(z_\theta<t\le t_c\);
- the implication (3.3) \(\Rightarrow\) global positivity (3.4) of the conditional Green factor;
- the consequent single signed-area form (4.1).

Still open:
- a uniform one-zero theorem for \(C_\theta\) over \(0<\theta\le1\);
- the uniform fixed-time endpoint bound (3.3);
- the final signed-area inequality (4.1).

No new numerical calculation or spectral-root computation was run.


## 8. Exact parameter derivative of the delayed score

The remaining supremum in (3.3) concerns the parameter dependence of \(q_{Z_\theta}(t_c)\). The subordinator generator gives an exact derivative identity.

For fixed \(t>0\), write \(f_\theta=f_{Z_\theta}\), \(q_\theta^Z=(\log f_\theta)'\), and
\[
\overline\Pi_Z(t)=\int_t^\infty\Pi_Z(x)\,dx.
\]
The density generator is
\[
\partial_\theta f_\theta(t)
=\int_0^\infty[f_\theta(t-x)-f_\theta(t)]\Pi_Z(x)\,dx,
\]
where \(f_\theta(s)=0\) for \(s\le0\). The integral converges because
\(\int_0^1x\Pi_Z(x)\,dx<\infty\). Dividing by \(f_\theta(t)\),
\[
\partial_\theta\log f_\theta(t)
=\int_0^t\left[\frac{f_\theta(t-x)}{f_\theta(t)}-1\right]\Pi_Z(x)\,dx
-\overline\Pi_Z(t).
\]
Differentiating in \(t\), the upper-limit term \(-\Pi_Z(t)\) cancels the derivative \(+\Pi_Z(t)\) of the tail. The endpoint term vanishes because \(f_\theta(0+)=0\). Therefore
\[
\boxed{
\partial_\theta q_\theta^Z(t)
=\frac1{f_\theta(t)}
\int_0^t f_\theta(s)
[q_\theta^Z(s)-q_\theta^Z(t)]\Pi_Z(t-s)\,ds.
}
\tag{8.1}
\]

Let \(S_t\) have the truncated density
\[
\Pr(S_t\in ds)=\frac{f_\theta(s)}{F_\theta(t)}\,ds,\qquad 0<s<t.
\]
Since
\[
\mathbb E[q_\theta^Z(S_t)]
=\frac1{F_\theta(t)}\int_0^t f_\theta'(s)\,ds
=\frac{f_\theta(t)}{F_\theta(t)}
=h_\theta^Z(t),
\]
equation (8.1) becomes
\[
\boxed{
\partial_\theta q_\theta^Z(t)
=\frac{F_\theta(t)}{f_\theta(t)}
\left\{
\operatorname{Cov}\!\left(q_\theta^Z(S_t),\Pi_Z(t-S_t)\right)
+[h_\theta^Z(t)-q_\theta^Z(t)]
\mathbb E[\Pi_Z(t-S_t)]
\right\}.
}
\tag{8.2}
\]
This is an exact one-dimensional covariance formula for the interpolation derivative.

The Robin Lévy density is strictly decreasing and completely monotone:
\[
\Pi_Z(x)=\int_{\rho_2}^\infty e^{-ux}m(u)\,du,\qquad m(u)\ge0.
\]
Thus \(s\mapsto\Pi_Z(t-s)\) is strictly increasing and log-convex. If \(q_\theta^Z\) is decreasing on \((0,t)\), the covariance term in (8.2) is nonpositive. If \(q_\theta^Z\) is on its increasing branch throughout \((0,t)\), it is nonnegative. When \(t\) lies beyond the score minimum, the score is U-shaped and the covariance has competing contributions.

Equation (8.2) identifies the exact obstruction to proving monotonicity of \(\theta\mapsto q_{Z_\theta}(t_c)\): it is the competition between the positive mean-gap term \(h_\theta^Z-q_\theta^Z\) and the covariance with the increasing Robin Lévy kernel. No sign for this derivative is asserted here.

A useful sufficient condition for monotonicity is
\[
\operatorname{Cov}\!\left(q_\theta^Z(S_t),\Pi_Z(t-S_t)\right)
>-[h_\theta^Z(t)-q_\theta^Z(t)]
\mathbb E[\Pi_Z(t-S_t)].
\tag{8.3}
\]
A uniform proof of (8.3) at \(t=t_c\), or a direct bound on (3.3), would close the interpolation endpoint comparison.
