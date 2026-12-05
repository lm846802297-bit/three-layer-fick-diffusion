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

## 4. Curvature of the density ratio at the switch

The Lévy density has the positive spectral representation
\[
\Pi_Z(t)=\int_{\rho_2}^\infty e^{-ut}m(u)\,du,
\qquad
m(u)=\sum_{i\ge2}\mathbf1_{[\rho_i,\sigma_i)}(u)\ge0.
\]
It follows that
\[
(\log\Pi_Z)''(t)=\operatorname{Var}_{\nu_t}(U)>0,
\qquad
\nu_t(du)=\frac{m(u)e^{-ut}}{\Pi_Z(t)}du.
\]
At a curvature switch \(z_\theta\), where \(q_\theta'(z_\theta)=0\),
\[
\boxed{
\left(\log\frac{f_\theta}{\Pi_Z}\right)''(z_\theta)
=q_\theta'(z_\theta)-(\log\Pi_Z)''(z_\theta)
=-\operatorname{Var}_{\nu_{z_\theta}}(U)<0.
}
\tag{4.1}
\]
Thus the log density ratio is strictly concave at every simple curvature switch. The unresolved zero-motion question is the sign of its first derivative there.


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

Define the logarithmic slope of the Lévy density
\[
M_\Pi(t)=-\frac{\Pi_Z'(t)}{\Pi_Z(t)}
=\mathbb E_{\nu_t}U\ge\rho_2,
\qquad
\nu_t(du)=\frac{m(u)e^{-ut}}{\Pi_Z(t)}du.
\]
The zero-motion score difference is
\[
\boxed{
q_\theta(z_\theta)-(\log\Pi_Z)'(z_\theta)
=q_\theta(z_\theta)+M_\Pi(z_\theta)
=\mathbb E_{\mathsf P_{z_\theta,\theta}}q_\theta(S)
-\frac1{z_\theta}+M_\Pi(z_\theta).
}
\tag{6.1}
\]
Hence the one-point sufficient condition for \(z_\theta'>0\) is
\[
\boxed{
\mathbb E_{\mathsf P_{z_\theta,\theta}}q_\theta(S)
>\frac1{z_\theta}-M_\Pi(z_\theta).
}
\tag{6.2}
\]
The support bound \(M_\Pi\ge\rho_2\) gives the weaker sufficient condition
\[
\boxed{
\mathbb E_{\mathsf P_{z_\theta,\theta}}q_\theta(S)
>\frac1{z_\theta}-\rho_2.
}
\tag{6.3}
\]
The variance identity (5.3) constrains the same conditional law, but does not by itself settle the mean inequality (6.2).





## 7. Lévy class and references

The spectral representation
\[
\Pi_Z(x)=\int_{\rho_2}^{\infty}e^{-ux}m(u)\,du,\qquad m(u)\ge0,
\]
shows that the Lévy density is completely monotone. Hence \(\phi_Z\) is a complete Bernstein function and the subordinator belongs to the Bondesson class. In this model
\[
\phi_Z'(s)=\widehat{\Lambda_Z}(s)
=\int_{\rho_2}^{\infty}\frac{m(u)}{(s+u)^2}\,du.
\]
This is the derivative dictated by the Robin interval-counting representation; no Thorin–Bernstein/GGC classification is needed.

Relevant references:
- A. Kuznetsov, “On Free Regular and Bondesson Convolution Semigroups,” *Journal of Theoretical Probability* (2019), DOI [10.1007/s10959-019-00909-w](https://doi.org/10.1007/s10959-019-00909-w).
- L. Bondesson, “Classes of infinitely divisible distributions and densities,” *Zeitschrift für Wahrscheinlichkeitstheorie und Verwandte Gebiete* 57 (1981), DOI [10.1007/BF00533713](https://doi.org/10.1007/BF00533713).

The renewal identity and the conditional moment relations above are specific to the present Robin spectral family. They do not rely on a GGC assumption.


## 8. The zero-history weight is an exact conditional divided-difference moment

At \(t=z_\theta\), let \(K_\theta=\Lambda_Z*f_\theta\) and use the conditional probability law
\[
\mathsf P_{z,\theta}(ds)
=\frac{f_\theta(s)\Lambda_Z(z-s)}{K_\theta(z)}\,ds.
\]
The renewal identity gives \(K_\theta(z)=z f_\theta(z)/\theta\). Since
\(\Pi_Z(x)=\Lambda_Z(x)/x\), the history weight can be rewritten exactly:
\[
\begin{aligned}
I(r)
&=\frac1{f_\theta(z)}
\int_{z-r}^{z}
f_\theta(s)\Pi_Z(z-s)
[q_\theta(s)-q_\theta(z)]\,ds\\
&=\frac{K_\theta(z)}{f_\theta(z)}
\mathbb E_{\mathsf P_{z,\theta}}\!\left[
\frac{q_\theta(S)-q_\theta(z)}{z-S}
\mathbf1_{\{S\ge z-r\}}
\right].
\end{aligned}
\]
Thus
\[
\boxed{
I(r)=\frac z\theta
\mathbb E_{\mathsf P_{z,\theta}}\!\left[
\mathcal D_z(S)\mathbf1_{\{S\ge z-r\}}
\right],
\qquad
\mathcal D_z(s)=\frac{q_\theta(s)-q_\theta(z)}{z-s}.
}
\tag{8.1}
\]
At \(s=z\), define the continuous endpoint value
\[
\mathcal D_z(z)=-q_\theta'(z)=C_\theta(z)=0.
\]
For \(s<z\), \(\mathcal D_z(s)>0\) because \(q_\theta\) is strictly decreasing before its minimum.

In particular,
\[
\boxed{
I(z)=\frac z\theta
\mathbb E_{\mathsf P_{z,\theta}}\mathcal D_z(S).
}
\tag{8.2}
\]
This converts both the finite-time history weight and its full endpoint value into conditional expectations under the same renewal law that already satisfies the score and variance identities (2.3), (5.2), and (5.3).

The divided difference is the averaged curvature:
\[
\mathcal D_z(s)
=\frac1{z-s}\int_s^zC_\theta(v)\,dv.
\tag{8.3}
\]
Therefore, if an additional shape estimate establishes that \(C_\theta\) is decreasing on \((0,z)\), then
\[
0<\mathcal D_z(s)\le C_\theta(s),
\]
and (8.2) gives
\[
I(z)\le\frac z\theta
\mathbb E_{\mathsf P_{z,\theta}}C_\theta(S)
=\frac z\theta\left[
\operatorname{Var}_{\mathsf P_{z,\theta}}(q_\theta(S))
+\frac1{z^2}
\right].
\tag{8.4}
\]
The monotonicity of \(C_\theta\) on the full pre-switch interval is not assumed in the general theorem; (8.4) is conditional on that extra property.

For partial \(r\), equation (8.1) is a tail expectation of the positive variable \(\mathcal D_z(S)\). It gives a natural route to certified lower bounds for \(I(r)\) using conditional bin masses, while (8.2) gives an upper-bound route for \(I(z)\). Both use the same quadrature partition and avoid separately resolving the singular Lévy factor \(\Pi_Z(z-s)\).
