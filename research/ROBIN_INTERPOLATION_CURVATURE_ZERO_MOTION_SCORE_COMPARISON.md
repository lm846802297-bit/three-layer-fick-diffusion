# Zero-motion criterion from a single score comparison with the Lévy density

## 1. Setup

Let
\[
q_\theta(t)=(\log f_{Z_\theta}(t))',
\qquad
C_\theta(t)=-q_\theta'(t).
\]
Assume \(C_\theta\) has a simple zero \(z=z_\theta>0\) with
\[
C_\theta(s)>0\quad(0<s<z),\qquad C_\theta(z)=0,\qquad C_\theta'(z)<0.
\]
The exact curvature evolution equation is
\[
\partial_\theta C_\theta(t)
=\int_0^t\frac{f_\theta(t-x)}{f_\theta(t)}\Pi_Z(x)
\left[C_\theta(t-x)-C_\theta(t)
-(q_\theta(t-x)-q_\theta(t))^2\right]dx.
\tag{1.1}
\]

At \(t=z\), put
\[
A(x)=q_\theta(z-x)-q_\theta(z)
=\int_{z-x}^{z}C_\theta(s)\,ds,
\]
and
\[
W(x)=\frac{f_\theta(z-x)}{f_\theta(z)}\Pi_Z(x).
\]
Then \(A(0)=0\), \(A'(x)=C_\theta(z-x)>0\) for \(0<x<z\), and
\[
\partial_\theta C_\theta(z)
=\int_0^zW(x)[A'(x)-A(x)^2]dx.
\tag{1.2}
\]

## 2. Integration-by-parts identity

Define the Lévy-kernel logarithmic slope
\[
M(x)=-\frac{\Pi_Z'(x)}{\Pi_Z(x)}.
\]
Since
\[
\frac{W'(x)}{W(x)}
=-q_\theta(z-x)-M(x),
\]
integration by parts in (1.2) gives
\[
\begin{aligned}
\partial_\theta C_\theta(z)
&=-\int_0^zW'(x)A(x)dx-\int_0^zW(x)A(x)^2dx\\
&=\int_0^zW(x)A(x)
[q_\theta(z-x)+M(x)-A(x)]dx.
\end{aligned}
\]
But \(A(x)=q_\theta(z-x)-q_\theta(z)\), hence
\[
\boxed{
\partial_\theta C_\theta(z_\theta)
=\int_0^{z_\theta}W(x)A(x)
[q_\theta(z_\theta)+M(x)]dx.
}
\tag{2.1}
\]
The boundary term vanishes at \(x=0\), because \(A(x)=O(x^2)\) and \(\Pi_Z(x)=O(x^{-3/2})\), and at \(x=z\), because \(f_\theta(z-x)\) has Robin optical suppression while \(A(x)\) has only algebraic divergence.

This identity exactly combines the positive history term and the nonlinear square penalty from (1.1).

## 3. Monotonicity of the Lévy logarithmic slope

The Robin Lévy density has the positive spectral representation
\[
\Pi_Z(x)=\int_{\rho_2}^{\infty}e^{-ux}m(u)\,du,
\qquad
m(u)=\sum_{i\ge2}\mathbf1_{[\rho_i,\sigma_i)}(u)\ge0.
\]
Define
\[
\nu_x(du)=\frac{e^{-ux}m(u)}{\Pi_Z(x)}du.
\]
Then
\[
M(x)=-\frac{\Pi_Z'(x)}{\Pi_Z(x)}
=\mathbb E_{\nu_x}U,
\qquad
M'(x)=-\operatorname{Var}_{\nu_x}(U)<0.
\tag{3.1}
\]
Thus \(M\) is strictly decreasing and, for \(0<x\le z_\theta\),
\[
M(x)\ge M(z_\theta).
\]
The compensated kernel is \(\Lambda_Z(x)=x\Pi_Z(x)\); it is used in the renewal convolution identity, but the exponential-tilt probability measure for \(M\) is formed from \(\Pi_Z\), not from \(\Lambda_Z\).


## 4. A one-point sufficient criterion for the zero direction

Since \(W(x)>0\) and \(A(x)>0\), (2.1) and (3.1) imply
\[
\boxed{
q_\theta(z_\theta)>
-\!M(z_\theta)
=(\log\Pi_Z)'(z_\theta)
\quad\Longrightarrow\quad
\partial_\theta C_\theta(z_\theta)>0.
}
\tag{4.1}
\]
As \(C_\theta'(z_\theta)<0\), the implicit-function formula gives
\[
\boxed{
z_\theta'
=-\frac{\partial_\theta C_\theta(z_\theta)}
{C_\theta'(z_\theta)}>0.
}
\tag{4.2}
\]
Thus the motion of the curvature zero is reduced to a comparison of the score of the interpolated density and the score of its Lévy density at the same point.

The criterion is sufficient, not necessary. If it fails, the weighted integral (2.1) may still be positive because \(M(x)>M(z_\theta)\) for \(x<z_\theta\).

## 5. Small-\(\theta\) verification from the stable scaling limit

For the Robin benchmark, the optical-length gap is
\[
\delta=\frac2{11}.
\]
The previously derived stable scaling gives the local zero
\[
z_\theta=\theta^2\left(\frac{\delta^2}{3}+o(1)\right)
=\frac4{363}\theta^2+o(\theta^2).
\]
The limiting stable density has score
\[
q_{\rm st}(\tau)=-\frac3{2\tau}+\frac{\delta^2}{4\tau^2}.
\]
At \(\tau_*=\delta^2/3\),
\[
q_{\rm st}(\tau_*)=-\frac9{4\delta^2}.
\]
Since \(q_\theta(\theta^2\tau)=\theta^{-2}q_{\rm st}(\tau)+o(\theta^{-2})\),
\[
q_\theta(z_\theta)
=-\frac9{4\delta^2\theta^2}+o(\theta^{-2}).
\tag{5.1}
\]
On the other hand,
\[
\Pi_Z(x)\sim\frac{\delta}{2\sqrt\pi}x^{-3/2},
\qquad
(\log\Pi_Z)'(x)=-\frac3{2x}+o(x^{-1}),
\]
so
\[
(\log\Pi_Z)'(z_\theta)
=-\frac9{2\delta^2\theta^2}+o(\theta^{-2}).
\tag{5.2}
\]
Subtracting,
\[
\boxed{
q_\theta(z_\theta)-(\log\Pi_Z)'(z_\theta)
=\frac9{4\delta^2\theta^2}+o(\theta^{-2})>0
}
\tag{5.3}
\]
for all sufficiently small \(\theta\), provided the differentiated stable scaling and the zero expansion hold with the stated uniformity.

Therefore the zero-motion criterion is satisfied near \(\theta=0\), and
\[
z_\theta'>0
\]
on that small-parameter branch.

This is a local parameter result. It does not yet establish (4.1) up to \(\theta=1\).

## 6. Remaining continuation problem

The full uniform one-zero theorem would follow from:
1. the one-point inequality (4.1) at every simple zero;
2. exclusion of tangential zero creation \(C_\theta(t)=\partial_tC_\theta(t)=0\);
3. continuation from the small-\(\theta\) stable branch, or independently from the certified \(\theta=1\) zero.

The new reduction identifies a particularly economical sufficient condition:
\[
\boxed{f_{Z_\theta}'(z_\theta)\Pi_Z(z_\theta)
-f_{Z_\theta}(z_\theta)\Pi_Z'(z_\theta)>0,}
\]
equivalently, the ratio \(f_{Z_\theta}/\Pi_Z\) is increasing at its score-minimum point.

A direct proof of this inequality for the Robin spectral family is now the next target. The weighted formula (2.1) remains available if the pointwise sufficient condition is too strong.

No new numerical computation or spectrum recomputation was performed.


## 7. Exact positive variance correction to the endpoint criterion

The one-point condition (4.1) is sufficient but stronger than necessary. Since
\[
M'(x)=-V_\Pi(x),\qquad
V_\Pi(x)=\operatorname{Var}_{\nu_x}(U)>0,
\]
we have
\[
M(x)=M(z)+\int_x^zV_\Pi(r)\,dr,\qquad 0<x<z.
\]
Define the positive weight and its cumulative mass
\[
W(x)=\frac{f_\theta(z-x)}{f_\theta(z)}\Pi_Z(x),
\qquad
A(x)=q_\theta(z-x)-q_\theta(z)>0,
\]
\[
I(r)=\int_0^rW(x)A(x)\,dx,\qquad I(z)>0.
\]
Substituting the integral representation of \(M(x)\) into the exact zero-motion identity (2.1), and applying Fubini, gives
\[
\begin{aligned}
\partial_\theta C_\theta(z)
&=\int_0^zW(x)A(x)[q_\theta(z)+M(z)]dx\\
&\quad+\int_0^zW(x)A(x)\int_x^zV_\Pi(r)\,dr\,dx\\
&=\boxed{
I(z)[q_\theta(z)+M(z)]
+\int_0^z I(r)V_\Pi(r)\,dr.
}
\end{aligned}
\tag{7.1}
\]
The second term is strictly positive. Hence the exact condition for the zero to move right is
\[
\boxed{
I(z)[q_\theta(z)+M(z)]
+\int_0^z I(r)V_\Pi(r)\,dr>0.
}
\tag{7.2}
\]
This is weaker than \(q_\theta(z)+M(z)>0\). Even when the endpoint score gap is negative, the variation of the Lévy spectral mean over \(0<x<z\) can make the zero move right.

The variance has an explicit spectral form:
\[
V_\Pi(r)
=
\frac{\int u^2e^{-ur}m(u)du}{\int e^{-ur}m(u)du}
-\left(
\frac{\int ue^{-ur}m(u)du}{\int e^{-ur}m(u)du}
\right)^2.
\tag{7.3}
\]
Thus the correction in (7.1) is entirely determined by the same Robin interval-counting function \(m(u)\) and the positive zero-history weight \(W A\).

A quantitative proof can now target a lower bound for
\[
\int_0^z I(r)V_\Pi(r)\,dr
\]
rather than the stronger pointwise inequality (4.1). This is the preferred continuation route if the endpoint score gap is small or changes sign.
