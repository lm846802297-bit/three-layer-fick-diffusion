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
