# First-edge left optical endpoint: monotonicity certificate

## 1. Result

For the fixed kappa=4 three-layer Robin benchmark, define
\[
q_X=(\log f_X)',\qquad C_X=-q_X',\qquad G_X=f_XC_X.
\]
Using the previously certified optical expansion of f_X, this note proves
\[
\boxed{G_X'(t)>0,\qquad 0<t\le t_0=0.0015.}
\]

This gives a direct upper bound for the left endpoint contribution to the first-edge curvature expectation.

## 2. Optical derivative bounds

The existing transfer-matrix expansion has the form
\[
\log f_X(t)=\log K_X+ct+\log g_q(t)+\ell(t),
\]
where
\[
g_q(t)=\frac{D-2t}{4\sqrt{\pi}t^{5/2}}e^{-D/(4t)},
\qquad D=\frac{49}{484}.
\]
Put A=D/4 and B=5/2. Then
\[
q_X(t)=\frac{A}{t^2}-\frac Bt-\frac{2}{D-2t}+\ell'(t),
\]
\[
C_X(t)=\frac{2A}{t^3}-\frac B{t^2}
+\frac{4}{(D-2t)^2}-\ell''(t),
\]
and
\[
q_X''(t)=\frac{6A}{t^4}-\frac{2B}{t^3}
-\frac{16}{(D-2t)^3}+\ell'''(t).
\]

The archived optical fourth-order calculation supplies the coarse bounds
\[
|\ell'|<8.6,\qquad |\ell''|<3200,\qquad
|\ell'''|<5.6\times10^7
\]
on 0<t<=t0.

Consequently, with
\[
c_1=\frac{2}{D-2t_0}+8.6,\quad
c_2=3200,\quad c_3=5.6\times10^7,
\]
we have
\[
q_X\ge \frac{A}{t^2}-\frac Bt-c_1,
\]
\[
C_X\ge \frac{2A}{t^3}-\frac B{t^2}-c_2,
\]
\[
q_X''\le \frac{6A}{t^4}+c_3.
\]

## 3. One endpoint check proves the full interval

The two factors
\[
a_1(t)=A-Bt-c_1t^2,\qquad
a_2(t)=2A-Bt-c_2t^3
\]
are positive and strictly decreasing on (0,t0]. Therefore
\[
\begin{aligned}
t^5(q_XC_X-q_X'')
&\ge a_1(t)a_2(t)-6At-c_3t^5\\
&\ge a_1(t_0)a_2(t_0)-6At_0-c_3t_0^5.
\end{aligned}
\]
The right-hand side is strictly positive. The 70-digit outward interval checker gives
\[
\boxed{
t_0^5(q_XC_X-q_X'')
>7.79009246\times10^{-4}.
}
\]
Since f_X>0,
\[
G_X'=f_X(q_XC_X-q_X'')>0.
\]

The same calculation gives
\[
q_X(t_0)>9553.22,\qquad
C_X(t_0)>1.3884158\times10^7.
\]

## 4. Consequence for the first-edge endpoint integrals

Let t lie near the theta=1 first-edge root and set epsilon=t0. Since t-epsilon>z_*, the Z-density is decreasing on [t-epsilon,t]. Hence
\[
\boxed{
\frac1{f_T(t)}\int_0^\varepsilon
f_X(u)C_X(u)f_Z(t-u)\,du
\le
\frac{\varepsilon G_X(\varepsilon)f_Z(t-\varepsilon)}
{f_T(t)}.
}
\tag{4.1}
\]

For the right endpoint, the first-edge time box lies below the unique minimum of q_X. On [t-epsilon,t], q_X<0, so f_X is decreasing; q_X''>0 implies C_X'=-q_X''<0, so C_X is also decreasing. Therefore
\[
\boxed{
\frac1{f_T(t)}\int_{t-\varepsilon}^t
f_X(u)C_X(u)f_Z(t-u)\,du
\le
\frac{f_X(t-\varepsilon)C_X(t-\varepsilon)F_Z(\varepsilon)}
{f_T(t)}.
}
\tag{4.2}
\]

At the 400-mode point diagnostic, the right sides of (4.1) and (4.2) are approximately 56.97 and 10.14, respectively. These are point values used to size the interval boxes; their outward interval propagation remains part of the final first-edge certificate.

## 5. Verification and scope

The monotonicity assertion is an outward interval result and reuses the optical derivative bounds already archived in:
- robin_score_optical_fourth_order_constants.py;
- ROBIN_SCORE_THIRD_CUMULANT_SHORT_TIME_ANALYTIC.md;
- robin_brascamp_lieb_short_time_certificate.py.

It closes the structural monotonicity needed for the left optical endpoint. The numerical endpoint factors, first-edge root, five projection moments, and final crossing margin still require a joint outward interval enclosure. No first-edge crossing theorem is claimed by this note alone.
