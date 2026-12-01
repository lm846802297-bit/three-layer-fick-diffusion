# Renewal-convolution identity for the Robin interpolation density and its Lévy density

## 1. Exact convolution identity

Let
\[
\widehat f_\theta(s)=e^{-\theta\phi_Z(s)},\qquad
\phi_Z(s)=\int_0^\infty(1-e^{-sx})\Pi_Z(x)\,dx,
\]
and define the compensated Lévy kernel
\[
\Lambda_Z(x)=x\Pi_Z(x).
\]
Then
\[
\widehat{\Lambda_Z}(s)
=\int_0^\infty e^{-sx}x\Pi_Z(x)\,dx
=\phi_Z'(s).
\]
Differentiating the Laplace transform,
\[
-\widehat f_\theta'(s)
=\theta\phi_Z'(s)e^{-\theta\phi_Z(s)}
=\theta\widehat{\Lambda_Z}(s)\widehat f_\theta(s).
\]
Since \(-\widehat f_\theta'\) is the Laplace transform of \(t f_\theta(t)\), uniqueness of Laplace transforms gives
\[
\boxed{
t f_\theta(t)=\theta(\Lambda_Z*f_\theta)(t)
=\theta\int_0^t\Lambda_Z(t-s)f_\theta(s)\,ds.
}
\tag{1.1}
\]
This is exact for every \(t>0\) and \(0<\theta\le1\). It uses the finite compensated kernel \(\Lambda_Z=x\Pi_Z\), not the non-integrable Lévy density \(\Pi_Z\) itself.

## 2. Exact score and density-ratio representations

Since the Robin optical endpoint gives \(f_\theta(0+)=0\), differentiating the convolution in (1.1) by placing the derivative on \(f_\theta\) yields
\[
(\Lambda_Z*f_\theta)'(t)
=(\Lambda_Z*f_\theta')(t).
\]
Dividing by (1.1),
\[
\boxed{
q_\theta(t)+\frac1t
=
\frac{\int_0^t\Lambda_Z(t-s)f_\theta(s)q_\theta(s)\,ds}
{\int_0^t\Lambda_Z(t-s)f_\theta(s)\,ds}.
}
\tag{2.1}
\]
Thus \(q_\theta(t)+1/t\) is an exact conditional average of the earlier score values.

Define the probability measure
\[
\boxed{
\mathsf P_{t,\theta}(ds)
=
\frac{f_\theta(s)\Lambda_Z(t-s)}
{(\Lambda_Z*f_\theta)(t)}\,ds,
\qquad 0<s<t.
}
\tag{2.2}
\]
Then
\[
q_\theta(t)+\frac1t
=\mathbb E_{\mathsf P_{t,\theta}}[q_\theta(S)].
\tag{2.3}
\]

Because \(\Pi_Z(t)=\Lambda_Z(t)/t\),
\[
\frac{f_\theta(t)}{\Pi_Z(t)}
=\theta\frac{(\Lambda_Z*f_\theta)(t)}{\Lambda_Z(t)}.
\]
Consequently,
\[
\boxed{
\left(\log\frac{f_\theta}{\Pi_Z}\right)'(t)
=q_\theta(t)+\frac1t-\frac{\Lambda_Z'(t)}{\Lambda_Z(t)}
=\mathbb E_{\mathsf P_{t,\theta}}q_\theta(S)
-\frac{\Lambda_Z'(t)}{\Lambda_Z(t)}.
}
\tag{2.4}
\]
The zero-motion condition from the preceding note is therefore exactly the positivity of the derivative of the renewal ratio \((\Lambda_Z*f_\theta)/\Lambda_Z\).

## 3. Specialization at the curvature switch

Let \(z_\theta\) be a simple curvature zero:
\[
q_\theta'(z_\theta)=0,\qquad
q_\theta'(s)<0\quad(0<s<z_\theta).
\]
Then \(q_\theta\) is strictly decreasing on \((0,z_\theta)\), so
\[
q_\theta(s)>q_\theta(z_\theta)
\quad\text{for }0<s<z_\theta.
\]
Using (2.3),
\[
\boxed{
q_\theta(z_\theta)+\frac1{z_\theta}
=\mathbb E_{\mathsf P_{z_\theta,\theta}}q_\theta(S)
>q_\theta(z_\theta).
}
\tag{3.1}
\]
The zero-motion score gap can be written in the exact forms
\[
\boxed{
\begin{aligned}
q_\theta(z_\theta)-(\log\Pi_Z)'(z_\theta)
&=\mathbb E_{\mathsf P_{z_\theta,\theta}}q_\theta(S)
-\frac{\Lambda_Z'(z_\theta)}{\Lambda_Z(z_\theta)}\\
&=\left.
\frac{d}{dt}\log\frac{(\Lambda_Z*f_\theta)(t)}
{\Lambda_Z(t)}\right|_{t=z_\theta}.
\end{aligned}
}
\tag{3.2}
\]
This is the renewal-ratio formulation of the one-point zero-motion criterion.

The representation (3.2) does not by itself fix the sign: it compares a conditional average of the score with the logarithmic slope of the completely monotone kernel \(\Lambda_Z\). It does, however, replace the singular Lévy-density comparison by a finite convolution probability.

## 4. Curvature of the renewal ratio at the switch

There is a further exact local identity. Let
\[
K_\theta(t)=(\Lambda_Z*f_\theta)(t)
=\frac{t f_\theta(t)}{\theta}.
\]
Then
\[
(\log K_\theta)'=q_\theta+\frac1t,
\qquad
(\log K_\theta)''
=q_\theta'-\frac1{t^2}.
\]
At \(t=z_\theta\), \(q_\theta'(z_\theta)=0\), so
\[
(\log K_\theta)''(z_\theta)=-\frac1{z_\theta^2}.
\]
The kernel \(\Lambda_Z\) is a non-degenerate Laplace mixture:
\[
\Lambda_Z(t)=\int_{\rho_2}^\infty e^{-ut}m(u)\,du,
\]
hence
\[
(\log\Lambda_Z)''(t)
=\operatorname{Var}_{\widetilde\nu_t}(U)>0,
\qquad
\widetilde\nu_t(du)=
\frac{m(u)e^{-ut}}{\Lambda_Z(t)}du.
\]
Therefore
\[
\boxed{
\left(\log\frac{f_\theta}{\Pi_Z}\right)''(z_\theta)
=
-\frac1{z_\theta^2}
-\operatorname{Var}_{\widetilde\nu_{z_\theta}}(U)
<0.
}
\tag{4.1}
\]
So the log density ratio is strictly concave at every simple curvature switch. The unresolved zero-motion question is the sign of its first derivative there, while its second derivative is already known exactly and is strictly negative.

## 5. Literature and reusable structure

The identity (1.1) is the density-level form of the standard Thorin/GGC relation
\[
\phi_Z'(s)=\widehat{\Lambda_Z}(s).
\]
The following sources provide the relevant framework:
- L. Bondesson, “Densities of Generalized Gamma Convolutions,” *Lecture Notes in Statistics* (1992), DOI [10.1007/978-1-4612-2948-3_4](https://doi.org/10.1007/978-1-4612-2948-3_4).
- A. Kuznetsov, “On Free Regular and Bondesson Convolution Semigroups,” *Journal of Theoretical Probability* (2019), DOI [10.1007/s10959-019-00909-w](https://doi.org/10.1007/s10959-019-00909-w).
- L. Bondesson, “Generalized Gamma Convolutions and Complete Monotonicity,” *Probability Theory and Related Fields* 78 (1990), 379–393, DOI [10.1007/BF01277981](https://doi.org/10.1007/BF01277981).

These references explain the GGC/Thorin structure and convolution semigroups. The renewal identity (1.1), its conditional-score form (2.1)–(2.4), and the curvature-switch identity (4.1) are the specific reductions for the present Robin interpolation.

## 6. Next proof target

The remaining one-point inequality is now
\[
\boxed{
\mathbb E_{\mathsf P_{z_\theta,\theta}}q_\theta(S)
>
\frac{\Lambda_Z'(z_\theta)}{\Lambda_Z(z_\theta)}.
}
\tag{6.1}
\]
A useful equivalent form is
\[
\boxed{
\int_0^{z_\theta}
f_\theta(s)\Lambda_Z(z_\theta-s)
\left[
q_\theta(s)-\frac{\Lambda_Z'(z_\theta)}{\Lambda_Z(z_\theta)}
\right]ds>0.
}
\tag{6.2}
\]
The probability measure in (2.2) is normalized by
\[
(\Lambda_Z*f_\theta)(z_\theta)
=\frac{z_\theta f_\theta(z_\theta)}{\theta}.
\]
The score factor is strictly decreasing in \(s\) on this interval; the remaining issue is to compare its weighted mean with the spectral-tilt mean
\[
-\frac{\Lambda_Z'(z_\theta)}{\Lambda_Z(z_\theta)}
=\mathbb E_{\widetilde\nu_{z_\theta}}U.
\]

This is a finite, nonsingular conditional-mean inequality. It is the preferred next target for proving that the curvature zero moves to larger time.

## 7. Status

Established:
- exact renewal-convolution identity (1.1);
- conditional-score representation (2.1)–(2.4);
- exact zero-switch reduction (3.2);
- strict local concavity of the log density ratio at the switch, (4.1).

Open:
- the conditional-mean inequality (6.1);
- zero-pair exclusion and the full one-zero theorem for \(C_\theta\);
- the final signed-area inequality for the Green–Stein integral.

No numerical calculation, spectrum recomputation, or interval certificate was performed in this step.


## 5. A second-moment identity at the curvature switch

The same convolution identity gives more than the first score average. Since the optical endpoint also gives \(f_\theta'(0+)=0\), differentiating twice yields
\[
K_\theta''(t)=(\Lambda_Z*f_\theta'')(t),
\qquad K_\theta=\Lambda_Z*f_\theta.
\]
Consequently, under the probability law \(\mathsf P_{t,\theta}\) in (2.2),
\[
\boxed{
\mathbb E_{\mathsf P_{t,\theta}}
\left[q_\theta'(S)+q_\theta(S)^2\right]
=
q_\theta'(t)+q_\theta(t)^2+\frac{2q_\theta(t)}t.
}
\tag{5.1}
\]
Combining this with (2.3) gives the exact variance formula
\[
\boxed{
\operatorname{Var}_{\mathsf P_{t,\theta}}(q_\theta(S))
=
q_\theta'(t)-\mathbb E_{\mathsf P_{t,\theta}}q_\theta'(S)
-\frac1{t^2}.
}
\tag{5.2}
\]
At the curvature switch \(t=z_\theta\), \(q_\theta'(z_\theta)=0\) and \(C_\theta=-q_\theta'\), so
\[
\boxed{
\mathbb E_{\mathsf P_{z_\theta,\theta}}C_\theta(S)
=
\operatorname{Var}_{\mathsf P_{z_\theta,\theta}}(q_\theta(S))
+\frac1{z_\theta^2}
>
\frac1{z_\theta^2}.
}
\tag{5.3}
\]
This is a quantitative lower bound on the average positive curvature over the pre-switch interval, under the renewal conditional law. It is a consequence of the exact convolution identity, not an independent estimate.

## 6. Reformulated zero-motion target

Write
\[
M_\Lambda(t)=-\frac{\Lambda_Z'(t)}{\Lambda_Z(t)}
=\mathbb E_{\widetilde\nu_t}U
\ge\rho_2,
\qquad
\widetilde\nu_t(du)=\frac{m(u)e^{-ut}}{\Lambda_Z(t)}du.
\]
The zero-motion score difference (3.2) is
\[
\boxed{
q_\theta(z_\theta)-(\log\Pi_Z)'(z_\theta)
=
\mathbb E_{\mathsf P_{z_\theta,\theta}}q_\theta(S)
+M_\Lambda(z_\theta).
}
\tag{6.1}
\]
Thus the sufficient condition \(z_\theta'>0\) is
\[
\boxed{
\mathbb E_{\mathsf P_{z_\theta,\theta}}q_\theta(S)
>-M_\Lambda(z_\theta).
}
\tag{6.2}
\]
A simpler, stronger sufficient condition is
\[
\mathbb E_{\mathsf P_{z_\theta,\theta}}q_\theta(S)>-\rho_2.
\tag{6.3}
\]
Equation (5.3) supplies a second-moment constraint on the same conditional law. A possible route is to combine that curvature lower bound with a one-sided bound on the score profile \(q_\theta(s)\), thereby controlling the conditional mean in (6.2).

The variance identity alone does not determine the sign of the mean in (6.2); a separate score-envelope estimate is still required.
