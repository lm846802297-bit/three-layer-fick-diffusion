# Robin Green-kernel zero location: exact score-cut covariance identity

## 1. Setup

Fix \(t,\theta\), and write
\[
p(u)=\frac{F_X(u)f_{Z_\theta}(t-u)}{F_\theta(t)},\qquad
P(u)=\int_0^u p(v)\,dv,\qquad 0<u<t.
\]
Let
\[
C_\theta(s)=-(\log f_{Z_\theta}(s))'',\qquad
\ell_\theta(s)=(\log f_{Z_\theta}(s))'.
\]
The Green transform in probability coordinates is
\[
w(x)=\int_0^1G(x,y)c(y)\,dy,\quad
G(x,y)=\min(x,y)[1-\max(x,y)],
\]
with
\[
c(P(u))=\frac{C_\theta(t-u)}{p(u)}.
\]
Equivalently,
\[
w(P(a))
=(1-P(a))\int_0^aP(u)C_\theta(t-u)\,du
+P(a)\int_a^t[1-P(u)]C_\theta(t-u)\,du.
\tag{1.1}
\]

## 2. Integration by parts

Since
\[
C_\theta(t-u)
=-\ell_\theta'(t-u)
=\frac{d}{du}\ell_\theta(t-u),
\]
the first moment in (1.1) is
\[
\begin{aligned}
M_-(a)
&=\int_0^aP(u)C_\theta(t-u)\,du\\
&=P(a)\ell_\theta(t-a)
-\int_0^a p(u)\ell_\theta(t-u)\,du.
\end{aligned}
\tag{2.1}
\]
For the second moment,
\[
\begin{aligned}
M_+(a)
&=\int_a^t[1-P(u)]C_\theta(t-u)\,du\\
&=-(1-P(a))\ell_\theta(t-a)
+\int_a^t p(u)\ell_\theta(t-u)\,du.
\end{aligned}
\tag{2.2}
\]
The terminal boundary term vanishes:
\[
\lim_{u\uparrow t}[1-P(u)]\ell_\theta(t-u)=0,
\]
because the Robin optical small-time factor of \(f_{Z_\theta}(s)\) is exponentially flat as \(s\downarrow0\), whereas its logarithmic derivative grows only polynomially.

Put \(x=P(a)\). Substituting (2.1)--(2.2) into (1.1), the two boundary terms involving \(\ell_\theta(t-a)\) cancel exactly. Hence
\[
\boxed{
w(P(a))
=x\int_a^t p(u)\ell_\theta(t-u)\,du
-(1-x)\int_0^a p(u)\ell_\theta(t-u)\,du.
}
\tag{2.3}
\]
The conditional score identity gives
\[
h_\theta(t)=\int_0^t p(u)\ell_\theta(t-u)\,du.
\]
Consequently
\[
\boxed{
w(P(a))
=xh_\theta(t)-\int_0^a p(u)\ell_\theta(t-u)\,du.
}
\tag{2.4}
\]

## 3. Conditional-mean and covariance forms

Let
\[
\mu_-(a)=\mathbb E[\ell_\theta(t-U)\mid U<a],
\qquad
\mu_+(a)=\mathbb E[\ell_\theta(t-U)\mid U>a],
\]
where \(U\) has density \(p\). Since
\[
\Pr(U<a)=x,\qquad \Pr(U>a)=1-x,
\]
equation (2.3) becomes
\[
\boxed{
w(P(a))
=x(1-x)[\mu_+(a)-\mu_-(a)].
}
\tag{3.1}
\]
Equivalently, with \(I_a=\mathbf1_{\{U>a\}}\),
\[
\boxed{
w(P(a))
=\operatorname{Cov}\bigl(I_a,\ell_\theta(t-U)\bigr).
}
\tag{3.2}
\]
This is the desired zero-location identity: the Green transform evaluated at any probability cut is exactly the covariance between crossing that cut and the delayed-process score.

For the base-score turning point \(a=u_\psi\), where \(\psi_X'(u_\psi)=0\), let \(x_\psi=P(u_\psi)\). Then
\[
\boxed{
w(x_\psi)
=x_\psi(1-x_\psi)
\left[
\mathbb E(\ell_\theta(t-U)\mid U>u_\psi)
-\mathbb E(\ell_\theta(t-U)\mid U<u_\psi)
\right].
}
\tag{3.3}
\]
Therefore:
- \(w(x_\psi)>0\) iff the delayed-process score has the larger conditional mean to the right of the cut;
- \(w(x_\psi)<0\) iff that conditional mean is smaller;
- equality means the Green-transform zero and the base-score zero coincide, provided each has a unique zero.

## 4. Immediate special case and the Robin curvature switch

If \(C_\theta(s)>0\) for all \(0<s<t\), then
\[
\frac{d}{du}\ell_\theta(t-u)=C_\theta(t-u)>0.
\]
Thus \(u\mapsto\ell_\theta(t-u)\) is strictly increasing, so
\[
\mu_+(a)>\mu_-(a)
\]
for every interior cut \(a\), and
\[
w(P(a))>0.
\]
This recovers the positive-Green-kernel early-time result directly from the score-cut covariance identity.

For the endpoint \(Z_c\), the curvature changes sign once at \(z_*\). When \(t>z_*\), the function
\[
g_t(u)=\ell_Z(t-u)
\]
decreases on \(0<u<t-z_*\) and increases on \(t-z_*<u<t\): it is U-shaped. The sign of (3.3) is then not determined by the one-turning-point property alone. It is a weighted conditional-mean comparison, and the two conditional means must be bounded quantitatively.

## 5. Application to the interpolation score derivative

The exact Green representation is
\[
\psi_\theta'(t)=\int_0^1\Psi'(x)w(x)\,dx,\qquad
\Psi(x)=\psi_X(P^{-1}(x)).
\]
If \(\Psi'\) changes sign once at \(x_\psi=P(u_\psi)\), then (3.3) gives the sign of \(w\) at precisely the point where the integrand changes sign. This determines the ordering of the two zero locations whenever \(w\) itself has one negative-to-positive crossing.

It does not alone establish the sign of the full integral: after the zero ordering is known, the mismatch interval still requires the positive-versus-negative area estimate (4.1) of the Green-kernel Dirichlet note.

## 6. Fixed next estimate

For \(t>z_*\), the remaining model-specific object is
\[
D_t(a)=
\mathbb E[\ell_Z(t-U)\mid U>a]
-\mathbb E[\ell_Z(t-U)\mid U<a],
\]
with
\[
U\sim p_{t,\theta}.
\]
At \(a=u_\psi\), prove a strict sign or a quantitative lower bound for \(D_t(a)\). The Robin spectral representation of \(\ell_Z\), together with the exact conditional density \(p\), is the appropriate input. The U-shaped curvature profile means a generic monotonicity argument is insufficient.

No numerical scan, spectral recomputation, or sign claim for \(D_t(u_\psi)\) is made here.


## 7. The cut-covariance derivative is a centered score

For fixed \(t,\theta\), abbreviate
\[
g(a)=\ell_\theta(t-a),\qquad
h=h_\theta(t)=\int_0^t p(u)g(u)\,du,
\]
and
\[
H(a)=w(P(a))
=P(a)h-\int_0^a p(u)g(u)\,du.
\]
Differentiating this exact expression gives the additional identity
\[
\boxed{
H'(a)=p(a)[h-g(a)].
}
\tag{7.1}
\]
Thus the derivative of the Green transform at a probability cut is the conditional density times the difference between the global mean score and the score at the cut.

Since
\[
g'(a)=C_\theta(t-a),
\]
the Robin curvature sign pattern controls the critical points of \(H\). If \(C_\theta\) is positive before one curvature zero and negative after it as a function of its own argument, then \(g(a)\) is U-shaped: it decreases until \(a=t-z_*\) and increases afterwards. The equation
\[
g(a)=h
\]
therefore has at most two solutions. Hence \(H(a)\) has at most two interior critical points.

The endpoint conditions are
\[
H(0)=H(t)=0.
\]
Together with the one-sign-change conclusion for \(w\) from the TP2 Green transform, (7.1) supplies a useful geometric description: the unique zero of \(w\), if it exists, is controlled by the cumulative signed area of the centered score \(h-g(a)\):
\[
\boxed{
H(a)=\int_0^a p(u)[h-g(u)]\,du.
}
\tag{7.2}
\]
The zero-location problem is therefore a one-dimensional centered-score balance, rather than a two-dimensional curvature integral.

At the base-score cut \(a=u_\psi\), the exact value is still the conditional-mean difference (3.3). Equation (7.1) adds its local slope:
\[
\boxed{
\frac{d}{da}w(P(a))\bigg|_{a=u_\psi}
=p(u_\psi)\left[
h_\theta(t)-\ell_\theta(t-u_\psi)
\right].
}
\tag{7.3}
\]
This can be used to bracket the Green zero from a certified value at \(u_\psi\) and a certified sign of the centered score on a short interval around it.

For \(t\le z_*\), \(g'(a)=C_\theta(t-a)>0\) for the endpoint family, so \(g\) is increasing. Its global mean \(h\) is crossed once, and \(H'\) changes from positive to negative. With \(H(0)=H(t)=0\), this gives \(H(a)>0\) in the interior, recovering the positive Green-transform regime.

For \(t>z_*\), \(g\) is U-shaped and the mean equation can have two roots. The signs of the two centered-score crossings and the cumulative balance (7.2) determine whether \(H\) has the required negative-to-positive zero. No sign of \(H(u_\psi)\) is inferred from U-shape alone.
