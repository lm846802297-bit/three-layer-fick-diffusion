# Robin interpolation score curvature: conditional Stein-covariance reduction

## 1. Objective and existing identities

For
\[
f_\theta=f_X*f_{Z_\theta},\qquad q_\theta=(\log f_\theta)',
\]
the Schwarzian shape functional is
\[
\mathcal R_\theta
=
3\left(q_\theta'+\frac{2h_\theta r_\theta}{3}\right)^2
+r_\theta^2\left(q_\theta^2-\frac43h_\theta^2\right)
+2r_\theta q_\theta'',
\qquad r_\theta=h_\theta-q_\theta.
\]
The unresolved term is the conditional-cumulant expression
\[
q_\theta''
=
\mathbb E_{\pi^0}q_X''
+3\operatorname{Cov}_{\pi^0}(q_X,q_X')
+\kappa_{3,\pi^0}(q_X),
\]
where
\[
\pi^0_{t,\theta}(du)
=p_{t,\theta}(u)\,du
=
\frac{f_X(u)f_{Z_\theta}(t-u)}{f_\theta(t)}\,du,
\qquad 0<u<t.
\]

The preceding reduction established that the covariance is nonpositive on intervals where
\(q_X'<0\) and \(q_X''>0\). The purpose here is to combine all three terms exactly, rather than estimate them separately.

## 2. Exact conditional score-covariance identity

Write
\[
Q(u)=q_X(u),\qquad
R(u)=q_{Z_\theta}(t-u),\qquad
\mu=q_\theta(t).
\]
The convolution score identities give
\[
\mathbb E_{\pi^0}Q
=
\mathbb E_{\pi^0}R
=\mu.
\]
Define
\[
\boxed{
W_{t,\theta}(u)
=
q_X'(u)+[q_X(u)-q_\theta(t)]^2.
}
\tag{2.1}
\]
The exact first-derivative identity for the convolution score is
\[
\mathbb E_{\pi^0}W_{t,\theta}=q_\theta'.
\tag{2.2}
\]

For fixed \(u\), the conditional density satisfies
\[
\partial_t\log p_{t,\theta}(u)
=
q_{Z_\theta}(t-u)-q_\theta(t)
=
R(u)-\mu.
\tag{2.3}
\]
The moving-endpoint term vanishes because the Robin optical factor gives
\(f_{Z_\theta}(0+)=0\) with exponential endpoint suppression. Thus, for a differentiable
family \(\varphi_t\),
\[
\frac{d}{dt}\mathbb E_{\pi^0}\varphi_t(U)
=
\mathbb E_{\pi^0}[\partial_t\varphi_t]
+
\operatorname{Cov}_{\pi^0}(\varphi_t,R).
\tag{2.4}
\]

Since
\[
\partial_t W_{t,\theta}(u)
=
-2[q_X(u)-\mu]q_\theta'(t),
\]
its conditional expectation is zero. Differentiating (2.2) therefore gives the central identity
\[
\boxed{
q_\theta''(t)
=
\operatorname{Cov}_{\pi^0_{t,\theta}}
\left(
q_{Z_\theta}(t-U),
q_X'(U)+[q_X(U)-q_\theta(t)]^2
\right).
}
\tag{2.5}
\]
This identity is exact and uses the same conditional probability measure for both factors.
It does not require \(q_X'<0\) or \(q_X''>0\).

## 3. Independent integration-by-parts verification

The same identity follows directly from the conditional score
\[
\frac{p_{t,\theta}'(u)}{p_{t,\theta}(u)}
=
Q(u)-R(u).
\]
For the Robin optical endpoint, all boundary products below vanish. Hence
\[
\mathbb E_{\pi^0}Q''
=
-\mathbb E_{\pi^0}[Q'(Q-R)],
\tag{3.1}
\]
and
\[
2\operatorname{Cov}_{\pi^0}(Q,Q')
=
-\mathbb E_{\pi^0}[(Q-\mu)^2(Q-R)].
\tag{3.2}
\]
Decomposing \(Q-\mu=(Q-R)+(R-\mu)\) in the third cumulant gives
\[
\kappa_{3,\pi^0}(Q)
=
-2\operatorname{Cov}_{\pi^0}(Q,Q')
+
\mathbb E_{\pi^0}[(Q-\mu)^2(R-\mu)].
\tag{3.3}
\]
Combining (3.1)--(3.3),
\[
\begin{aligned}
&\mathbb E Q''+3\operatorname{Cov}(Q,Q')+\kappa_3(Q)\\
&\quad=
\mathbb E[(R-\mu)Q']
+\mathbb E[(R-\mu)(Q-\mu)^2]\\
&\quad=
\operatorname{Cov}(R,W),
\end{aligned}
\]
which reproduces (2.5). This is an independent algebraic check of the conditional score-transport derivation.

## 4. Hoeffding kernel and a one-dimensional Stein factor

Let
\[
P_{t,\theta}(u)=\int_0^u p_{t,\theta}(v)\,dv,
\]
and define the Brownian-bridge covariance kernel
\[
K^0_{t,\theta}(u,v)
=
P_{t,\theta}(u\wedge v)
\left[1-P_{t,\theta}(u\vee v)\right].
\]
Set
\[
C_\theta(s)=-(\log f_{Z_\theta}(s))'',
\qquad
D_{t,\theta}(u)
=
q_X''(u)+2[q_X(u)-q_\theta(t)]q_X'(u).
\]
Then
\[
R'(u)=C_\theta(t-u),\qquad W_{t,\theta}'(u)=D_{t,\theta}(u).
\]
Hoeffding's covariance identity converts (2.5) into
\[
\boxed{
q_\theta''
=
\int_0^t\!\!\int_0^t
K^0_{t,\theta}(u,v)
C_\theta(t-u)D_{t,\theta}(v)\,du\,dv.
}
\tag{4.1}
\]

Because \(K^0\) is symmetric, define its Green transform
\[
H_{t,\theta}(v)
=
\int_0^tK^0_{t,\theta}(v,u)C_\theta(t-u)\,du.
\tag{4.2}
\]
The convolution score identity gives the explicit cut-covariance representation
\[
\boxed{
\begin{aligned}
H_{t,\theta}(v)
&=
\int_v^t p_{t,\theta}(u)[R(u)-\mu]\,du\\
&=
P_{t,\theta}(v)\mu
-\int_0^v p_{t,\theta}(u)R(u)\,du\\
&=
\operatorname{Cov}_{\pi^0}
\left(\mathbf 1_{\{U>v\}},R(U)\right).
\end{aligned}
}
\tag{4.3}
\]
In particular,
\[
H_{t,\theta}'(v)=p_{t,\theta}(v)[\mu-R(v)],
\qquad H_{t,\theta}(0)=H_{t,\theta}(t)=0.
\tag{4.4}
\]
Equivalently, \(H\) is the Dirichlet Green solution of
\[
-\frac{d}{dv}
\left[
\frac1{p_{t,\theta}(v)}H_{t,\theta}'(v)
\right]
=
C_\theta(t-v).
\tag{4.5}
\]
Using symmetry of the kernel in (4.1) gives the one-dimensional reduction
\[
\boxed{
q_\theta''(t)
=
\int_0^t H_{t,\theta}(u)D_{t,\theta}(u)\,du.
}
\tag{4.6}
\]

The function
\[
\boxed{
\tau_{R,t,\theta}(u)=\frac{H_{t,\theta}(u)}{p_{t,\theta}(u)}
=
\frac1{p_{t,\theta}(u)}
\int_u^t[R(v)-\mu]p_{t,\theta}(v)\,dv
}
\tag{4.7}
\]
is the generalized Stein factor associated with the centered score \(R-\mu\). Equation (4.6) is equivalently
\[
\boxed{
q_\theta''=\mathbb E_{\pi^0}
\left[\tau_{R,t,\theta}(U)D_{t,\theta}(U)\right].
}
\tag{4.8}
\]
This is the desired conditional Stein representation. It retains the dependence between the two factors instead of replacing them by independent absolute bounds.

## 5. Sign information already available

Assume on the base-score interval that
\[
q_X'<0,\qquad q_X''>0.
\]
Then
\[
D_{t,\theta}(u)
=
q_X''(u)+2[q_X(u)-\mu]q_X'(u)>0
\quad\text{whenever }q_X(u)\le\mu.
\tag{5.1}
\]
Since \(q_X\) is strictly decreasing and
\(\mu=\mathbb E_{\pi^0}q_X(U)\), there is a unique \(u_\mu\in(0,t)\) with
\(q_X(u_\mu)=\mu\). In particular,
\[
D_{t,\theta}(u_\mu)=q_X''(u_\mu)>0.
\tag{5.2}
\]

At the optical endpoint, write
\[
q_X(u)\sim\frac{\beta_X}{u^2},\qquad
q_X'(u)\sim-\frac{2\beta_X}{u^3},\qquad
q_X''(u)\sim\frac{6\beta_X}{u^4},
\qquad \beta_X>0.
\]
It follows that
\[
\boxed{
D_{t,\theta}(u)
\sim-\frac{4\beta_X^2}{u^5}<0
\qquad(u\downarrow0).
}
\tag{5.3}
\]
Thus \(D_{t,\theta}\) is negative near the optical endpoint and positive at \(u_\mu\).
The fourth-order optical estimate and the compact Hankel certificate now prove (P_X>0) on ((0,0.0231]). Since (q_X'<0) and (q_X''>0) on ((0,t_c)), this makes (G_{t,	heta}) strictly decreasing from (+infty) to a negative value at (u_mu). Thus (D_{t,	heta}) has exactly one negative-to-positive zero for every (0<t\le t_c) and every interpolation parameter.

For \(H_{t,\theta}\), the Brownian-bridge Green kernel is TP2. Consequently, if
\(u\mapsto C_\theta(t-u)\) has one sign change from nonpositive to nonnegative,
then \(H_{t,\theta}\) has at most one sign change with the same orientation.
For \(\theta=1\), the one-zero theorem for \(C_1\) is already available. The
corresponding one-zero theorem for every interpolation parameter \(\theta\) is not
established.

The previously archived cut-covariance positivity theorem uses the different
conditional law proportional to \(F_X(u)f_{Z_\theta}(t-u)\). Its quantitative
positivity conclusions cannot be transferred directly to \(\pi^0\), whose density
is proportional to \(f_X(u)f_{Z_\theta}(t-u)\). The TP2 kernel argument itself
does transfer because it holds for every one-dimensional probability density.

## 6. Exact acceptance condition and next proof target

If \(H\) and \(D\) each have one sign change from nonpositive to nonnegative, with
zeros \(u_H,u_D\), put
\[
a=\min(u_H,u_D),\qquad b=\max(u_H,u_D).
\]
Then \(HD\ge0\) on \((0,a)\cup(b,t)\) and \(HD\le0\) on \((a,b)\). Therefore
\[
\boxed{
q_\theta''>0
\iff
\int_{(0,a)\cup(b,t)}H(u)D(u)\,du
>
\int_a^b|H(u)D(u)|\,du.
}
\tag{6.1}
\]
This is a scalar area comparison in one variable. If the Schwarzian square term supplies
part of the required margin, the actual acceptance condition is weaker:
\[
\boxed{
\begin{aligned}
&3\left(q_\theta'+\frac{2h_\theta r_\theta}{3}\right)^2
+r_\theta^2\left(q_\theta^2-\frac43h_\theta^2\right)\\
&\qquad
+2r_\theta\int_0^tH_{t,\theta}(u)D_{t,\theta}(u)\,du>0.
\end{aligned}
}
\tag{6.2}
\]
Thus the next task is to locate and compare the sign changes of \(H\) and \(D\), then
bound the mismatch area in (6.1), or directly prove (6.2). This replaces the three-moment
estimation problem by a single conditional Green/Stein integral.

## 7. Literature checked

The reduction uses standard covariance and Stein-operator machinery, specialized to
the Robin convolution conditional law:

1. M. Ernst, G. Reinert and Y. Swan, “First-order covariance inequalities via Stein's
   method,” *Bernoulli* 26 (2020), 2051–2081.
   [https://doi.org/10.3150/19-BEJ1182](https://doi.org/10.3150/19-BEJ1182).
   This develops covariance identities for arbitrary univariate targets and weighted
   derivative representations, including Stein-kernel and Poincaré consequences.
2. G. Germain and Y. Swan, “A note on one-dimensional Poincaré inequalities by
   Stein-type integration,” *Bernoulli* 29 (2023), 1714–1740.
   [https://doi.org/10.3150/22-BEJ1518](https://doi.org/10.3150/22-BEJ1518).
   This develops Stein-type integration and Chen–Wang variational bounds for
   one-dimensional weighted Poincaré constants.
3. G. Mijoule, M. Raič, G. Reinert and Y. Swan, “Stein's density method for
   multivariate continuous distributions,” *Electronic Journal of Probability* 28
   (2023).
   [https://doi.org/10.1214/22-EJP883](https://doi.org/10.1214/22-EJP883).
   This provides a general density-based Stein framework.

These works supply reusable covariance and Stein methods. The exact identities
(2.5), (4.6), and the Robin-specific functions \(H_{t,\theta}\) and \(D_{t,\theta}\)
are the model-specific reduction established here.

## 8. Reproducibility and status

This is an analytic derivation. No numerical scan, spectral-root recomputation,
or interval calculation was run. The derivation uses the archived conditional
cumulant identity, score-coordinate Schwarzian formula, and Brownian-bridge
Green-kernel covariance identity on branch
research/Dprime-origin-certificate-2026-11-30, based at commit
8afe3a07a6c6c43b07af052ae12e4dc1b15cc541.

The exact covariance reduction is established. Positivity of the resulting
one-dimensional integral, uniformly on the required (t, theta)-rectangle,
remains the next theorem to prove.


## 9. Endpoint-free formula for the Green factor and a scalar zero test for D

The conditional score relation is
\[
\frac{p_{t,\theta}'(u)}{p_{t,\theta}(u)}
=q_X(u)-q_{Z_\theta}(t-u)=Q(u)-R(u).
\]
Thus
\[
p_{t,\theta}(u)R(u)=p_{t,\theta}(u)Q(u)-p_{t,\theta}'(u).
\]
Using the optical endpoint suppression \(p_{t,\theta}(t-)=0\), the cut-covariance formula (4.3) becomes
\[
\boxed{
H_{t,\theta}(u)
=p_{t,\theta}(u)
+\int_u^t p_{t,\theta}(v)[Q(v)-\mu]\,dv.
}
\tag{9.1}
\]
Since \(\mathbb E_{\pi^0}Q=\mu\), the equivalent lower-tail formula is
\[
\boxed{
H_{t,\theta}(u)
=p_{t,\theta}(u)
-\int_0^u p_{t,\theta}(v)[Q(v)-\mu]\,dv.
}
\tag{9.2}
\]
In particular, if \(u_\mu\) is the unique solution of \(Q(u_\mu)=\mu\) on a strictly decreasing-score interval, then
\[
\boxed{
H_{t,\theta}(u_\mu)
=p_{t,\theta}(u_\mu)
-\int_0^{u_\mu}p_{t,\theta}(v)[Q(v)-\mu]\,dv.
}
\tag{9.3}
\]
This gives the location of the unique Green-transform sign change relative to \(u_\mu\), whenever the one-sign-change hypothesis for \(C_\theta(t-u)\) is available:
- \(H(u_\mu)>0\) places the negative-to-positive zero of \(H\) to the left of \(u_\mu\);
- \(H(u_\mu)<0\) places it to the right;
- equality places it at \(u_\mu\), if the zero is unique.

The expression for \(D\) can be reduced to a scalar comparison. On an interval where \(Q'<0\), define
\[
B_X(u)=\frac{Q''(u)}{-2Q'(u)}>0,\qquad
G_{t,\theta}(u)=Q(u)-\mu-B_X(u).
\]
Then
\[
\boxed{
D_{t,\theta}(u)=2[-Q'(u)]\,[-G_{t,\theta}(u)].
}
\tag{9.4}
\]
Hence the zero of \(D\) is exactly the solution of
\[
\boxed{
Q(u)-\mu=\frac{Q''(u)}{-2Q'(u)}.
}
\tag{9.5}
\]
The right side is a local score-curvature length scale. The left side is the score excess over its conditional mean.

At the optical endpoint,
\[
Q(u)\sim\frac{\beta_X}{u^2},\qquad
B_X(u)\sim\frac{3}{2u},
\]
so \(G_{t,\theta}(u)\to+\infty\) and \(D(u)<0\). At \(u=u_\mu\), \(G=-B_X<0\), so \(D(u_\mu)>0\).

Differentiating the scalar comparison gives
\[
G_{t,\theta}'(u)=Q'(u)-B_X'(u),
\]
with
\[
\boxed{
B_X'(u)=
\frac{Q''(u)^2-Q'''(u)Q'(u)}
{2Q'(u)^2}.
}
\tag{9.6}
\]
Therefore a sufficient condition for exactly one zero of \(D\) on \((0,u_\mu)\) is
\[
\boxed{
B_X'(u)>Q'(u)
\quad (0<u<u_\mu).
}
\tag{9.7}
\]
This is a base-process-only inequality: it is independent of \(\theta\), \(t\), and the conditional law. It is more economical than estimating \(D'\) separately for every interpolation point. It is not yet certified on the full interval.

On \(u\ge u_\mu\), as long as \(Q'<0\) and \(Q''>0\), one has \(Q-\mu\le0\) and hence
\[
D(u)=Q''(u)+2[Q(u)-\mu]Q'(u)>0.
\]
Thus all possible additional zeros of \(D\) lie strictly to the left of \(u_\mu\).

## 10. Refined acceptance route

For a fixed \((t,\theta)\), the next scalar checks are now:

1. Certify (9.7) on the base interval to obtain a unique zero \(u_D\in(0,u_\mu)\).
2. If \(C_\theta\) has one sign change, use TP2 to obtain at most one sign change of \(H\), then evaluate (9.3) to locate its zero \(u_H\) relative to \(u_\mu\).
3. Compare \(u_H\) and \(u_D\) and enclose the signed area in (6.1).
4. Insert the resulting lower bound into the full Schwarzian functional (6.2), retaining its square term.

The first item is the only new base-score shape inequality. The second item uses a one-dimensional conditional integral, and the third uses the same conditional density already needed for the Schwarzian evaluation. No additional spectral roots are required by this reduction.


## 11. Updated status after the full Laguerre certificate

The scalar base-score condition (9.7) is now proved on \((0,t_c)\), not merely proposed. Therefore the \(D_{t,\theta}\) factor in the one-dimensional Stein integral has exactly one negative-to-positive zero for every interpolation parameter and every \(0<t\le t_c\).

The remaining proof target is the \(H_{t,\theta}\) factor:
- establish its one-zero property uniformly in \(\theta\), or an equivalent direct Green-kernel bound;
- locate its zero relative to \(u_D\);
- certify the positive-area excess in \(\int_0^tH_{t,\theta}D_{t,\theta}\,du\).

No further proof of \(D\)-zero uniqueness is required.


## 12. Exact zero-ordering test at the now-unique D zero

Let \(u_D\) be the unique zero of \(D_{t,\theta}\), whose existence and uniqueness for
\(t\le t_c\) is established by the full second-level Laguerre certificate. The two
equivalent Green-factor formulas give
\[
\boxed{
\begin{aligned}
H_{t,\theta}(u_D)
&=p_{t,\theta}(u_D)
-\int_0^{u_D}p_{t,\theta}(v)[q_X(v)-\mu]\,dv\\
&=-\int_0^{u_D}p_{t,\theta}(v)[R(v)-\mu]\,dv.
\end{aligned}
}
\tag{12.1}
\]
Thus
\[
\boxed{
H_{t,\theta}(u_D)
=-P(U\le u_D)
\left(\mathbb E[R(U)\mid U\le u_D]-\mu\right).
}
\tag{12.2}
\]
This gives an exact scalar test for the ordering of the two sign changes. If \(H\)
has its known negative-to-positive one-crossing orientation, then:
- \(H(u_D)<0\) implies \(u_H>u_D\);
- \(H(u_D)>0\) implies \(u_H<u_D\);
- \(H(u_D)=0\) aligns the two zeros.

Equivalently, the ordering test requires only the truncated conditional mean of the
delayed score \(R\), or the single lower-tail integral involving \(q_X-\mu\) in
(12.1). It uses the same conditional density already present in the Stein formula.

If \(C_\theta(t-u)\) has one sign change from negative to positive, TP2 gives the
required one-crossing orientation for \(H\). For \(\theta=1\) this curvature
one-crossing property is established. Its uniform extension to all interpolation
parameters remains a separate proof task.

Once the zero order is known, the final positivity test is the explicit signed-area
comparison
\[
\int_{(0,a)\cup(b,t)}H(u)D(u)\,du
>
\int_a^b|H(u)D(u)|\,du,
\qquad
a=\min(u_H,u_D),\quad b=\max(u_H,u_D).
\tag{12.3}
\]
The \(D\)-zero side of this comparison is now fully certified. The remaining work is
restricted to the \(H\)-zero location and the mismatch-area bound.
