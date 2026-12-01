# Exact curvature-zero motion in the \(1/2\)-stable optical limit

## 1. Stable limiting model

For the Robin optical gap \(\delta=2/11\), the small-\(\theta\) stable limit has density and Lévy density
\[
f_\theta^{\rm st}(t)
=\frac{\theta\delta}{2\sqrt\pi}t^{-3/2}
\exp\!\left(-\frac{\theta^2\delta^2}{4t}\right),
\qquad
\Pi^{\rm st}(t)=\frac{\delta}{2\sqrt\pi}t^{-3/2}.
\]
The score and curvature are
\[
q_\theta^{\rm st}(t)
=-\frac{3}{2t}+\frac{\theta^2\delta^2}{4t^2},
\qquad
C_\theta^{\rm st}(t)
=\frac{\theta^2\delta^2-3t}{2t^3}.
\]
The unique curvature zero is
\[
z_\theta^{\rm st}=\frac{\theta^2\delta^2}{3},
\qquad
(z_\theta^{\rm st})'=\frac{2\theta\delta^2}{3}>0.
\]
The purpose of this note is to reproduce the positive zero velocity using the exact endpoint-plus-variance decomposition.

## 2. Exact history weight

At \(z=z_\theta^{\rm st}\), put \(y=x/z\) and \(w=y/(1-y)\). Direct substitution into
\[
I(r)=\int_0^r
\frac{f_\theta^{\rm st}(z-x)}{f_\theta^{\rm st}(z)}
\Pi^{\rm st}(x)
[q_\theta^{\rm st}(z-x)-q_\theta^{\rm st}(z)]dx
\]
gives
\[
\boxed{
I(r)=\frac{\delta}{2\sqrt\pi}z^{-3/2}
\frac34\int_0^{r/(z-r)}
(1+w)\sqrt w\,e^{-3w/4}\,dw.
}
\tag{2.1}
\]
In particular,
\[
\begin{aligned}
I(z)
&=\frac{\delta}{2\sqrt\pi}z^{-3/2}
\frac34\left[
\frac{\Gamma(3/2)}{(3/4)^{3/2}}
+\frac{\Gamma(5/2)}{(3/4)^{5/2}}
\right]\\
&=\boxed{\frac{\delta\sqrt3}{2}z^{-3/2}}.
\end{aligned}
\tag{2.2}
\]

## 3. Exact spectral variance

The stable Lévy density has the Laplace-mixture representation
\[
\Pi^{\rm st}(r)=\int_0^\infty e^{-ur}m_{\rm st}(u)du,
\qquad
m_{\rm st}(u)=\frac{\delta}{\pi}\sqrt u.
\]
The exponentially tilted spectral law is Gamma with shape \(3/2\) and rate \(r\). Hence
\[
\boxed{V_\Pi^{\rm st}(r)=\frac{3}{2r^2}.}
\tag{3.1}
\]

Using (2.1), Tonelli's theorem and the substitution \(w=y/(1-y)\),
\[
\begin{aligned}
\int_0^zI(r)V_\Pi^{\rm st}(r)dr
&=\frac{3\delta}{4\sqrt\pi}z^{-5/2}
\int_0^1\frac{J(y)}{y^2}dy,\\
J(y)&=\frac34\int_0^{y/(1-y)}
(1+w)\sqrt w\,e^{-3w/4}dw.
\end{aligned}
\]
Changing the order of integration gives
\[
\begin{aligned}
\int_0^1\frac{J(y)}{y^2}dy
&=\frac34\int_0^\infty
(1+w)w^{-1/2}e^{-3w/4}dw\\
&=\frac{5\sqrt\pi}{2\sqrt3}.
\end{aligned}
\]
Therefore
\[
\boxed{
\mathcal V_\theta^{\rm st}
:=\int_0^zI(r)V_\Pi^{\rm st}(r)dr
=\frac{5\sqrt3\delta}{8}z^{-5/2}
=\frac{135}{8\theta^5\delta^4}.
}
\tag{3.2}
\]

## 4. Endpoint contribution

At the stable curvature zero,
\[
q_\theta^{\rm st}(z)=-\frac{3}{4z},
\qquad
M_\Pi^{\rm st}(z)
=-\frac{(\Pi^{\rm st})'(z)}{\Pi^{\rm st}(z)}
=\frac{3}{2z}.
\]
Thus
\[
q_\theta^{\rm st}(z)+M_\Pi^{\rm st}(z)
=\frac{3}{4z}.
\]
Using (2.2),
\[
\boxed{
I(z)[q_\theta^{\rm st}(z)+M_\Pi^{\rm st}(z)]
=\frac{3\sqrt3\delta}{8}z^{-5/2}
=\frac{81}{8\theta^5\delta^4}.
}
\tag{4.1}
\]

## 5. Exact zero-velocity identity

Adding (3.2) and (4.1),
\[
\boxed{
\partial_\theta C_\theta^{\rm st}(z_\theta^{\rm st})
=\frac{27}{\theta^5\delta^4}>0.
}
\tag{5.1}
\]
Since
\[
(C_\theta^{\rm st})'(z_\theta^{\rm st})
=-\frac{3}{2z^3},
\]
the implicit zero-motion formula gives
\[
-\frac{\partial_\theta C_\theta^{\rm st}(z)}
{(C_\theta^{\rm st})'(z)}
=\frac{2\theta\delta^2}{3}
=(z_\theta^{\rm st})'.
\]
This independently reproduces the exact zero trajectory.

The two positive pieces have the exact proportions
\[
\boxed{
\text{endpoint contribution}:\text{variance correction}
=81:135=3:5.
}
\tag{5.2}
\]
Thus the variance correction supplies \(5/8\) of the total positive zero velocity, while the endpoint term supplies \(3/8\).

## 6. What transfers to the Robin model

The calculation is exact for the limiting \(1/2\)-stable model. It gives the leading small-\(\theta\) asymptotic benchmark for the Robin family:
\[
\partial_\theta C_\theta(z_\theta)
\sim \frac{27}{\delta^4}\theta^{-5},
\qquad
z_\theta\sim\frac{\delta^2}{3}\theta^2,
\]
provided the differentiated stable scaling, the zero expansion, and convergence of the zero-motion integral are uniform strongly enough to pass to the limit.

The exact stable calculation does not by itself prove the finite-\(\theta\) Robin inequality. The next rigorous bridge is to establish weighted convergence of the complete zero-motion integrand, including both optical endpoints. Once that is done, positivity follows for all sufficiently small positive \(\theta\).

## 7. Status

Established exactly for the stable limiting model:
- the complete history function \(I(r)\);
- \(I(z)=\delta\sqrt3\,z^{-3/2}/2\);
- \(V_\Pi(r)=3/(2r^2)\);
- the variance correction \(135/(8\theta^5\delta^4)\);
- the endpoint term \(81/(8\theta^5\delta^4)\);
- the total zero velocity \(27/(\theta^5\delta^4)>0\);
- the \(3:5\) endpoint/variance decomposition.

Not yet established for the full Robin family:
- weighted convergence of the differentiated zero-motion integral to the stable expression;
- a finite-\(\theta\) uniform lower bound for the zero-motion derivative;
- global uniqueness of the curvature zero and exclusion of tangential zero-pair creation.

No new Robin spectral roots or numerical scans were used.
