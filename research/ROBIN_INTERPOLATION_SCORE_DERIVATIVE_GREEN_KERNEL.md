# Robin interpolation score derivative: Green-kernel curvature transform

## 1. Exact identity

Let
\[
f_\theta=f_X*f_{Z_\theta},\qquad F_\theta(t)=\int_0^t f_\theta(s)\,ds,
\]
and define
\[
\psi_\theta(t)=\frac{f_\theta'(t)}{F_\theta(t)},\qquad
\psi_X(t)=\frac{f_X'(t)}{F_X(t)}.
\]
For fixed \(t>0\), let
\[
p_{t,\theta}(u)=\frac{F_X(u)f_{Z_\theta}(t-u)}{F_\theta(t)},\quad 0<u<t,
\]
with CDF \(P_{t,\theta}\), and covariance kernel
\[
K_{t,\theta}(u,v)
=P_{t,\theta}(u\wedge v)
[1-P_{t,\theta}(u\vee v)].
\]
Write
\[
A_X(u)=-h_X'(u),\qquad
C_\theta(s)=-(\log f_{Z_\theta}(s))''.
\]

The conditional score identity gives
\[
\psi_\theta'
=\int_0^t\psi_X'(u)p_{t,\theta}(u)\,du
-\int_0^t\!\!\int_0^t
K_{t,\theta}(u,v)\psi_X'(u)A_X(v)\,du\,dv.
\tag{1.1}
\]
The exact conditional-curvature absorption identity is
\[
\int_0^t K_{t,\theta}(u,v)
[A_X(v)+C_\theta(t-v)]\,dv
=p_{t,\theta}(u).
\tag{1.2}
\]
Substitution of (1.2) into (1.1) yields the central formula
\[
\boxed{
\psi_\theta'(t)
=\int_0^t \psi_X'(u)\,W_{t,\theta}(u)\,du,
}
\tag{1.3}
\]
where
\[
\boxed{
W_{t,\theta}(u)
=\int_0^tK_{t,\theta}(u,v)C_\theta(t-v)\,dv.
}
\tag{1.4}
\]
This is exact for every \(t>0\) and every interpolation parameter for which the convolution densities and derivatives exist.

The previous size-bias variance expression is therefore not the most economical representation of the interpolation score derivative: all its terms combine into a single Green-kernel transform of the base score derivative.

## 2. Brownian-bridge Green kernel and total positivity

Set \(x=P_{t,\theta}(u)\), \(y=P_{t,\theta}(v)\). Then
\[
K_{t,\theta}(u,v)=G(x,y),\qquad
G(x,y)=\min(x,y)[1-\max(x,y)].
\]
The Brownian-bridge Green kernel \(G\) is totally positive of order two:
\[
G(x_1,y_1)G(x_2,y_2)
-G(x_1,y_2)G(x_2,y_1)\ge0
\]
whenever \(x_1<x_2\) and \(y_1<y_2\).

One direct verification splits into the relative orderings of \(x_1,x_2,y_1,y_2\). In the interlacing case \(x_1\le y_1\le x_2\le y_2\), the determinant is
\[
x_1(1-y_2)(x_2-y_1)\ge0;
\]
the other interlacing case follows by symmetry, and the non-interlacing cases have determinant zero or reduce to the same expression.

Consequently the integral transform
\[
c(v)\longmapsto \int_0^tK_{t,\theta}(u,v)c(v)\,dv
\]
is variation diminishing for one-sign-change inputs. More explicitly, if \(c(v)\le0\) for \(v<v_0\) and \(c(v)\ge0\) for \(v>v_0\), then \(W(u)\) has at most one sign change, in the same orientation (nonpositive first, nonnegative second).

To see the orientation, use the transformed measure \(dy=p_{t,\theta}(v)dv\); the input becomes \(c(v(y))/p_{t,\theta}(v(y))\), which has the same sign pattern. For \(x_1<x_2\), total positivity makes \(G(x_2,y)/G(x_1,y)\) nondecreasing in \(y\). If the transform is nonnegative at \(x_1\), multiplying the input by this increasing ratio preserves nonnegativity: subtract the ratio value at the input sign-change point, and both remaining pieces are nonnegative. Hence the transform cannot turn from positive back to negative.

## 3. Application to the Robin curvature profile

For the endpoint process \(Z_c\), the established curvature theorem has a unique zero \(z_*\):
\[
C_1(s)>0\quad(0<s<z_*),\qquad
C_1(s)<0\quad(s>z_*).
\]
At fixed \(t>z_*\), the input to (1.4) is
\[
c(v)=C_1(t-v).
\]
It is negative for \(0<v<t-z_*\) and positive for \(t-z_*<v<t\). The TP2 result therefore proves that
\[
W_{t,1}(u)
\]
has at most one sign change, from nonpositive to nonnegative.

The base score derivative has a certified single sign change on \(t\ge0.0015\):
\[
\psi_X'(u)<0\quad(0.0015\le u\le0.0144),
\]
\[
\psi_X'(u)>0\quad(u\ge0.0145),
\]
with one simple crossing in \((0.0144,0.0145)\). The short-time sign on \((0,0.0015)\) is supported by the optical asymptotic but still lacks its independent outward-rounded remainder checker.

Thus, on the certified domain, both \(\psi_X'\) and \(W_{t,1}\) have the same one-crossing orientation. This is a substantial reduction, but it does not alone determine the sign of their integral: if their crossing locations differ, their product is negative on the interval between the two crossings. The remaining task is a quantitative comparison of the crossing locations or of the positive and negative areas.

## 4. A precise scalar criterion

Let \(u_\psi\) be the unique zero of \(\psi_X'\), and, when it exists, let \(u_W(t,\theta)\) be the unique zero of \(W_{t,\theta}\). Define
\[
a=\min(u_\psi,u_W),\qquad b=\max(u_\psi,u_W).
\]
The product \(\psi_X'W\) is nonnegative on \((0,a)\cup(b,t)\) and nonpositive on \((a,b)\). Therefore
\[
\boxed{
\psi_\theta'(t)>0
\iff
\int_{(0,a)\cup(b,t)}\psi_X'(u)W_{t,\theta}(u)\,du
>
\int_a^b|\psi_X'(u)W_{t,\theta}(u)|\,du.
}
\tag{4.1}
\]
For \(t\le z_*\), \(C_1(t-v)>0\) throughout, so \(W_{t,1}(u)>0\) for \(0<u<t\). If \(\psi_X'<0\) throughout \((0,t)\), then (1.3) gives \(\psi_1'(t)<0\).

For \(t>z_*\), the curvature transform has at most one sign change. The next useful task is to bound \(u_W(t,\theta)\) relative to \(u_\psi\), or to establish (4.1) directly with interval bounds. A finite grid alone is not sufficient.

## 5. Interpolation parameter

For general \(\theta\), every formula above uses the curvature
\[
C_\theta(s)=-(\log f_{Z_\theta}(s))''.
\]
The one-zero theorem for \(C_1\) does not automatically transfer to \(C_\theta\). The TP2 conclusion is conditional on \(C_\theta\) having at most one sign change. Establishing that curvature shape uniformly in \(\theta\), or replacing it with a direct bound on \(W_{t,\theta}\), is a separate requirement.

## 6. Proof status

Established:
- exact Green-kernel representation (1.3);
- TP2 property of the Brownian-bridge kernel;
- one-sign-change preservation by its integral transform;
- conditional one-crossing conclusion for \(W_{t,1}\) using the certified \(Z_c\) curvature profile.

Not established:
- the sign of \(\psi_\theta'\) for all \(t,\theta\);
- the ordering or quantitative separation of \(u_W(t,\theta)\) and \(u_\psi\);
- the one-sign-change curvature theorem for every \(Z_\theta\);
- the original first-edge crossing inequality or the full renewal inequality.

No new spectral computation is claimed in this note.
