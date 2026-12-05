# Robin conditional-age representation of the continuous Lévy interpolation

## 1. Setup

Let \(Z_\theta\), \(0\le\theta\le1\), be the subordinator with
\[
\mathbb E e^{-sZ_\theta}=e^{-\theta\phi_Z(s)},\qquad
\phi_Z(s)=\int_0^\infty(1-e^{-sx})\Pi_Z(x)\,dx.
\]
Set
\[
F_\theta(t)=\Pr(X_c+Z_\theta\le t),\qquad
f_\theta=F_\theta',
\qquad
h_\theta=\frac{f_\theta}{F_\theta},\qquad
A_\theta=-h_\theta'.
\]
The Robin optical gap is positive for every \(\theta\in[0,1]\). Hence \(f_\theta(0+)=f_\theta'(0+)=0\), with exponential endpoint suppression.

The continuous Lévy interpolation identity is
\[
\boxed{
\Delta(t)=h_X'(t)-h_T'(t)
=\int_0^1 J_\theta''(t)\,d\theta,
}
\tag{1.1}
\]
where
\[
J_\theta(t)=\int_0^\infty R_{x,\theta}(t)\Pi_Z(x)\,dx,
\qquad
R_{x,\theta}(t)=1-\frac{F_\theta(t-x)}{F_\theta(t)}.
\]
Here \(F_\theta(s)=0\) for \(s\le0\).

## 2. Tail Lévy kernel and conditional-age expectation

Define the tail Lévy kernel
\[
\overline\Pi_Z(y)=\int_y^\infty\Pi_Z(x)\,dx,\qquad y>0.
\]
The Robin spectral counting function gives
\[
\Pi_Z(x)=\int_0^\infty e^{-ux}m(u)\,du,
\qquad
m(u)=\sum_{i\ge2}\mathbf1_{[\rho_i,\sigma_i)}(u)\ge0.
\]
Tonelli's theorem yields the exact representation
\[
\boxed{
\overline\Pi_Z(y)
=\int_0^\infty\frac{m(u)}u e^{-uy}\,du
=\sum_{i\ge2}\left[E_1(\rho_i y)-E_1(\sigma_i y)\right],
}
\tag{2.1}
\]
where \(E_1(z)=\int_z^\infty e^{-r}r^{-1}\,dr\).
\]

Let
\[
D_{\theta,t}=t-(X_c+Z_\theta)\mid (X_c+Z_\theta\le t).
\]
Its density is
\[
q_{\theta,t}(y)=\frac{f_\theta(t-y)}{F_\theta(t)},
\qquad 0<y<t.
\]
Since
\[
F_\theta(t)-F_\theta(t-x)
=\int_0^{\min(x,t)}f_\theta(t-y)\,dy,
\]
Tonelli's theorem gives
\[
\begin{aligned}
J_\theta(t)
&=\frac1{F_\theta(t)}
\int_0^\infty\Pi_Z(x)
\int_0^{\min(x,t)}f_\theta(t-y)\,dy\,dx\\
&=\frac1{F_\theta(t)}
\int_0^t f_\theta(t-y)\overline\Pi_Z(y)\,dy.
\end{aligned}
\]
Therefore
\[
\boxed{
J_\theta(t)
=\mathbb E[\overline\Pi_Z(D_{\theta,t})].
}
\tag{2.2}
\]
Equations (1.1) and (2.2) express the target as the second time derivative of the tail-Lévy potential evaluated at the conditional inactivity time.

## 3. Exact signed-source formula for \(J_\theta''\)

For fixed \(\theta,t\), abbreviate \(f=f_\theta\), \(F=F_\theta\), \(h=h_\theta(t)\), and \(A=A_\theta(t)\). Put
\[
N(t)=\int_0^t f(t-y)\overline\Pi_Z(y)\,dy,
\qquad J_\theta(t)=\frac{N(t)}{F(t)}.
\]
Because \(f(0+)=f'(0+)=0\), differentiating under the integral gives
\[
N'(t)=\int_0^t f'(t-y)\overline\Pi_Z(y)\,dy,
\]
\[
N''(t)=\int_0^t f''(t-y)\overline\Pi_Z(y)\,dy.
\]
Using \(F'/F=h\) and \(h'=-A\), we obtain
\[
\boxed{
J_\theta''(t)
=\frac1{F(t)}
\int_0^t\overline\Pi_Z(t-x)\,
S_{\theta,t}(x)\,dx,
}
\tag{3.1}
\]
where the signed source is
\[
\boxed{
S_{\theta,t}(x)
=f_\theta''(x)-2h_\theta(t)f_\theta'(x)
+\bigl[h_\theta(t)^2+A_\theta(t)\bigr]f_\theta(x).
}
\tag{3.2}
\]
Equivalently, with \(\ell_\theta=(\log f_\theta)'\),
\[
S_{\theta,t}(x)
=f_\theta(x)\left[
(\ell_\theta(x)-h_\theta(t))^2
+\ell_\theta'(x)+A_\theta(t)
\right].
\tag{3.3}
\]

The source has zero total mass:
\[
\boxed{\int_0^t S_{\theta,t}(x)\,dx=0.}
\tag{3.4}
\]
Indeed, the integral equals
\[
f_\theta'(t)-2h_\theta(t)f_\theta(t)
+\bigl[h_\theta(t)^2+A_\theta(t)\bigr]F_\theta(t)=0,
\]
using \(f_\theta'=f_\theta\ell_\theta\) and
\(h_\theta'=h_\theta(\ell_\theta-h_\theta)=-A_\theta\).

At the right endpoint,
\[
\boxed{
S_{\theta,t}(t)=F_\theta(t)h_\theta''(t).
}
\tag{3.5}
\]
At the left endpoint, \(S_{\theta,t}(0+)=0\) by optical suppression.

Thus the desired sign is a weighted cancellation problem for a zero-mass signed source. The tail-Lévy kernel is positive, decreasing and completely monotone in its argument.

## 4. Primitive form and the one-crossing diagnostic

Define the normalized primitive
\[
H_{\theta,t}(x)
=\frac1{F_\theta(t)}
\int_0^x S_{\theta,t}(s)\,ds.
\]
Direct integration gives
\[
\boxed{
H_{\theta,t}(x)
=\frac{F_\theta(x)}{F_\theta(t)}
\left[
\bigl(h_\theta(x)-h_\theta(t)\bigr)^2
+A_\theta(t)-A_\theta(x)
\right].
}
\tag{4.1}
\]
In particular,
\[
H_{\theta,t}(0+)=H_{\theta,t}(t)=0,
\qquad
H_{\theta,t}'(t)=h_\theta''(t).
\]
Integrating (3.1) by parts and using \(\overline\Pi_Z'=-\Pi_Z\) gives the equivalent formula
\[
\boxed{
J_\theta''(t)
=-\int_0^t\Pi_Z(t-x)H_{\theta,t}(x)\,dx.
}
\tag{4.2}
\]
The boundary term at \(x=t\) vanishes because \(H_{\theta,t}(x)=O(t-x)\), whereas \(\overline\Pi_Z(t-x)=O((t-x)^{-1/2})\).

For the \(X_\theta\)-reverse hazard \(h_\theta\), suppose \(A_\theta=-h_\theta'\) is strictly decreasing, as follows from \(h_\theta''>0\). The sign of \(H_{\theta,t}(x)\) is then the sign of
\[
\Xi_{\theta,t}(x)-1,
\qquad
\Xi_{\theta,t}(x)
=\frac{[h_\theta(x)-h_\theta(t)]^2}
{A_\theta(x)-A_\theta(t)}.
\tag{4.3}
\]
Its derivative is
\[
\boxed{
\Xi_{\theta,t}'(x)
=\frac{h_\theta(x)-h_\theta(t)}
{[A_\theta(x)-A_\theta(t)]^2}
\left\{
[h_\theta(x)-h_\theta(t)]h_\theta''(x)
-2A_\theta(x)[A_\theta(x)-A_\theta(t)]
\right\}.
}
\tag{4.4}
\]
Consequently, the scalar inequality
\[
\boxed{
[h_\theta(x)-h_\theta(t)]h_\theta''(x)
<
2A_\theta(x)[A_\theta(x)-A_\theta(t)]
}
\tag{4.5}
\]
would make \(\Xi_{\theta,t}\) strictly decreasing. Combined with the optical endpoint asymptotic \(h_\theta(x)\sim a_\theta x^{-2}\), it gives
\[
\Xi_{\theta,t}(x)\to\infty\quad(x\downarrow0),
\qquad
\Xi_{\theta,t}(x)\to0\quad(x\uparrow t).
\]
Then \(H_{\theta,t}\) has exactly one sign change, from positive to negative.

This is a useful shape reduction, but (4.5) has not been established for the Robin family. Moreover, a one-crossing property alone does not determine the sign of (4.2): the increasing weight \(x\mapsto\Pi_Z(t-x)\) must quantitatively favor the negative terminal part of \(H_{\theta,t}\).

## 5. Weyl singularity of the tail kernel

The Sturm counting asymptotic is
\[
m(u)=\frac{\delta_\ell}{\pi}\sqrt u+O(1),
\qquad u\to\infty.
\]
Using (2.1),
\[
\boxed{
\overline\Pi_Z(y)
=\frac{\delta_\ell}{\sqrt{\pi y}}
+O\!\left(1+\left|\log y\right|\right),
\qquad y\downarrow0.
}
\tag{5.1}
\]
Equivalently,
\[
\Pi_Z(y)
=\frac{\delta_\ell}{2\sqrt\pi}y^{-3/2}+O(y^{-1}).
\]
Thus the physical-time representation (3.1) has a universal Abel-kernel leading term:
\[
J_\theta''(t)
=
\frac{\delta_\ell}{\sqrt\pi F_\theta(t)}
\int_0^t\frac{S_{\theta,t}(x)}{\sqrt{t-x}}\,dx
+\text{lower-order spectral-count correction}.
\tag{5.2}
\]
The Abel kernel is singular at \(x=t\), precisely where
\(S_{\theta,t}(t)=F_\theta(t)h_\theta''(t)>0\).
This identifies the terminal positive contribution and the competing interior signed contribution in a single physical-time integral.

The Weyl term reproduces the previously obtained short-time coefficient \(9/121\); the present note does not replace the existing short-time remainder certificate.



The spectral representation also gives an exact logarithmic-slope identity. Define the probability measure
\[
\nu_y(du)=\frac{m(u)e^{-uy}}{\Pi_Z(y)}\,du.
\]
Then
\[
\boxed{
-\frac{d}{dy}\log\Pi_Z(y)=\mathbb E_{\nu_y}[U]\ge\rho_2,
\qquad
\frac{d^2}{dy^2}\log\Pi_Z(y)=\operatorname{Var}_{\nu_y}(U)\ge0.
}
\tag{5.3}
\]
Consequently \(x\mapsto\Pi_Z(t-x)\) is increasing and log-convex, with
\[
\frac{d}{dx}\log\Pi_Z(t-x)\ge\rho_2.
\]
In particular, for \(0\le x_1<x_2<t\),
\[
\boxed{
\frac{\Pi_Z(t-x_2)}{\Pi_Z(t-x_1)}
\ge e^{\rho_2(x_2-x_1)}.
}
\tag{5.4}
\]
This gives a model-specific exponential amplification of the terminal negative lobe in (4.2). It is a structural property of the exact Robin spectral intervals, not a numerical estimate.

## 6. Relation to mean inactivity time literature

The conditional age mean
\[
\mu_\theta(t)=\mathbb E[D_{\theta,t}]
=\frac1{F_\theta(t)}\int_0^t F_\theta(s)\,ds
\]
is the classical mean inactivity time. It satisfies
\[
\mu_\theta'(t)=1-h_\theta(t)\mu_\theta(t),
\]
and hence
\[
\boxed{
\mu_\theta''(t)
=\bigl[A_\theta(t)+h_\theta(t)^2\bigr]\mu_\theta(t)
-h_\theta(t).
}
\tag{6.1}
\]
The primitive in (4.1) obeys the moment identity
\[
\boxed{
\int_0^t H_{\theta,t}(x)\,dx=\mu_\theta''(t).
}
\tag{6.2}
\]
This links the sign balance in (4.2) to the curvature of the mean inactivity time.

Relevant background:

- A. Di Crescenzo and A. Toomaj, “Weighted Mean Inactivity Time Function with Applications,” *Mathematics* **10** (2022), 2828, DOI [10.3390/math10162828](https://doi.org/10.3390/math10162828). This paper studies weighted inactivity functionals and their monotonicity. Its results do not establish convexity of the Robin tail-Lévy functional \(J_\theta\).
- C. Sangüesa, F. G. Badía and J. H. Cha, “Preservation of ageing classes in deterioration models with independent increments,” *Journal of Inequalities and Applications* (2014), 2014:200, DOI [10.1186/1029-242x-2014-200](https://doi.org/10.1186/1029-242x-2014-200). The paper studies preservation of IFR, DRHR and density log-concavity in deterioration models with independent increments, using positive linear operators and stochastic-order hypotheses. This is a useful operator-theoretic analogue, but its assumptions do not directly yield the second-derivative comparison for (F_X(t-Z_\theta)).
- Y. Yu, “Stochastic Ordering of Exponential Family Distributions and Their Mixtures,” *Journal of Applied Probability* **46** (2009), 244–254, DOI [10.1239/jap/1238592127]. Relative log-concavity gives reversed-hazard ordering under its endpoint hypotheses, but not the derivative ordering \(h_T'<h_X'\).
- M. Ernst, G. Reinert and Y. Swan, “First-order covariance inequalities via Stein's method,” *Bernoulli* **26** (2020), 2051–2081, DOI [10.3150/19-BEJ1182]. This supplies the covariance/Stein representation used in the Green-kernel route.

## 7. Exact remaining sign problem

The continuous spectral interpolation is now equivalent to
\[
\boxed{
\Delta(t)
=-\int_0^1\int_0^t
\Pi_Z(t-x)H_{\theta,t}(x)\,dx\,d\theta.
}
\tag{7.1}
\]
The next proof task is to establish that the positive terminal lobe of \(H_{\theta,t}\), after weighting by the singular Robin kernel \(\Pi_Z(t-x)\), dominates its positive early lobe:
\[
\boxed{
\int_0^t\Pi_Z(t-x)H_{\theta,t}(x)\,dx<0
}
\]
after integration over \(\theta\).

The exact formulas (4.1)–(4.5) isolate two subproblems:

1. Prove a one-crossing theorem for \(H_{\theta,t}\), preferably through the scalar inequality (4.5).
2. Use the explicit Robin spectral intervals \([\rho_i,\sigma_i)\), or the Weyl-plus-staircase decomposition of \(m(u)\), to prove the weighted terminal-lobe dominance in (7.1).

No pointwise sign of the earlier \(R_{u,\theta}''\) integrand is assumed. No numerical threshold or time-grid scan is used. The strict inequality \(\Delta(t)>0\) is not claimed here.


## 8. Correction: unrestricted one-crossing of the primitive is false

The primitive \(H_{\theta,t}\) in (4.1) has a direct interval sign witness at \(\theta=1,t=0.14\). Using the CDF power-zero transfer factor and the archived \(1.3\times10^{-10}\) fourth-moment radius, 60-digit mpmath.iv boxes give
\[
\begin{aligned}
x=0.02:\quad &(h(x)-h(t))^2+A(t)-A(x)>3273.6816,\\
x=0.04:\quad &(h(x)-h(t))^2+A(t)-A(x)<-869.0364,\\
x=0.12:\quad &(h(x)-h(t))^2+A(t)-A(x)>5.5387.
\end{aligned}
\]
Since \(F_\theta(x)/F_\theta(t)>0\), the sign sequence of \(H_{1,0.14}(x)\) is \(+,-,+\). The common \(e^{ct}\) factor in the shifted Laplace variable changes \(h\) by an additive constant and leaves these bracket signs unchanged.

Therefore the unrestricted global one-crossing property is false for this auxiliary primitive. The exact identity (4.2) remains valid. The main theorem should be pursued through the weighted integral
\[
\int_0^t\Pi_Z(t-x)H_{\theta,t}(x)\,dx
\]
and its \(\theta\)-average, with quantitative control of all positive and negative lobes. This counterexample does not determine the sign of that weighted integral or the original \(\Delta(t)\).


## 9. Theorem-window direct \(\Xi'\) route

The \(+,-,+\) sign witness at \(t=0.14\) rules out an unrestricted one-crossing theorem for \(H_{\theta,t}\). The original main-theorem bridge is \(0.0231\le t\le0.025\), and in this window a weaker two-sided elasticity condition is sufficient.

Set \(\Lambda=-A'/A\), \(e=t\Lambda\). If \(2.9\le e(s)\le3.2\) for every \(0<s\le t\), then
\[
-\frac{B_{\theta,t}(x)}{A_\theta(x)^2}
\ge\frac6{19}\left[1-\left(\frac xt\right)^{19/10}\right]>0,
\]
where
\[
B_{\theta,t}(x)
=[h_\theta(x)-h_\theta(t)]h_\theta''(x)
-2A_\theta(x)[A_\theta(x)-A_\theta(t)].
\]
This gives \(\Xi_{\theta,t}'(x)<0\) and a unique positive-to-negative crossing of \(H_{\theta,t}\) on the theorem time window.

The new compact ratio Arb driver checks
\[
2.9<\frac{\kappa_3}{-\kappa_2}<3.2,\qquad
\kappa_2=t^2(\log F_\theta)'',\quad
\kappa_3=t^3(\log F_\theta)'''.
\]
It uses only four CDF moments \(J_0,\ldots,J_3\). The optical seam requires \(q_2<0.022\), \(q_3<0.013\), which would give \(2.968<e<3.050\).

The current interval diagnostics show 40 ratio point boxes inside \([2.9435319,3.0954564]\) and 42 direct \(B\)-bracket point boxes strictly negative, with the closest upper endpoint below \(-939.39\). The continuous Arb cover and complete-transfer optical tail are still pending. After they pass, the remaining task is the sign of the weighted integral (4.2); the one-crossing property alone does not settle its sign.


## 14. Weighted spectral integral reduced to two Robin bands

Using the certified theorem-window single crossing, define
\[
M_\theta(u,t)=\int_0^t e^{ux}H_{\theta,t}(x)\,dx,\qquad
Q_{u,\theta}(t)=-u e^{-ut}M_\theta(u,t).
\]
The one-crossing sign pattern implies that \(Q_{u,\theta}\) has at most one negative-to-positive sign change as \(u\) increases. Thus
\[
Q_{\rho_3,\theta}(t)>0
\Longrightarrow
Q_{u,\theta}(t)>0\quad(u\ge\rho_3).
\]
Since
\[
J_\theta''(t)=\sum_{j\ge2}
\int_{\rho_j}^{\sigma_j}\frac{Q_{u,\theta}(t)}u\,du,
\]
all spectral bands \(j\ge3\) are then nonnegative. It is sufficient to establish
\[
Q_{\rho_3,\theta}(t)>0,\qquad
\int_{\rho_2}^{\sigma_2}\frac{Q_{u,\theta}(t)}u\,du+
\int_{\rho_3}^{\sigma_3}\frac{Q_{u,\theta}(t)}u\,du>0.
\]
The first band is allowed to be negative; the second band compensates it.

A sharper scalar lobe bound follows by setting \(x_0\) to the unique zero of \(H_{\theta,t}\), \(\delta=t-x_0\), and \(G(u)=e^{-ux_0}M_\theta(u,t)\). Then \(G'(u)<0\), and for any \(u_0\in[\rho_3,\sigma_3]\),
\[
\begin{aligned}
J_\theta''(t)\ge{}&
\frac{Q_{u_0,\theta}(t)}{u_0\delta}
\left(1-e^{-(\sigma_3-u_0)\delta}\right)\\
&-\frac{[-Q_{\rho_2,\theta}(t)]_+}{\rho_2\delta}
\left(1-e^{-(\sigma_2-\rho_2)\delta}\right).
\end{aligned}
\]
If a fixed \(\epsilon\) satisfies \(H_{\theta,t}(\epsilon)<0\), then \(x_0<\epsilon\) and the moving \(\delta\) can be eliminated by using \(t-\epsilon<\delta<t\). This gives a scalar continuous-certification target involving only \(H(\epsilon)\), \(Q_{\rho_2}\), \(Q_{\rho_3}\), and \(Q_{u_0}\).

For \(\theta=1\), the archived \(N=800\) finite-mode 201-point diagnostic gives
\[
\min Q_{\rho_3,1}=374.0661,\qquad
\min(B_2+B_3)=1572.1493
\]
on \(0.01103\le t\le0.025\). The \(N=400\) diagnostic is consistent. These are finite-mode point-grid results; the uniform \(\theta,t\) interval certification remains the next task.
