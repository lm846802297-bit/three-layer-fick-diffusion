# Exact lobe comparison for the Robin spectral integral: a root-free two-band bound

## 1. Purpose and proof standard

The finite-mode band quadratures recorded in `robin_theta1_weighted_spectral_integral_scan_N2000_output.txt` are exploratory diagnostics. They are useful for locating a positive margin, but they are not the proof.

The exact proof target is
\[
J_\theta''(t)=\sum_{j\ge2}B_j(\theta,t)>0,\qquad
B_j=\int_{\rho_j}^{\sigma_j}\frac{Q_{u,\theta}(t)}u\,du.
\]
The already established theorem-window result gives a single positive-to-negative crossing of \(H_{\theta,t}\). The purpose of this note is to use that shape theorem to eliminate both the moving crossing location and all band quadratures.

## 2. Exact tilt monotonicity

Let \(x_0=x_0(\theta,t)\) be the unique zero of \(H_{\theta,t}\), and define
\[
M_\theta(u,t)=\int_0^t e^{ux}H_{\theta,t}(x)\,dx,\qquad
G_\theta(u,t)=e^{-ux_0}M_\theta(u,t).
\]
Differentiating under the integral,
\[
\partial_uG_\theta(u,t)
=\int_0^t(x-x_0)e^{u(x-x_0)}H_{\theta,t}(x)\,dx<0.
\]
Both lobes contribute negatively. Since
\[
Q_{u,\theta}(t)=-ue^{-ut}M_\theta(u,t),
\]
and \(\delta=t-x_0\),
\[
\boxed{\frac{Q_{u,\theta}(t)}u=-e^{-u\delta}G_\theta(u,t).}
\tag{2.1}
\]
Thus \(G_\theta(\cdot,t)\) is strictly decreasing, and \(Q_{u,\theta}\) can change sign at most once, from negative to positive.

In particular,
\[
Q_{\rho_2,\theta}(t)\ge0
\quad\Longrightarrow\quad
J_\theta''(t)>0,
\]
because every \(u\ge\rho_2\) then has \(Q_{u,\theta}(t)\ge0\), with strict positivity away from a possible endpoint.

If \(Q_{\rho_3,\theta}(t)>0\), then every band \(j\ge3\) contributes nonnegatively. The only possible negative contribution is the first band.

## 3. Exact lower bound for the first two bands

Write \(w_2=\sigma_2-\rho_2\), \(w_3=\sigma_3-\rho_3\).

If \(Q_{\rho_2,\theta}(t)<0\), monotonicity of \(G\) gives
\[
\frac{Q_{u,\theta}(t)}u
\ge \frac{Q_{\rho_2,\theta}(t)}{\rho_2}
e^{-(u-\rho_2)\delta}
\quad(\rho_2\le u\le\sigma_2).
\]
If \(Q_{\rho_2,\theta}(t)\ge0\), the whole first band is nonnegative. Hence, in either case,
\[
\boxed{
B_2(\theta,t)\ge
-\frac{[-Q_{\rho_2,\theta}(t)]_+}{\rho_2\delta}
(1-e^{-w_2\delta}).
}
\tag{3.1}
\]

If \(Q_{\rho_3,\theta}(t)>0\), then \(G(\rho_3,t)<0\), and for every \(u\ge\rho_3\),
\[
\frac{Q_{u,\theta}(t)}u
\ge\frac{Q_{\rho_3,\theta}(t)}{\rho_3}
e^{-(u-\rho_3)\delta}.
\]
Therefore
\[
\boxed{
B_3(\theta,t)\ge
\frac{Q_{\rho_3,\theta}(t)}{\rho_3\delta}
(1-e^{-w_3\delta}).
}
\tag{3.2}
\]
All bands \(j\ge3\) are nonnegative. Combining (3.1) and (3.2),
\[
\boxed{
J_\theta''(t)\ge
\frac{Q_{\rho_3,\theta}(t)}{\rho_3\delta}
(1-e^{-w_3\delta})
-
\frac{[-Q_{\rho_2,\theta}(t)]_+}{\rho_2\delta}
(1-e^{-w_2\delta}).
}
\tag{3.3}
\]
This is an exact analytic estimate. No spectral-band quadrature or finite-mode truncation appears.

## 4. An elasticity lemma bounds the distance of the crossing from the terminal endpoint

The bound (3.3) still contains the moving quantity \(\delta=t-x_0\). The two-sided elasticity theorem supplies a way to remove it.

Let
\[
A(t)=-h_\theta'(t)>0,\qquad
e_\theta(t)=-t\frac{A'(t)}{A(t)}.
\]
Assume
\[
p\le e_\theta(s)\le q\quad(0<s\le t),
\qquad q-1<p<2(q-1).
\]
At the zero \(x_0\) of \(H_{\theta,t}\), put \(r=x_0/t\) and
\[
a(y)=\frac{A(ty)}{A(t)},\qquad r\le y\le1.
\]
Since \(-A'/A=e(s)/s\),
\[
y^{-p}\le a(y)\le y^{-q}.
\]
The equation \(H_{\theta,t}(x_0)=0\) is exactly
\[
[h_\theta(x_0)-h_\theta(t)]^2=A(x_0)-A(t).
\]
Using
\[
h_\theta(x_0)-h_\theta(t)=A(t)t\int_r^1a(y)\,dy,
\]
we obtain
\[
\lambda_\theta(t):=A(t)t^2
=\frac{a(r)-1}{\left(\int_r^1a(y)\,dy\right)^2}.
\]
The bounds on \(a\) imply
\[
\boxed{
\lambda_\theta(t)\ge
L_{p,q}(r):=
\frac{(r^{-p}-1)(q-1)^2}{(r^{1-q}-1)^2}.
}
\tag{4.1}
\]

The function \(L_{p,q}\) is strictly increasing on \((0,1)\). Indeed,
\[
\frac{rL_{p,q}'(r)}{L_{p,q}(r)}
=
\frac{2(q-1)}{1-r^{q-1}}
-\frac{p}{1-r^p}>0,
\]
because \(p>q-1\), \(2(q-1)>p\), and \(1-r^p>1-r^{q-1}\).

For any \(\Lambda>0\), let \(r_\Lambda\in(0,1)\) be the unique solution of
\[
L_{p,q}(r_\Lambda)=\Lambda.
\]
If
\[
\boxed{A(t)t^2\le\Lambda,}
\tag{4.2}
\]
then (4.1) gives \(r\le r_\Lambda\), and hence
\[
\boxed{\delta=t-x_0\ge d_\Lambda t,\qquad d_\Lambda:=1-r_\Lambda.}
\tag{4.3}
\]
This is an exact root-location bound derived from the elasticity inequalities; it does not locate \(x_0\) numerically.

For the already established constants \(p=29/10\), \(q=16/5\), the hypotheses \(q-1<p<2(q-1)\) hold. The convenient choice \(\Lambda=11\) defines \(r_{11}\) by the exact equation
\[
\frac{(r_{11}^{-29/10}-1)(11/5)^2}
{(r_{11}^{-11/5}-1)^2}=11.
\]
Its numerical value is about \(0.8005\); the proof uses the implicit definition, not this decimal approximation.

## 5. Root-free two-band criterion

The function
\[
\phi_w(s)=\frac{1-e^{-ws}}s
\]
is strictly decreasing for \(w>0\). From (4.3), \(d_\Lambda t\le\delta<t\). Applying this monotonicity to (3.3) gives
\[
\boxed{
\begin{aligned}
J_\theta''(t)\ge\mathcal L_\Lambda(\theta,t):={}&
\frac{Q_{\rho_3,\theta}(t)}{\rho_3t}
(1-e^{-w_3t})\\
&-\frac{[-Q_{\rho_2,\theta}(t)]_+}{\rho_2d_\Lambda t}
(1-e^{-w_2d_\Lambda t}).
\end{aligned}
}
\tag{5.1}
\]
Therefore the following three scalar inequalities are sufficient:
\[
\boxed{
A_\theta(t)t^2\le\Lambda,\qquad
Q_{\rho_3,\theta}(t)>0,\qquad
\mathcal L_\Lambda(\theta,t)>0.
}
\tag{5.2}
\]
They imply \(J_\theta''(t)>0\) for the full infinite Robin spectrum.

There is a separate easy region. If \(Q_{\rho_2,\theta}(t)\ge0\), tilt monotonicity already gives \(J_\theta''(t)>0\), so (5.2) is needed only where the first-edge quantity is negative.

## 6. Use of the exact first-edge continuation theorem

The archived first-edge continuation certificate proves that \(Q_{\rho_2,\theta}(t)\) has exactly one simple upward zero \(t_e(\theta)\), with \(t_e'(\theta)>0\), for every \(\theta\in[0,1]\). Hence
\[
t\ge t_e(\theta)\Longrightarrow J_\theta''(t)>0.
\]
The only remaining part of the theorem bridge is the curved strip
\[
t_0<t<t_e(\theta),\qquad t_0=0.01103,
\]
where \(Q_{\rho_2,\theta}<0\). On this strip the exact root-free criterion (5.2), with \(\Lambda=11\), is the selected analytic route.

A useful identity further reduces the first condition:
\[
\lambda_\theta(t)=A_\theta(t)t^2=-t^2(\log F_\theta(t))'',
\]
and
\[
\boxed{
\lambda_\theta'(t)=\frac{\lambda_\theta(t)}t(2-e_\theta(t))<0.
}
\tag{6.1}
\]
Thus, once \(\lambda_\theta(t_0)\le11\) is established, the bound \(\lambda_\theta(t)\le11\) follows for every \(t\ge t_0\) in the theorem window. This converts the moving-time bound into a single endpoint inequality in \(t\), uniformly in \(\theta\).

## 7. Exact remaining obligations

The proof has now been reduced to the following analytic tasks on the curved strip \(t_0<t<t_e(\theta)\):

1. Prove \(\sup_{\theta\in[0,1]}\lambda_\theta(t_0)\le11\). By (6.1), no further time subdivision is needed for this condition.
2. Prove \(Q_{\rho_3,\theta}(t)>0\).
3. Prove the explicit scalar inequality \(\mathcal L_{11}(\theta,t)>0\).

The first-edge continuation theorem, the \(H_{\theta,t}\) single-crossing theorem, and the two-sided elasticity theorem are already established in their archived scopes. The finite-mode two-band scans are retained only as exploratory diagnostics; they are not used in (3.1)–(5.2).

No new spectral roots, mode scans, or band quadratures are required by this reduction. The remaining work is to prove the three scalar inequalities from the exact Robin transfer structure and the interlacing spectral parameters.
