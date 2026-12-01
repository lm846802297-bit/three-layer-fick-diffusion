# A score-convexity criterion for convexity of the reverse hazard

## 1. The target

For the \(X_c\) density \(f\), write
\[
F(t)=\int_0^t f(u)\,du,\qquad
h(t)=\frac{f(t)}{F(t)},\qquad
q(t)=(\log f(t))'.
\]
The identity
\[
\boxed{
\frac{h''(t)}{h(t)}
=q'(t)+(h(t)-q(t))(2h(t)-q(t))
}
\tag{1.1}
\]
follows by differentiating \(h'=h(q-h)\).

The direct positivity problem \(h''>0\) is therefore a competition between the negative score curvature \(q'\) and the positive gap term. The following lemma gives a clean sufficient condition for that competition.

## 2. Score-convexity lemma

**Lemma.** Suppose \(f\in C^3(0,\infty)\), \(f>0\), \(f(0+)=0\), and, for a fixed \(t>0\),
\[
q'(t)<0,\qquad q''(u)\ge0\quad(0<u<t).
\tag{2.1}
\]
Then
\[
\boxed{h''(t)\ge0.}
\tag{2.2}
\]

If instead \(q'(t)\ge0\) and \(q(t)\le0\), then \(h''(t)>0\) immediately from (1.1), provided \(h(t)>0\).

### Proof

Since \(q''\ge0\), the score \(q\) is convex on \((0,t)\). Put
\[
a=-q'(t)>0.
\]
The tangent-line inequality for a convex function gives, for \(0<u<t\),
\[
q(u)\ge q(t)+a(t-u).
\]
Consequently,
\[
\begin{aligned}
\frac{F(t)}{f(t)}
&=\int_0^t\exp\left(-\int_u^tq(v)\,dv\right)du\\
&\le\int_0^\infty
\exp\left[-q(t)x-\frac{a x^2}{2}\right]dx
=:I.
\end{aligned}
\]
Set \(r=I^{-1}\). Then \(h(t)\ge r\).

Also, \(q\) is decreasing on \((0,t)\), and \(f(0+)=0\), so
\[
h(t)=\frac1{F(t)}\int_0^tq(u)f(u)\,du\ge q(t).
\]
The Gaussian integral above satisfies \(r>q(t)\). Since
\[
x\longmapsto (x-q)(2x-q)
\]
is increasing for \(x\ge q\), it remains to show
\[
(r-q)(2r-q)\ge a.
\tag{2.3}
\]

To prove (2.3), scale \(y=\sqrt a\,x\), \(z=q/\sqrt a\), and define
\[
J(z)=\int_0^\infty e^{-zy-y^2/2}\,dy,\qquad
m(z)=J(z)^{-1}.
\]
Then \(r=\sqrt a\,m(z)\). Let \(Y\) have density
\[
g_z(y)=J(z)^{-1}e^{-zy-y^2/2},\qquad y>0.
\]
Integration by parts yields
\[
\mathbb E Y=m-z,\qquad
\mathbb E Y^2=1-z(m-z).
\]
Thus
\[
(m-z)(2m-z)
=1-\operatorname{Var}(Y)+(\mathbb EY)^2.
\]
The density \(g_z\) is log-concave on the positive half-line. Every log-concave nonnegative random variable satisfies
\[
\operatorname{Var}(Y)\le(\mathbb EY)^2.
\]
For completeness, its survival function is log-concave, so its mean residual life \(M(u)\) is decreasing. Hence
\[
\begin{aligned}
\frac12\mathbb E[Y^2]
&=\int_0^\infty u\,\Pr(Y>u)\,du\\
&=\int_0^\infty\Pr(Y>v)M(v)\,dv\\
&\le M(0)\int_0^\infty\Pr(Y>v)\,dv
=(\mathbb EY)^2.
\end{aligned}
\]
It follows that \((m-z)(2m-z)\ge1\), which is exactly (2.3) after rescaling.

Finally, (1.1), \(q'(t)=-a\), and \(h(t)\ge r\) give
\[
\frac{h''(t)}{h(t)}
=-a+(h-q)(2h-q)
\ge-a+(r-q)(2r-q)\ge0.
\]
This proves the lemma. \(\square\)

## 3. A global sufficient shape condition

The lemma gives a concise route to \(h''\ge0\). It is enough to establish that the density score \(q=(\log f)'\) has the following shape:

- \(q'(t)<0\) on an initial interval, and \(q''(t)\ge0\) throughout that interval;
- after \(q'\) becomes nonnegative, \(q(t)\le0\).

Equivalently, the score decreases convexly to a negative minimum and then increases while remaining negative. Under this condition, \(h''(t)\ge0\) everywhere.

This is a weaker and more structured target than directly estimating
\[
H_X=f_X''F_X^2-3f_Xf_X'F_X+2f_X^3.
\]
It also avoids any need to locate the zero of \(\psi_X'\).

## 4. Why this may fit the Robin hitting-time law

The short-time transfer-matrix asymptotic is
\[
f_X(t)\sim C_Xt^{-5/2}e^{-a/t},
\qquad a=\frac{d_X^2}{4},\quad d_X=\frac7{22}.
\]
Therefore
\[
q(t)=\frac{a}{t^2}-\frac{5}{2t}+O(1),
\]
\[
q'(t)=-\frac{2a}{t^3}+\frac{5}{2t^2}+O(t^{-1})<0,
\]
\[
q''(t)=\frac{6a}{t^4}-\frac{5}{t^3}+O(t^{-2})>0
\]
for sufficiently small \(t\). Thus the score-convexity hypothesis is valid near the optical endpoint.

At late times, the first two poles give
\[
f_X(t)=B_2e^{-\eta_2t}+B_3e^{-\eta_3t}+\cdots,
\qquad 0<\eta_2<\eta_3,\quad B_2,B_3>0.
\]
Consequently \(q(t)\to-\eta_2<0\) and \(q'(t)>0\) for sufficiently large \(t\). In that region (1.1) gives \(h''>0\) directly.

The fixed \\(\\kappa=4\\) three-layer benchmark now satisfies this score-shape condition: the fourth-order optical estimate proves the short-time interval, the 2161-box Hankel certificate proves the compact middle interval, and the first-pair dominance certificate proves the late-time sign. The complete benchmark conclusion is recorded in Section 8.

## 5. Relation to existing first-passage theory

Jedidi and Simon, *Diffusion Hitting Times and the Bell-Shape* (2015), arXiv:1503.08549, prove that conditional hitting-time densities of generalized diffusions are bell-shaped when the speed measure has infinitely many increase points between the endpoints. Their proof uses Yamazato's factorization into a sum of independent exponentials and a completely monotone density.

This is closely related to the factorized spectral structure of the Robin hitting-time law. Bell-shape gives exact sign-change information for every derivative of \(f_X\), but it does not by itself imply the score-convexity condition \(q''\ge0\) wherever \(q'<0\). That extra inequality is the precise missing bridge.

Keilson (1971), *Log-concavity and log-convexity in passage time densities of diffusion and birth-death processes*, J. Appl. Probab. 8, 391–398, is also relevant to the initial log-concave and late log-convex regimes. Neither result is being cited as an already-proved reverse-hazard convexity theorem.

## 6. Consequence for the original renewal inequality

Once the score-shape condition is certified, the lemma gives
\[
h_X''(t)\ge0,\qquad h_X'(t)\le0.
\]
The exact comparison, however, is
\[
\boxed{
h_X'(t)-h_T'(t)
=\int_0^t w_t(u)h_X''(u)\,du
-\operatorname{Var}_{\pi_t}(h_X(U_t)).
}
\]
Equivalently, the variance is the positive-kernel quadratic form
\[
\operatorname{Var}_{\pi_t}(h_X(U_t))
=\iint_{[0,t]^2}K_t(u,v)A_X(u)A_X(v)\,du\,dv.
\]
Therefore \(h_X''\ge0\) alone does not close the renewal inequality.

It does provide a useful input to the Brascamp–Lieb estimate. On a time interval where
\[
C_Z(s)=-(\log f_Z(s))''>0,
\]
the conditional density proportional to \(F_X(u)f_Z(t-u)\) has potential curvature \(A_X(u)+C_Z(t-u)\), and
\[
\boxed{
h_X'(t)-h_T'(t)\ge
\mathbb E_{\pi_t}\left[
\frac{A_X(U_t)C_Z(t-U_t)}
{A_X(U_t)+C_Z(t-U_t)}
\right]-A_X(t).
}
\]
The score-shape lemma supplies \(A_X\ge0\) and the curvature information needed by this route. The remaining proof is the strict middle-time harmonic-curvature comparison, not a direct consequence of \(h_X''\ge0\).

The corrected proof architecture is therefore
\[
\text{score shape of }f_X
\Longrightarrow h_X''\ge0
\Longrightarrow \text{Brascamp--Lieb variance absorption}
\Longrightarrow h_T'<h_X',
\]
with the middle-time inequality as a separate required step.


## 7. Exploratory score-shape map for the \(\kappa=4\) benchmark

A 100-mode, 60-digit exact-characteristic-residue exploration was performed after deriving the lemma. It finds
\[
\begin{aligned}
q(t)=0 &: \quad t\approx0.0108319454314756,\\
q'(t)=0 &: \quad t\approx0.0230992887972393,\\
q''(t)=0 &: \quad t\approx0.0314067259200517.
\end{aligned}
\]
At the candidate score minimum,
\[
q\approx-45.66486754,\qquad q''\approx1.1738074\times10^5.
\]
Thus the numerical ordering is
\[
0<t_{\rm mode}<t_{\rm score\ min}<t_{q''=0}.
\]
The score is decreasing and convex up to its negative minimum; after that minimum it increases while remaining negative. An 800-point logarithmic scan found no violation of this pattern. The candidate \(q'\)-root is stable to the displayed precision with 60, 80 and 100 residue modes.

These are exploratory values, not interval enclosures. In particular, the scan does not certify \(q''>0\) on the entire interval or \(q'>0\) on the entire late-time half-line.

The next rigorous target is now sharply specified:
\[
\boxed{
q''(t)>0\quad(0<t<t_c),\qquad
q'(t)>0\quad(t>t_c),\qquad
q(t_c)<0,
}
\]
with \(t_c\) isolated near \(0.0230993\). The short-time part must be obtained from a differentiated reflection-path remainder; the compact middle part can use the exact-residue interval machinery; the late part can use first-two-pole dominance and a differentiated spectral-tail bound.


## 8. Application to the fixed three-layer Robin benchmark

The model-specific score-shape condition has now been established by three complementary certificates:

1. The analytic short-time transfer-matrix estimate proves \(q_X''>0\) on \((0,0.0015]\).
2. The 2,161-box spectral Taylor certificate proves \(q_X''>0\) on \([0.0015,0.0231]\).
3. The Q2 bridge and first-pair dominance certificate proves \(q_X'>0\) on \([0.0231,\infty)\), with \(q_X(0.0231)<0\).

The short-time asymptotic gives \(q_X'<0\) near zero. Thus \(q_X'\) has exactly one zero before \(0.0231\); at that zero \(q_X<0\). The lemma applies and yields
\[
\boxed{h_X''(t)\ge0,\qquad t>0.}
\]
This is a benchmark-specific conclusion for the stated \(\kappa=4\) geometry. The original renewal inequality still requires the independent Brascamp--Lieb harmonic-curvature comparison.
