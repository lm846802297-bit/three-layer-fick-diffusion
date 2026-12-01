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
\Pi_Z(t)=\int_{\rho_2}^\infty e^{-ut}\widetilde m(u)\,du,
\qquad m(u)\ge0,
\]
implies
\[
\boxed{
q_{\Pi_Z}(t)
=-\frac{\int u e^{-ut}\widetilde m(u)\,du}
        {\int e^{-ut}\widetilde m(u)\,du}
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


## 8. Exact parameter derivative of the delayed score: endpoint-regular form

The subordinator generator gives an exact derivative identity, but its endpoint singularity must be kept compensated.

For fixed \(t>0\), write \(f_\theta=f_{Z_\theta}\) and \(q_\theta^Z=(\log f_\theta)'\). The density generator is
\[
\partial_\theta f_\theta(t)
=\int_0^\infty[f_\theta(t-x)-f_\theta(t)]\Pi_Z(x)\,dx,
\]
where \(f_\theta(s)=0\) for \(s\le0\). Dividing by \(f_\theta(t)\) and differentiating in \(t\), the upper-limit term cancels the derivative of the Lévy tail. Since \(f_\theta(0+)=0\), this yields
\[
\boxed{
\partial_\theta q_\theta^Z(t)
=\frac1{f_\theta(t)}
\int_0^t f_\theta(s)
[q_\theta^Z(s)-q_\theta^Z(t)]\Pi_Z(t-s)\,ds.
}
\tag{8.1}
\]
The integrand is integrable: as \(s\uparrow t\),
\[
q_\theta^Z(s)-q_\theta^Z(t)
=-q_\theta^{Z\,\prime}(t)(t-s)+O((t-s)^2),
\]
while \(\Pi_Z(x)\sim\delta_\ell(2\sqrt\pi)^{-1}x^{-3/2}\). Their product is \(O((t-s)^{-1/2})\).

Define the finite compensated kernel
\[
\Lambda_Z(x)=x\Pi_Z(x)
=\sum_{i\ge2}(e^{-\rho_i x}-e^{-\sigma_i x})
=\int_{\rho_2}^\infty e^{-ux}m(u)\,du.
\]
Then (8.1) is equivalently
\[
\boxed{
\partial_\theta q_\theta^Z(t)
=\frac1{f_\theta(t)}
\int_0^t f_\theta(s)
\frac{q_\theta^Z(s)-q_\theta^Z(t)}{t-s}
\Lambda_Z(t-s)\,ds.
}
\tag{8.2}
\]
All factors in (8.2) are locally integrable at \(s=t\), and the divided difference has the finite limit
\[
\lim_{s\uparrow t}
\frac{q_\theta^Z(s)-q_\theta^Z(t)}{t-s}
=-q_\theta^{Z\,\prime}(t)=C_\theta(t).
\]

For a more explicit curvature decomposition, set
\[
\mathcal A_t(s)=
\frac{q_\theta^Z(s)-q_\theta^Z(t)}{t-s}.
\]
Then
\[
\mathcal A_t(s)
=-\frac1{t-s}\int_s^t C_\theta(r)\,dr.
\tag{8.3}
\]
Thus the sign of the parameter derivative is a weighted average of the negative mean curvature over terminal subintervals, with the positive weight \(f_\theta(s)\Lambda_Z(t-s)\).

The exact remaining parameter-shape question is therefore whether
\[
\boxed{
\int_0^t f_\theta(s)\Lambda_Z(t-s)
\left[-\frac1{t-s}\int_s^t C_\theta(r)\,dr\right]ds
}
\tag{8.4}
\]
has a fixed sign at \(t=t_c\), or admits a uniform upper/lower bound sufficient to control
\(\sup_{\theta:z_\theta<t_c}q_{Z_\theta}(t_c)\).

The tempting decomposition into a covariance with \(\Pi_Z(t-S_t)\) plus a mean term is not used: \(\mathbb E[\Pi_Z(t-S_t)]\) diverges because \(\Pi_Z(x)\sim x^{-3/2}\). The compensated formula (8.2) is the correct finite representation.

## 9. Status

Established:
- the single-time reduction (3.3);
- the endpoint-regular generator identity (8.1)–(8.4);
- the exact Lévy-kernel representation \(\Lambda_Z(x)=x\Pi_Z(x)\).

Still open:
- the uniform one-crossing property of \(C_\theta\);
- the sign or uniform bound of (8.4) at \(t_c\);
- the final signed-area inequality (4.1).

No numerical computation or spectrum recomputation was performed.


## 10. Unique spectral-frequency crossing of the parameter derivative

Fix \(t>z_\theta\) and assume the delayed score \(q=q_{Z_\theta}\) has a unique strict minimum on \((0,\infty)\), with \(q(t)<0\) and \(q'(t)>0\). Define
\[
g_t(s)=f_{Z_\theta}(s)[q(s)-q(t)].
\]
The U-shape of \(q\), together with \(q(0+)=+\infty\), implies that \(g_t\) is positive on \((0,s_*)\) and negative on \((s_*,t)\), for a unique \(s_*\in(0,z_\theta)\).

The endpoint-regular parameter derivative (8.1) and the spectral representation of \(\Pi_Z\) give
\[
\partial_\theta q_{Z_\theta}(t)
=\frac1{f_{Z_\theta}(t)}
\int_{\rho_2}^\infty \widetilde m(u)J_{t,\theta}(u)\,du,
\tag{10.1}
\]
where
\[
J_{t,\theta}(u)
=\int_0^t g_t(s)e^{-u(t-s)}\,ds.
\tag{10.2}
\]
The integral is absolutely convergent after the endpoint cancellation; equivalently, it is the limit of the spectral truncations \(m(u)\mathbf1_{u\le M}\).

Put \(x=t-s\), \(x_*=t-s_*\), and split
\[
N(u)=\int_0^{x_*}|g_t(t-x)|e^{-ux}\,dx,\qquad
P(u)=\int_{x_*}^t g_t(t-x)e^{-ux}\,dx.
\]
Then \(J=P-N\). Their logarithmic derivatives satisfy
\[
\frac{d}{du}\log\frac{N(u)}{P(u)}
=\mathbb E_{P,u}[x]-\mathbb E_{N,u}[x]>0,
\tag{10.3}
\]
because the support of \(N\) lies below \(x_*\), whereas the support of \(P\) lies above \(x_*\). Thus \(N/P\) is strictly increasing.

At \(u=0\),
\[
J(0)=\int_0^t[f'(s)-q(t)f(s)]\,ds
=f(t)-q(t)F(t)>0,
\tag{10.4}
\]
where \(f(0+)=0\) and \(q(t)<0\). At high frequency, endpoint Laplace expansion gives
\[
J(u)=-\frac{f(t)q'(t)}{u^2}+O(u^{-3})<0.
\tag{10.5}
\]
Therefore there is exactly one spectral-frequency crossing \(u_*(t,\theta)\):
\[
\boxed{
J_{t,\theta}(u)>0\ (u<u_*),\qquad
J_{t,\theta}(u)<0\ (u>u_*).
}
\tag{10.6}
\]

Using \(m(u)=\sum_{i\ge2}\mathbf1_{[\rho_i,\sigma_i)}(u)\), (10.1) becomes the exact interval sum
\[
\boxed{
\partial_\theta q_{Z_\theta}(t)
=\frac1{f_{Z_\theta}(t)}
\sum_{i\ge2}\int_{\rho_i}^{\sigma_i}\left[\int_{v}^{\infty}J_{t,\theta}(u)\,du\right]dv.
}
\tag{10.7}
\]
Thus every spectral interval lying below \(u_*\) contributes positively, and every interval lying above \(u_*\) contributes negatively; an interval straddling \(u_*\) contributes its signed residual.

This is a sharper description than a generic covariance estimate: the remaining parameter monotonicity question is exactly the balance of the Robin spectral intervals across the unique frequency \(u_*\).

### What this does and does not prove

It proves the one-crossing property of the *integrand* \(J_{t,\theta}(u)\), under the stated one-minimum and endpoint-sign assumptions on \(q_{Z_\theta}\). It does not by itself determine the sign of the sum (10.7), because the overlap count \(m(u)\) is not monotone; the archived level-12 obstruction explicitly exhibits its oscillations.

A rigorous next step is to compare the positive interval mass below \(u_*\) with the negative interval mass above \(u_*\), using the exact spectral endpoints and Weyl tail bounds. This can be done without assuming \(m(u)\) is monotone.


## 11. The endpoint score gap follows from the tail rate, conditional on one curvature switch

The fixed-time supremum in (3.3) can be settled without proving monotonicity in \(\theta\).

### 11.1 A certified lower bound for the base minimum score

The base score has its unique minimum at \(t_c\in(0.0015,0.0231)\), and \(q_X''>0\) on \((0,0.0231]\). Hence \(q_X'\) is increasing and
\[
0\le q_X'(u)\le q_X'(0.0231),\qquad t_c\le u\le0.0231.
\]
The archived bridge certificate gives
\[
f_X(0.0231)>20.57,\qquad
Q_2(0.0231)=f_Xf_X''-(f_X')^2<86,
\]
so
\[
q_X'(0.0231)=\frac{Q_2(0.0231)}{f_X(0.0231)^2}
<\frac{86}{20.57^2}<0.21.
\]
Also
\[
q_X(0.0231)>-45.665.
\]
Therefore
\[
\begin{aligned}
q_X(t_c)
&=q_X(0.0231)-\int_{t_c}^{0.0231}q_X'(u)\,du\\
&>-45.665-0.21(0.0231)\\
&>-46.
\end{aligned}
\]
Since
\[
\rho_2=87.7085463258299,
\]
we have the strict numerical separation
\[
\boxed{q_X(t_c)>-46>-\rho_2.}
\tag{11.1}
\]

### 11.2 Tail score of the interpolated Robin subordinator

The interpolation Laplace transform is
\[
\widehat f_{Z_\theta}(s)
=\prod_{i\ge2}
\left(\frac{1+s/\sigma_i}{1+s/\rho_i}\right)^\theta,
\qquad 0<\theta\le1.
\]
Its rightmost singularity is at \(s=-\rho_2\). Factor locally
\[
\widehat f_{Z_\theta}(s)
=(s+\rho_2)^{-\theta}H_\theta(s),
\]
where \(H_\theta\) is analytic and positive at \(-\rho_2\). For \(0<\theta<1\), Watson's lemma for the inverse Laplace transform gives
\[
f_{Z_\theta}(t)
=K_\theta t^{\theta-1}e^{-\rho_2t}
\left[1+O(t^{-1})\right],
\qquad K_\theta>0.
\]
Differentiation of the asymptotic expansion yields
\[
\boxed{
q_{Z_\theta}(t)
=-\rho_2+\frac{\theta-1}{t}+O(t^{-2})
<-\rho_2
\quad\text{for all sufficiently large }t,\quad 0<\theta<1.
}
\tag{11.2}
\]
For \(\theta=1\), the simple-pole expansion is
\[
f_{Z_1}(t)
=A_2e^{-\rho_2t}+A_3e^{-\rho_3t}
+o(e^{-\rho_3t}),
\]
with the already certified \(A_2,A_3>0\). Thus
\[
\boxed{
q_{Z_1}(t)
=-\rho_2
-(\rho_3-\rho_2)\frac{A_3}{A_2}
e^{-(\rho_3-\rho_2)t}
+o(e^{-(\rho_3-\rho_2)t})
<-\rho_2
}
\tag{11.3}
\]
for all sufficiently large \(t\).

### 11.3 Endpoint score ordering

Assume now that, for a fixed \(0<\theta\le1\), \(C_\theta=-(\log f_{Z_\theta})''\) has exactly one zero \(z_\theta\), with
\[
C_\theta(s)>0\quad(0<s<z_\theta),\qquad
C_\theta(s)<0\quad(s>z_\theta).
\]
Then \(q_{Z_\theta}\) is strictly increasing on \((z_\theta,\infty)\). Equations (11.2)–(11.3) show that its limit is \(-\rho_2\), approached from below. Strict increase therefore implies
\[
\boxed{
q_{Z_\theta}(t)<-\rho_2,\qquad t>z_\theta.
}
\tag{11.4}
\]
Combining (11.1) and (11.4), for every parameter with \(z_\theta<t_c\),
\[
q_{Z_\theta}(t_c)<-\rho_2<q_X(t_c).
\]
Thus the fixed-time endpoint condition (3.3), restricted to the relevant parameter set, follows from the one-curvature-switch theorem:
\[
\boxed{
q_X(t_c)>
\sup_{\theta:z_\theta<t_c}q_{Z_\theta}(t_c).
}
\tag{11.5}
\]
For \(t\le z_\theta\), Section 2 already proves the endpoint gap directly. Hence, **conditional only on the uniform one-zero property of \(C_\theta\)**, the Green factor is strictly positive for all \(0<t\le t_c\) and all \(0<\theta\le1\):
\[
\boxed{H_{t,\theta}(u)>0,\qquad 0<u<t.}
\tag{11.6}
\]

This eliminates the need to prove monotonicity of \(\theta\mapsto q_{Z_\theta}(t_c)\). The remaining Green/Stein task is now the one signed-area inequality at the unique zero of \(D\).

## 12. Updated proof status

Completed:
- the base minimum score bound \(q_X(t_c)>-46\);
- the tail-score asymptotics \(q_{Z_\theta}(t)\to-\rho_2\), with approach from below for every fixed \(\theta\in(0,1]\);
- the endpoint score ordering (11.5), conditional on the one-zero property of \(C_\theta\);
- the implication \(C_\theta\) one-zero \(\Rightarrow H_{t,\theta}>0\).

Still open:
1. Prove that \(C_\theta\) has exactly one zero uniformly for \(0<\theta\le1\), or prove the same endpoint score ordering by a direct method.
2. Prove the signed-area inequality at the unique \(D\)-zero:
\[
\int_{u_D}^tHD\,du>\int_0^{u_D}H|D|\,du.
\]

The spectral-frequency derivative route in Section 10 remains an alternative diagnostic; it is no longer needed for the endpoint score comparison if the one-zero theorem for \(C_\theta\) can be established.
