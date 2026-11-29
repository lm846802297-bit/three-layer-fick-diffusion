# Robin first spectral-edge curvature: endpoint signs and a conditional unique-crossing theorem

## 1. The first-edge quantity

Fix \(u>0\) and \(0\le\theta\le1\). Let
\[
R_{u,\theta}(t)
=\frac{\int_0^t e^{-u(t-x)}f_\theta(x)\,dx}{F_\theta(t)},
\qquad
Q_{u,\theta}(t)=R_{u,\theta}''(t).
\]
The exact ODE is
\[
R'=h_\theta-(u+h_\theta)R,
\tag{1.1}
\]
and
\[
Q=[(u+h_\theta)^2+A_\theta]R
-[h_\theta(u+h_\theta)+A_\theta].
\tag{1.2}
\]
At every zero of \(Q\),
\[
\boxed{
Q'=
\frac{u[(u+h_\theta)h_\theta''-3A_\theta^2]}
{(u+h_\theta)^2+A_\theta}.
}
\tag{1.3}
\]

## 2. Short-time sign: the first-edge curvature starts negative

Let the optical length of \(X_c+Z_\theta\) be
\[
d_\theta=d_X+\theta\delta_\ell,
\qquad
\beta_\theta=\frac{d_\theta^2}{4}.
\]
The short-time saddle gives
\[
F_\theta(t)\sim C_\theta t^{-1/2}e^{-\beta_\theta/t},
\qquad
f_\theta(t)\sim \frac{\beta_\theta}{t^2}F_\theta(t).
\]
For fixed \(u>0\), the conditional age \(D_{\theta,t}=t-(X_c+Z_\theta)\) satisfies
\[
\frac{D_{\theta,t}}{t^2}\ \Longrightarrow\
\operatorname{Exp}(\beta_\theta).
\]
Equivalently, after setting \(y=t^2z\) in its density,
\[
\frac{t^2f_\theta(t-t^2z)}{F_\theta(t)}
\longrightarrow \beta_\theta e^{-\beta_\theta z}.
\]
The exponential moment therefore has the leading profile
\[
R_{u,\theta}(t)
=1-\frac{u}{\beta_\theta}t^2+O(t^3),
\]
provided the optical saddle expansion is differentiated twice with a uniform remainder (the required derivative expansion follows by applying the same Laplace method to the first two (t)-derivatives of the conditional-age integral). It then gives
\[
\boxed{
Q_{u,\theta}(t)
=-\frac{2u}{\beta_\theta}+O(t)<0
\qquad(t\downarrow0).
}
\tag{2.1}
\]
The conclusion holds for each fixed (u>0), uniformly in (	hetain[0,1]) once the differentiated optical expansion is uniform in (	heta). Weak convergence of (D_{	heta,t}/t^2) alone is not used to infer a derivative asymptotic.

## 3. Late-time sign

The first-pole expansion and the spectral gap \(\eta_2<\rho_2\) give
\[
\boxed{
Q_{u,\theta}(t)
=\frac{\eta_2^2B_\theta}{u-\eta_2}
e^{-\eta_2t}(1+o(1))>0
}
\tag{3.1}
\]
uniformly for \(u\ge\rho_2\) and \(0\le\theta\le1\). Thus, for the first spectral edge \(u=\rho_2\), \(Q_{\rho_2,\theta}\) starts negative and is eventually positive. It has at least one zero.

## 4. A sufficient condition for exactly one zero

Suppose on an interval \(t\ge t_0\) that
\[
h_\theta(t)<\frac u2,\qquad
(\log h_\theta)''(t)\ge0.
\tag{4.1}
\]
Write \(A_\theta=-h_\theta'\). Log-convexity gives
\[
h_\theta h_\theta''-(h_\theta')^2\ge0
\quad\Longrightarrow\quad
h_\theta''\ge\frac{A_\theta^2}{h_\theta}.
\]
Consequently
\[
\begin{aligned}
(u+h_\theta)h_\theta''-3A_\theta^2
&\ge
\frac{u+h_\theta}{h_\theta}A_\theta^2-3A_\theta^2\\
&=\frac{u-2h_\theta}{h_\theta}A_\theta^2>0.
\end{aligned}
\tag{4.2}
\]
By (1.3), every zero of \(Q_{u,\theta}\) in this interval is an upward crossing.

If \(Q_{u,\theta}(t_0)<0\), and (4.1) holds for every \(t\ge t_0\), then \(Q_{u,\theta}\) has at most one zero after \(t_0\). If its late-time limit is positive in the asymptotic sense of (3.1), it has exactly one zero and remains positive thereafter.

For the first Robin edge, this yields the conditional theorem:
\[
\boxed{
\begin{gathered}
h_\theta(t)<\frac{\rho_2}{2},\quad
(\log h_\theta)''(t)\ge0
\quad(t\ge t_0),\\
Q_{\rho_2,\theta}(t_0)<0
\end{gathered}
\Longrightarrow
Q_{\rho_2,\theta}\text{ has exactly one upward zero on }[t_0,\infty).
}
\tag{4.3}
\]
The hypothesis is a log-convexity statement about the reverse hazard itself, stronger than \(h_\theta''>0\). It has not yet been proved for the full Robin interpolation.

## 5. Why this is the right next lemma

The spectral-edge reduction says that if \(H_{\theta,t}\) has one positive-to-negative sign change, then
\[
Q_{\rho_2,\theta}(t)\ge0
\quad\Longrightarrow\quad
J_\theta''(t)\ge0.
\]
Section 4 gives a possible way to control the sign of \(Q_{\rho_2,\theta}\) after its unique zero. The corrected sufficient structural lemma is therefore
\[
\boxed{
(\log h_\theta)''\ge0
\quad\text{once }h_\theta<\frac{\rho_2}{2},
\qquad 0\le\theta\le1.
}
\tag{5.1}
\]
A proof of (5.1), together with the one-crossing inequality for \(H_{\theta,t}\), would close the spectral-edge route. If (5.1) fails, the exact zero derivative (1.3) still identifies the weaker condition that must be proved:
\[
(u+h_\theta)h_\theta''>3A_\theta^2.
\]

## 6. Status

Established:

- \(Q_{u,\theta}(t)<0\) as \(t\downarrow0\) for fixed \(u>0\);
- \(Q_{u,\theta}(t)>0\) for sufficiently large \(t\), uniformly over \(u\ge\rho_2\) and \(\theta\in[0,1]\);
- the exact derivative at every zero of \(Q\);
- a conditional unique-upward-crossing theorem under reverse-hazard log-convexity.

Open:

- prove or disprove \((\log h_\theta)''\ge0\) after \(h_\theta<\rho_2\);
- establish the one-crossing property of \(H_{\theta,t}\) in the middle-time region;
- combine the edge test with the existing short-time result and the uniform late-time result.

No numerical scan or new spectrum computation is used.
