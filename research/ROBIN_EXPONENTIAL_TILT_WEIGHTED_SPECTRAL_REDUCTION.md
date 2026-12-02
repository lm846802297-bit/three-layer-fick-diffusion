# Exponential-tilt reduction of the weighted Robin spectral integral

## 1. Target

For fixed \(\theta,t\) in the theorem window, define
\[
I_\theta(t)=\int_0^t\Pi_Z(t-x)H_{\theta,t}(x)\,dx.
\]
The Robin Lévy density has the positive spectral-mixture representation
\[
\Pi_Z(y)=\int_{\rho_2}^{\infty}e^{-uy}m(u)\,du,\qquad m(u)\ge0.
\]
By Tonelli,
\[
I_\theta(t)=\int_{\rho_2}^{\infty}m(u)e^{-ut}M_\theta(u,t)\,du,
\qquad
M_\theta(u,t)=\int_0^t e^{ux}H_{\theta,t}(x)\,dx.
\]

## 2. Single-crossing monotonicity in the exponential tilt

Assume the already established theorem-window shape:
\[
H_{\theta,t}(x)>0\quad(0<x<x_0),\qquad
H_{\theta,t}(x)<0\quad(x_0<x<t).
\]
For \(u_2>u_1\), let \(c=e^{(u_2-u_1)x_0}\). Then
\[
\begin{aligned}
M_\theta(u_2,t)
&=\int_0^t e^{u_1x}e^{(u_2-u_1)x}H_{\theta,t}(x)\,dx\\
&\le c\int_0^t e^{u_1x}H_{\theta,t}(x)\,dx\\
&=cM_\theta(u_1,t).
\end{aligned}
\]
The inequality follows because the exponential multiplier is at most \(c\) on the positive lobe and at least \(c\) on the negative lobe. Consequently,
\[
\boxed{
M_\theta(\rho_2,t)<0
\quad\Longrightarrow\quad
M_\theta(u,t)<0\quad(u\ge\rho_2).
}
\]
Since \(m(u)\ge0\), this gives
\[
\boxed{M_\theta(\rho_2,t)<0
\quad\Longrightarrow\quad I_\theta(t)<0.}
\]
This removes the need to estimate the infinitely many spectral bands separately.

## 3. Exact scalar reduction

The primitive representation is
\[
H_{\theta,t}(x)=\frac1{F_\theta(t)}
\int_0^x S_{\theta,t}(s)\,ds,
\]
where
\[
S_{\theta,t}(x)=f_\theta''(x)-2h f_\theta'(x)+(h^2+A)f_\theta(x),
\quad h=h_\theta(t),\quad A=A_\theta(t).
\]
Because \(H_{\theta,t}(0)=H_{\theta,t}(t)=0\), integration by parts gives
\[
M_\theta(u,t)=-\frac1{uF_\theta(t)}
\int_0^t e^{ux}S_{\theta,t}(x)\,dx.
\]
A second integration by parts, using
\[
\frac{f_\theta'(t)}{f_\theta(t)}
=h-\frac Ah,
\]
yields
\[
\boxed{
F_\theta(t)M_\theta(u,t)=
\frac1u\left[
e^{ut}f_\theta(t)\left(u+h+\frac Ah\right)
-\big((u+h)^2+A\big)
\int_0^t e^{ux}f_\theta(x)\,dx
\right].
}
\]
Therefore the single scalar inequality
\[
\boxed{
\frac{\int_0^t e^{u(x-t)}f_\theta(x)\,dx}{f_\theta(t)}
>
\frac{u+h+A/h}{(u+h)^2+A}
}
\tag{3.1}
\]
at \(u=\rho_2\) is sufficient for the full weighted spectral integral to be negative.

## 4. Dimensionless form

Set
\[
\alpha=ut,\qquad H=th_\theta(t),\qquad \mathcal A=t^2A_\theta(t).
\]
Then (3.1) becomes
\[
\boxed{
\frac{\int_0^1 e^{\alpha(y-1)}
\,f_\theta(ty)/f_\theta(t)\,dy}{1}
>
\frac{\alpha+H+\mathcal A/H}
{(\alpha+H)^2+\mathcal A}.
}
\tag{4.1}
\]
This form is convenient for interval arithmetic: all quantities are dimensionless, and the integral is over a fixed interval.

## 5. Next computational task and acceptance criteria

For the actual frozen Robin benchmark, compute
\[
\mathcal Q_\theta(t)=
\frac{\int_0^1 e^{\rho_2t(y-1)}
f_\theta(ty)/f_\theta(t)\,dy}
{\left[\rho_2t+th_\theta(t)+t^2A_\theta(t)/(th_\theta(t))\right]/
\left[(\rho_2t+th_\theta(t))^2+t^2A_\theta(t)\right]}.
\]
The sufficient condition is \(\mathcal Q_\theta(t)>1\).

The first calculation should be an outward-rounded interval evaluation on the already certified finite-time bridge, using the frozen \(\rho_2\), exact transfer factor and the same raw CDF error control. If the lower endpoint is positive uniformly after subtracting one, the weighted spectral integral is closed on that bridge. If not, the interval output will identify the parameter box where a sharper analytic estimate is needed.

No numerical value for \(\mathcal Q_\theta(t)\) is asserted in this note. The reduction is exact; the scalar inequality (3.1) remains to be certified.
