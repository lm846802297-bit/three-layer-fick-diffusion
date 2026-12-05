# Robin Green cut positivity at the base-score turning point: all-time theorem

## 1. Statement

Fix the static equal-resistance three-layer Robin benchmark at \(\kappa=4\). Let \(z_*\) be the unique zero of
\[
C_Z(s)=-(\log f_Z(s))'',
\]
with
\[
C_Z(s)>0\quad(0<s<z_*),\qquad
C_Z(s)<0\quad(s>z_*),
\]
and let
\[
\ell_Z(s)=(\log f_Z(s))'.
\]
The first-pole asymptotic and strict monotonicity on the late branch imply
\[
\ell_Z(s)<-\rho_2<0,\qquad s>z_*.
\tag{1.1}
\]

Let \(a=u_\psi\) be the unique base-score turning point, certified by
\[
a\in(0.0144,0.0145),\qquad z_*\in(0.01102,0.01103).
\]
In particular \(a>z_*\).

For each \(t>a\), define
\[
p_t(u)=\frac{F_X(u)f_Z(t-u)}{F_T(t)},\qquad
P_t(u)=\int_0^u p_t(v)\,dv,
\]
and
\[
H_t(u)=w_t(P_t(u)),
\]
where \(w_t\) is the Brownian-bridge Green transform of \(C_Z(t-\cdot)\). The exact cut identity is
\[
H_t(u)=P_t(u)h_T(t)
-\int_0^u p_t(v)\ell_Z(t-v)\,dv,
\tag{1.2}
\]
and hence
\[
\boxed{
\frac{d}{du}H_t(u)
=p_t(u)[h_T(t)-\ell_Z(t-u)],
\qquad H_t(0)=0.
}
\tag{1.3}
\]

Then
\[
\boxed{
H_t(a)>0\qquad\text{for every }t>a.
}
\tag{1.4}
\]

This is a fixed-endpoint Green-cut positivity theorem. It does not assert positivity of the full Green pairing \(\int\psi_X'W\), nor does it establish the sign of \(\psi_\theta'\).

## 2. The unique transition time

For \(a<t<a+z_*\), define
\[
D_0(t)=\ell_Z(t)-\ell_Z(t-a).
\]
Since \(t>a>z_*\), while \(0<t-a<z_*\), the curvature signs give
\[
D_0'(t)
=\ell_Z'(t)-\ell_Z'(t-a)
=C_Z(t-a)-C_Z(t)>0.
\tag{2.1}
\]
At the lower endpoint,
\[
D_0(t)\longrightarrow-\infty\qquad(t\downarrow a),
\]
because \(\ell_Z(t-a)\to+\infty\). At the upper endpoint,
\[
D_0(t)\longrightarrow
\ell_Z(a+z_*)-\ell_Z(z_*)>0,
\]
because \(z_*\) is the strict minimum of \(\ell_Z\). Thus there is a unique
\[
\boxed{t_0(a)\in(a,a+z_*)}
\]
such that \(D_0(t_0)=0\).

## 3. First part: \(a<t\le t_0(a)\)

For fixed such \(t\), the function
\[
g_t(u)=\ell_Z(t-u)
\]
has its unique minimum at \(b=t-z_*\), with \(0<b<a\). It decreases on \([0,b]\) and increases on \([b,t]\).

The inequality \(D_0(t)\le0\) says
\[
g_t(0)\le g_t(a).
\]
A U-shaped function has its maximum on \([0,a]\) at an endpoint, so
\[
g_t(v)\le g_t(a),\qquad 0\le v\le a.
\]
On the other hand, for \(a<u<t\), one has \(t-u<t-a<z_*\), and therefore
\[
g_t'(u)=C_Z(t-u)>0.
\]
Thus
\[
g_t(u)>g_t(a)\ge g_t(v)
\qquad(0\le v\le a<u<t).
\]
Using the exact pairwise covariance formula,
\[
H_t(a)=
\int_a^t\int_0^a
p_t(u)p_t(v)[g_t(u)-g_t(v)]\,dv\,du,
\]
the integrand is strictly positive on the interior rectangle. Hence
\[
H_t(a)>0.
\tag{3.1}
\]

## 4. Second part: \(t_0(a)\le t<a+z_*\)

Now \(D_0(t)\ge0\), so
\[
g_t(0)\ge g_t(a).
\]
The same U-shape argument gives
\[
g_t(u)\le\max\{g_t(0),g_t(a)\}
=g_t(0)=\ell_Z(t),
\qquad 0\le u\le a.
\]
Since \(t>a>z_*\), (1.1) implies
\[
g_t(u)\le\ell_Z(t)<-\rho_2<0.
\]
Also \(h_T(t)=f_T(t)/F_T(t)>0\). Therefore
\[
h_T(t)-g_t(u)>0,\qquad 0\le u\le a.
\]
Equation (1.3) gives \(H_t'(u)>0\) on \((0,a)\), and \(H_t(0)=0\) yields
\[
H_t(a)>0.
\tag{4.1}
\]

## 5. Third part: \(t\ge a+z_*\)

For every \(0\le u\le a\),
\[
t-u\ge t-a\ge z_*.
\]
The strict late-branch score bound gives
\[
\ell_Z(t-u)<-\rho_2<0<h_T(t).
\]
Again (1.3) implies \(H_t'(u)>0\) on \((0,a)\), hence
\[
H_t(a)>0.
\tag{5.1}
\]

Combining (3.1), (4.1), and (5.1) proves (1.4).

## 6. Consequence and precise remaining task

At the base-score turning point \(a=u_\psi\), the Green transform \(W_t\) is strictly positive:
\[
\boxed{W_t(u_\psi)>0,\qquad t>u_\psi.}
\]
For the endpoint \(Z_c\), its curvature input has one negative-to-positive sign change in the probability coordinate, and the Brownian-bridge Green kernel is TP2. Thus \(W_t\) has at most one negative-to-positive sign change. The positivity at \(u_\psi\) locates that possible crossing to the left of \(u_\psi\).

The full interpolation score derivative is
\[
\psi_\theta'(t)=\int_0^t\psi_X'(u)W_t(u)\,du.
\]
Since \(\psi_X'\) changes sign at \(u_\psi\), positivity of \(W_t(u_\psi)\) fixes the ordering of the two sign changes but does not alone prove positivity of this integral. The remaining task is the positive-versus-negative area comparison on the interval between their zeros.

No numerical scan, new spectrum calculation, or unproved sign of the full Green pairing is used in this theorem.
