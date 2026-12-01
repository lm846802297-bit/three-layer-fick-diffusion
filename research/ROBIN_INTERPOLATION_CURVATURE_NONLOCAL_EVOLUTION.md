# Interpolation evolution equation for the Robin curvature \(C_\theta\)

## 1. Target

Let \(Z_\theta\) be the subordinator with
\[
\mathbb E e^{-sZ_\theta}=e^{-\theta\phi_Z(s)},\qquad
\phi_Z(s)=\int_0^\infty(1-e^{-sx})\Pi_Z(x)\,dx,
\]
and let \(f_\theta=f_{Z_\theta}\), \(q_\theta=(\log f_\theta)'\), and
\[
C_\theta(t)=-(\log f_\theta(t))''=-q_\theta'(t).
\]
The Green-factor argument needs \(C_\theta\) to have exactly one zero, with positive sign near zero and negative sign after the zero, uniformly for \(0<\theta\le1\).

The endpoint-regular score generator already established is
\[
\partial_\theta q_\theta(t)
=\frac1{f_\theta(t)}
\int_0^t f_\theta(t-x)
\frac{q_\theta(t-x)-q_\theta(t)}{x}
\Lambda_Z(x)\,dx,
\qquad \Lambda_Z(x)=x\Pi_Z(x).
\tag{1.1}
\]

## 2. Exact nonlinear nonlocal evolution equation

Set
\[
r_\theta(t,x)=\frac{f_\theta(t-x)}{f_\theta(t)},\qquad
\Delta_\theta(t,x)=q_\theta(t-x)-q_\theta(t).
\]
Then
\[
\partial_t r_\theta=r_\theta\Delta_\theta,
\qquad
\partial_t\Delta_\theta
=q_\theta'(t-x)-q_\theta'(t)
=C_\theta(t)-C_\theta(t-x).
\]
Differentiating (1.1) in \(t\), and using
\(\partial_\theta C_\theta=-\partial_t\partial_\theta q_\theta\), gives
\[
\boxed{
\partial_\theta C_\theta(t)
=\int_0^t r_\theta(t,x)\Pi_Z(x)
\left\{
C_\theta(t-x)-C_\theta(t)
-\Delta_\theta(t,x)^2
\right\}dx.
}
\tag{2.1}
\]
The endpoint terms vanish by the Robin optical suppression. The integral is finite: as \(x\downarrow0\),
\[
C_\theta(t-x)-C_\theta(t)=O(x),\qquad
\Delta_\theta(t,x)^2=O(x^2),
\]
whereas \(\Pi_Z(x)=O(x^{-3/2})\). Hence the integrand is \(O(x^{-1/2})\).

Equivalently, since
\[
\Delta_\theta(t,x)
=\int_{t-x}^t C_\theta(v)\,dv,
\]
the equation is
\[
\boxed{
\partial_\theta C_\theta(t)
=\int_0^t
\frac{f_\theta(t-x)}{f_\theta(t)}
\Pi_Z(x)
\left[
C_\theta(t-x)
-\left(\int_{t-x}^t C_\theta(v)\,dv\right)^2
-C_\theta(t)
\right]dx.
}
\tag{2.2}
\]
This is an exact nonlinear one-sided evolution in the interpolation parameter. It separates:
- a positive-history transport term \(C_\theta(t-x)\);
- a local damping term \(-C_\theta(t)\);
- a nonlinear score-gap penalty \(-(\int C_\theta)^2\).

The negative square is essential; discarding it would change the curvature evolution.

## 3. Evolution at a curvature zero

Suppose \(z_\theta\) is a simple zero with the desired orientation:
\[
C_\theta(z_\theta)=0,\qquad
\partial_t C_\theta(z_\theta)<0,\qquad
C_\theta(s)>0\quad(0<s<z_\theta).
\]
At the zero, (2.2) reduces to
\[
\boxed{
\partial_\theta C_\theta(z_\theta)
=\int_0^{z_\theta}
\frac{f_\theta(z_\theta-x)}{f_\theta(z_\theta)}
\Pi_Z(x)
\left[
C_\theta(z_\theta-x)
-\left(\int_{z_\theta-x}^{z_\theta}C_\theta(v)\,dv\right)^2
\right]dx.
}
\tag{3.1}
\]
By the implicit-function theorem,
\[
\boxed{
z_\theta'
=-\frac{\partial_\theta C_\theta(z_\theta)}
{\partial_t C_\theta(z_\theta)}.
}
\tag{3.2}
\]
Thus, if the weighted history-minus-square integral in (3.1) is positive, the unique curvature switch moves to larger time as \(\theta\) increases.

The integrand in (3.1) is not pointwise positive in general. The needed condition is the weighted inequality
\[
\boxed{
\int_0^{z_\theta}
\frac{f_\theta(z_\theta-x)}{f_\theta(z_\theta)}
\Pi_Z(x)
C_\theta(z_\theta-x)\,dx
>
\int_0^{z_\theta}
\frac{f_\theta(z_\theta-x)}{f_\theta(z_\theta)}
\Pi_Z(x)
\left(\int_{z_\theta-x}^{z_\theta}C_\theta(v)\,dv\right)^2dx.
}
\tag{3.3}
\]
This is a new scalar criterion for the direction of motion of the zero.

## 4. Small-\(\theta\) boundary condition

For each fixed \(t>0\), the one-large-jump expansion of the subordinator gives, in the (C^2_{mathrm{loc}}((0,\infty))) sense,
\[
f_\theta(t)=\theta\Pi_Z(t)+o(\theta),
\]
provided the differentiated one-large-jump remainder is uniform on compact subsets. Therefore
\[
q_\theta(t)\longrightarrow(\log\Pi_Z(t))',
\]
and
\[
C_\theta(t)\longrightarrow-(\log\Pi_Z(t))''.
\]
The Robin spectral representation is
\[
\Pi_Z(t)=\int_{\rho_2}^\infty e^{-ut}m(u)\,du,
\qquad m(u)\ge0.
\]
With
\[
\nu_t(du)=
\frac{e^{-ut}m(u)\,du}{\Pi_Z(t)},
\]
we have
\[
(\log\Pi_Z)''(t)=\operatorname{Var}_{\nu_t}(U)>0,
\]
because the spectral measure is non-degenerate. Hence
\[
\boxed{
C_\theta(t)\longrightarrow
-\operatorname{Var}_{\nu_t}(U)<0
\quad(\theta\downarrow0)
}
\tag{4.1}
\]
for every fixed \(t>0\).

For every fixed \(\theta>0\), the positive optical gap gives \(C_\theta(t)>0\) sufficiently close to \(t=0\). Thus, if the one-large-jump convergence is uniform on compact \(t\)-sets, any positive curvature region must contract toward the optical endpoint as \(\theta\downarrow0\). This is consistent with a single zero \(z_\theta\downarrow0\), but does not by itself prove uniqueness.

## 5. What is gained and what remains

The curvature family is now governed by the exact equation (2.1), rather than by an uncontrolled comparison of the fractional-power spectral residues.

A possible continuation proof has a precise structure:

1. Establish a simple crossing for one parameter value, initially \(\theta=1\), using the archived \(z_1\) certificate.
2. Prove the weighted inequality (3.3) at every simple crossing. This makes the crossing move monotonically with \(\theta\).
3. Exclude creation of additional zero pairs. A sufficient route is a strict sign for \(\partial_\theta C_\theta(t)\) at any hypothetical tangential zero \(C_\theta(t)=\partial_t C_\theta(t)=0\), or a uniform bound preventing such a tangency.
4. Match the small-\(\theta\) boundary behavior (4.1), where \(C_\theta(t)<0\) for every fixed \(t>0\).

The exact evolution equation does not automatically preserve a one-zero pattern: its nonlinear square term prevents a direct linear variation-diminishing argument. In particular, the bell-shaped obstruction for the endpoint \(\theta=1\) is not used as evidence for or against this weaker curvature property.

## 6. Literature boundary

The Lévy density is completely monotone because
\[
\Pi_Z(x)=\int_{\rho_2}^\infty e^{-ux}m(u)\,du,
\qquad m(u)\ge0.
\]
Thus \(\phi_Z\) is a complete Bernstein function and the interpolation belongs to the Bondesson class. In general, \(\phi_Z'(s)=\int m(u)/(s+u)^2\,du\), which is not the Stieltjes representation required for a Thorin–Bernstein/GGC exponent. Bondesson's work on Bondesson convolution semigroups and Hansen's criteria for log-concavity/log-convexity of infinitely divisible densities are the relevant background. They do not give the one-zero property of \(-(\log f_\theta)''\) required here. The endpoint \(\theta=1\) also fails the stronger bell-shaped property by the archived level-12 obstruction, so a proof based on global bell-shape is unavailable.

References:
- A. Kuznetsov, “On Free Regular and Bondesson Convolution Semigroups,” *Journal of Theoretical Probability* (2019), DOI [10.1007/s10959-019-00909-w](https://doi.org/10.1007/s10959-019-00909-w).
- L. Bondesson, “Classes of infinitely divisible distributions and densities,” *Zeitschrift für Wahrscheinlichkeitstheorie und Verwandte Gebiete* 57 (1981), DOI [10.1007/BF00533713](https://doi.org/10.1007/BF00533713).
- B. G. Hansen, “On Log-Concave and Log-Convex Infinitely Divisible Sequences and Densities,” *Annals of Probability* 16 (1988), 1832–1839, DOI [10.1214/aop/1176991600](https://doi.org/10.1214/aop/1176991600).

## 7. Status

Established in this note:
- the exact nonlinear evolution equation (2.1)–(2.2);
- the zero-motion identity (3.1)–(3.2);
- the small-\(\theta\) fixed-time curvature limit (4.1), conditional on differentiated one-large-jump convergence.

Not established:
- the sign of the weighted history-minus-square expression (3.3);
- exclusion of tangential zero-pair creation;
- the uniform one-zero theorem for \(C_\theta\).

No numerical scan, spectral-root recomputation, or interval certificate was run.
