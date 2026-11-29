# Robin interpolation Green-kernel reduction: Dirichlet ODE and exact zero-location criteria

## 1. Probability-coordinate transformation

Fix \(t,\theta\), and let
\[
p(u)=\frac{F_X(u)f_{Z_\theta}(t-u)}{F_\theta(t)},\qquad
P(u)=\int_0^u p(s)\,ds.
\]
Let
\[
K(u,v)=P(u\wedge v)[1-P(u\vee v)].
\]
The Green transform introduced in the preceding note is
\[
W(u)=\int_0^tK(u,v)C_\theta(t-v)\,dv,
\qquad C_\theta(s)=-(\log f_{Z_\theta}(s))''.
\]
Use \(x=P(u)\), \(y=P(v)\), and denote the inverse by \(u=u(x)\). Since \(dy=p(v)dv\),
\[
\boxed{
w(x):=W(u(x))
=\int_0^1G(x,y)c(y)\,dy,
\quad
c(y)=\frac{C_\theta(t-u(y))}{p(u(y))},
}
\tag{1.1}
\]
where
\[
G(x,y)=\min(x,y)[1-\max(x,y)].
\]
The standard Dirichlet Green identity gives
\[
\boxed{
-w''(x)=c(x),\qquad w(0)=w(1)=0.
}
\tag{1.2}
\]
The explicit solution is
\[
\boxed{
w(x)=(1-x)\int_0^x y c(y)\,dy
+x\int_x^1(1-y)c(y)\,dy.
}
\tag{1.3}
\]
Its derivative is
\[
\boxed{
w'(x)=-\int_0^x y c(y)\,dy
+\int_x^1(1-y)c(y)\,dy.
}
\tag{1.4}
\]

## 2. The score derivative in the same coordinate

Set
\[
\Psi(x)=\psi_X(u(x)).
\]
Then
\[
\Psi'(x)=\frac{\psi_X'(u(x))}{p(u(x))}.
\]
The Green-kernel representation becomes
\[
\boxed{
\psi_\theta'(t)=\int_0^1\Psi'(x)w(x)\,dx
=-\int_0^1\Psi(x)w'(x)\,dx.
}
\tag{2.1}
\]
The second equality uses \(w(0)=w(1)=0\).

For the fixed endpoint \(Z_c\), suppose its curvature has one zero \(z_*\), with \(C_1(s)<0\) for \(s>z_*\) and \(C_1(s)>0\) for \(s<z_*\). Then
\[
c(y)<0\quad\text{for }y<y_c,\qquad
c(y)>0\quad\text{for }y>y_c,
\]
where
\[
y_c=P(t-z_*),\qquad t>z_*.
\]
Thus
\[
w''(x)>0\quad(x<y_c),\qquad
w''(x)<0\quad(x>y_c).
\]
The derivative \(w'\) first increases and then decreases: it is single-peaked, not necessarily monotone. This is a sharper statement than merely knowing that \(w\) has at most one sign change.

## 3. Exact moment criteria for the sign of the Green transform

The endpoint slopes are
\[
w'(0)=\int_0^1(1-y)c(y)\,dy,\qquad
w'(1)=-\int_0^1y c(y)\,dy.
\]
Consequently, the orientation \(w<0\) near zero and \(w>0\) near one requires
\[
\boxed{
\int_0^1(1-y)c(y)\,dy<0,\qquad
\int_0^1y c(y)\,dy>0.
}
\tag{3.1}
\]
These are two distinct weighted-moment conditions. A one-sign-change condition on \(c\) alone does not imply either one.

At the curvature switch point,
\[
\boxed{
w(y_c)
=(1-y_c)\int_0^{y_c}y c(y)\,dy
+y_c\int_{y_c}^1(1-y)c(y)\,dy.
}
\tag{3.2}
\]
Hence the sign of \(w(y_c)\) is an explicit competition between the negative and positive curvature masses. If the right-hand side is positive, the unique zero of \(w\), when uniqueness follows from TP2 variation diminution, lies to the left of \(y_c\); if it is negative, it lies to the right.

For the base score, let \(x_\psi=P(u_\psi)\), where \(\psi_X'(u_\psi)=0\). Then
\[
\boxed{
w(x_\psi)
=(1-x_\psi)\int_0^{x_\psi}y c(y)\,dy
+x_\psi\int_{x_\psi}^1(1-y)c(y)\,dy.
}
\tag{3.3}
\]
This gives a direct zero-location test at the only point where the sign of \(\Psi'\) changes. It avoids solving for the entire zero curve of \(w\).

## 4. Exact positive-minus-negative area criterion

Assume \(\Psi'\) and \(w\) each have one sign change, from negative to positive, at \(x_\psi\) and \(x_w\), respectively. If \(x_w<x_\psi\), then
\[
\psi_\theta'
=
\int_0^{x_w}\!|\Psi'w|\,dx
-\int_{x_w}^{x_\psi}\!|\Psi'w|\,dx
+\int_{x_\psi}^1\!|\Psi'w|\,dx.
\]
If \(x_\psi<x_w\), the same formula holds with the negative interval \((x_\psi,x_w)\). Thus the exact criterion is
\[
\boxed{
\int_{(0,\min(x_\psi,x_w))\cup(\max(x_\psi,x_w),1)}
|\Psi'(x)w(x)|\,dx
>
\int_{\min(x_\psi,x_w)}^{\max(x_\psi,x_w)}
|\Psi'(x)w(x)|\,dx.
}
\tag{4.1}
\]
The TP2 theorem controls the number and orientation of zeros of \(w\), but (4.1) remains the quantitative condition needed for the sign of \(\psi_\theta'\).

## 5. A useful sufficient comparison through the switch point

Suppose \(w\) has one negative-to-positive zero \(x_w\), and \(x_w\le x_\psi\). Then \(w\ge0\) on \([x_\psi,1]\) and \(w\le0\) on \([0,x_w]\). The only negative product occurs on \([x_w,x_\psi]\).

A convenient sufficient bound is
\[
\boxed{
\int_0^{x_w}(-\Psi')(-w)\,dx
+\int_{x_\psi}^1\Psi'w\,dx
>
\sup_{x_w\le x\le x_\psi}(-\Psi'(x))
\int_{x_w}^{x_\psi}w(x)\,dx.
}
\tag{5.1}
\]
Here \(w\ge0\) on the mismatch interval, so the right-hand side bounds the negative contribution. If instead \(x_\psi\le x_w\), the corresponding bound is
\[
\boxed{
\int_0^{x_\psi}(-\Psi')(-w)\,dx
+\int_{x_w}^1\Psi'w\,dx
>
\sup_{x_\psi\le x\le x_w}w(x)
\int_{x_\psi}^{x_w}(-\Psi'(x))\,dx.
}
\tag{5.2}
\]
These are explicit sufficient conditions suitable for interval certification. They require only the two zero locations, a supremum on the mismatch interval, and positive lobe integrals.

## 6. What is and is not concluded

Established algebraically:
- the Green transform is exactly the Dirichlet solution (1.2);
- its source has one sign change whenever \(C_\theta\) has one sign change;
- its derivative is single-peaked;
- endpoint slopes and the value at the curvature switch are given by exact weighted moments;
- the score derivative is the exact pairing (2.1).

Not established:
- the signs of the two moments in (3.1) for the Robin family;
- the sign of \(w(y_c)\) or \(w(x_\psi)\);
- the area comparison (4.1), (5.1), or (5.2);
- uniformity over \(0\le\theta\le1\).

The next analytic step is to estimate the two weighted curvature moments in (3.2)--(3.3) from the Robin spectral representation of \(C_\theta\), then use the resulting zero-location information to close the area inequality. No numerical scan or new spectrum computation is claimed here.


## 7. Immediate early-time sign transfer

If
\[
C_\theta(s)>0\qquad(0<s<t),
\]
then the source in (1.1) is strictly positive. Since the Dirichlet Green function \(G(x,y)\) is strictly positive in the open square,
\[
w_{t,\theta}(x)>0\qquad(0<x<1).
\]
Consequently,
\[
\boxed{
\psi_X'(u)<0\quad(0<u<t)
\quad\Longrightarrow\quad
\psi_\theta'(t)<0.
}
\tag{7.1}
\]
This implication requires no zero-location or positive/negative area comparison.

For the endpoint \(Z_c\), the archived curvature certificate gives
\[
\gamma_Z(s)>0.55,\qquad 0<s\le0.0057356,
\]
so \(C_1(s)>0\) on that interval. Thus (7.1) applies whenever \(t\le0.0057356\) and the base score derivative is known to be negative throughout \((0,t)\).

The base sign is interval-certified from \(0.0015\) onward up to \(0.0144\), but the optical segment \((0,0.0015)\) still needs the independent outward-rounded derivative remainder check. Therefore (7.1) is an exact transfer theorem; its full numerical application on the entire interval \(0<t\le0.0057356\) remains conditional on that short-time base-score check.

For general \(0\le\theta<1\), the same conclusion holds on any interval where \(C_\theta>0\). The endpoint \(Z_c\) curvature certificate is not automatically a uniform-in-\(\theta\) certificate.
