# Exact one-crossing theorem for the equal-resistance benchmark

## Statement

For
\[
\kappa=4,\qquad
(w_1,w_2,w_3)=\left(\frac{25}{66},\frac4{33},\frac12\right),
\qquad
(D_1,D_2,D_3)=\left(25,\frac14,1\right),
\]
with a source at \(x_0=1/2\), the physical cumulative-capture difference
\[
\Delta_{\rm cap}(t)=A_L(t)-A_R(t)
\]
has exactly one positive-time zero, and that zero is simple. Its certified bracket is
\[
\boxed{0.06411105444155<t_{\rm cross}<0.06411105444156.}
\]

The current strict-log-concavity certificate gives
\[
(\log r)''<0\quad(0<t<t_\star),\qquad
r(0+)=r(t_\star)=0,\qquad r(t)<0\quad(t>t_\star),
\]
where \(r=G_R'/G_L'\) and
\[
0.10462124<t_\star<0.10462125.
\]
Consequently, \(r\) has a unique strict maximum at some \(t_m\in(0,t_\star)\), with \(r'>0\) before \(t_m\) and \(r'<0\) after it on the positive domain.

## Equal-resistance normalization

The two total branch resistances, including the Robin wall resistance, are
\[
\mathcal Q_L=\frac1\kappa+\frac{w_1}{D_1}+\frac{w_2}{D_2}
=\frac14+\frac1{66}+\frac{32}{66}=\frac34,
\]
\[
\mathcal Q_R=\frac1\kappa+\frac{w_3}{D_3}
=\frac14+\frac12=\frac34.
\]
The zero-frequency Green resolvent therefore gives
\[
A_L(\infty)=\frac{\mathcal Q_R}{\mathcal Q_L+\mathcal Q_R}
=\frac12,\qquad
A_R(\infty)=\frac{\mathcal Q_L}{\mathcal Q_L+\mathcal Q_R}
=\frac12.
\]
Thus \(\gamma=A_L(\infty)/A_R(\infty)=1\) and \(\Delta_{\rm cap}(\infty)=0\).

## Weighted-average argument

Set
\[
S(t)=\frac{G_R(t)}{G_L(t)},\qquad t>0.
\]
Positivity of the heat kernel gives \(F_L,F_R,F_L',F_R'>0\) for \(t>0\), hence \(G_L,G_R>0\). Also \(G_L(0)=G_R(0)=0\), \(G_L'>0\), and \(G_R'=rG_L'\). Thus
\[
S(t)=\frac{\int_0^t r(u)G_L'(u)\,du}
{\int_0^t G_L'(u)\,du},
\qquad
S'(t)=\frac{G_L'(t)}{G_L(t)}[r(t)-S(t)].
\]
In particular, \(S(0+)=0\), while \(S(\infty)=1\) because \(G_L,G_R\to1\).

Define
\[
B(t)=G_L(t)[r(t)-S(t)]=G_L(t)r(t)-G_R(t).
\]
Then
\[
B'(t)=G_L(t)r'(t).
\]
The strict log-concavity and zero endpoint limits of \(r\) imply that \(r\) strictly increases up to \(t_m\), then strictly decreases to zero at \(t_\star\). Hence \(B(0+)=0\), \(B\) strictly increases on \((0,t_m)\), and strictly decreases on \((t_m,t_\star)\). Moreover,
\[
B(t_\star)=-G_L(t_\star)S(t_\star)<0.
\]
It follows that \(B\) has exactly one zero \(t_S\in(t_m,t_\star)\). For \(t\ge t_\star\), \(r(t)<0<S(t)\), so \(S'(t)<0\) there as well. Therefore \(S\) strictly increases up to \(t_S\) and strictly decreases thereafter.

Since \(S\) decreases strictly to its limit \(1\) after its unique maximum, \(S(t)>1\) for every finite \(t\ge t_S\), so \(S(t_S)>1\). Together with \(S(0+)=0\) and strict increase on \((0,t_S)\), this proves that \(S\) crosses the level \(1\) exactly once, upward. The derivative is strictly positive at the crossing.

## Transfer to the physical capture difference

The first-mode identity becomes
\[
J(t)=(\partial_t+\lambda_1)\Delta_{\rm cap}(t)
=\frac{\lambda_1}{2}[G_L(t)-G_R(t)]
=\frac{\lambda_1}{2}G_L(t)[1-S(t)].
\]
Thus \(J\) is positive before the unique upward crossing of \(S=1\), and negative after it. For
\[
Y(t)=e^{\lambda_1t}\Delta_{\rm cap}(t),
\]
we have \(Y'=e^{\lambda_1t}J\), so \(Y\) first strictly increases and then strictly decreases.

Let \(\phi_n\) be the real \(L^2(0,1)\)-normalized eigenfunctions of the Robin operator. The spectral expansion is
\[
\Delta_{\rm cap}(t)=-\sum_{n\ge1}c_ne^{-\lambda_nt},
\qquad
c_n=\frac{\kappa}{\lambda_n}\phi_n(1/2)
[\phi_n(0)-\phi_n(1)],
\]
because \(\Delta_{\rm cap}(\infty)=0\). The archived interval certificate gives
\[
0.08360<c_1<0.08361.
\]
Consequently,
\[
\lim_{t\to\infty}Y(t)=-c_1<0.
\]
Since \(Y(0)=0\), its single-maximum shape and negative limit imply exactly one positive-time zero. The zero lies on the strictly decreasing branch, so it is simple.

## Archived numerical certificate and provenance

The crossing bracket is independently certified by the 112-mode interval spectral expansion. At its left endpoint the certified value of \(\Delta_{\rm cap}\) is positive; at its right endpoint it is negative. The omitted spectral tail is bounded using the archived trace estimate and Gaussian eigenvalue lower bound. The source uses Sturm-indexed eigenvalue brackets and interval arithmetic.

- Source: research/certify_benchmark_comparison.py
- Mode support: research/manuscript_modes.py
- Interval helper: research/certify_theta_one_edge.py
- Native output: research/certify_benchmark_comparison_output.txt
- Provenance: research/certify_benchmark_comparison_provenance.json

The original source snapshot is commit 23d65c0b3d142b371def40cef8e91dfe044e2baa on manuscript/completion. The numerical certificate and its output are reused unchanged; no modal roots, residues, or interval panels are recomputed for the current manuscript.
