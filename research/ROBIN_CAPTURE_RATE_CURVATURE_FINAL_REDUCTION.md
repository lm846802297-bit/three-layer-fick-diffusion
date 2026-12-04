# Original capture-rate ratio: corrected final-curvature reduction

## 1. Exact reduction

For the frozen static equal-resistance three-layer Fick-Robin benchmark, put

\[
a=L_1,\quad c=\lambda_2,\quad b=R_1,\quad
\alpha=c-a,\quad\beta=b-c.
\]

The original capture-rate ratio is

\[
r(t)=\frac{bM_Z}{a}\frac{F_T'(t)-\alpha F_T(t)}
{F_X'(t)+\beta F_X(t)}
=\frac{bM_Z}{a}\frac{F_T}{F_X}
\frac{h_T-\alpha}{h_X+\beta}.
\]

Its positive domain is \(0<t<t_\star\), where \(h_T(t_\star)=\alpha\).

The exact logarithmic curvature is

\[
\boxed{\mathcal C(t)=(\log r(t))''=-\Delta(t)+\mathcal R(t),}
\qquad \Delta=h_X'-h_T',
\]

with

\[
\begin{aligned}
\mathcal R={}&
\frac{h_T''}{h_T-\alpha}-\frac{(h_T')^2}{(h_T-\alpha)^2}\\
&-\frac{h_X''}{h_X+\beta}+\frac{(h_X')^2}{(h_X+\beta)^2}.
\end{aligned}
\]

The exact remaining target is \(\mathcal R<\Delta\). The stronger sufficient target \(\mathcal R<0\) is the current candidate.

## 2. Correct CDF transfer convention

The analytic optical main-path factor gives

\[
R_X(h)=\frac{1+Gh^2}{(1+4h/5)(1+Bh^2)},\qquad
R_Z(h)=\frac{1+4h/5}{1+4h}\frac{1+Bh^2}{1+Lh^2},
\]

with \(R_\theta=R_XR_Z^\theta\). The separate density-tilt normalization involving \(c=\lambda_2\) cancels in the CDF normalization; it is not an extra \((1+ch^2)\) transfer zero. The corrected CDF contour source uses this convention.

## 3. Corrected threshold and point diagnostics

The corrected CDF contour calculation brackets the positive-domain endpoint by

\[
\boxed{t_\star\in(0.115214306249,\,0.115214326249).}
\]

Using the corrected CDF contour moments with 60-digit mpmath interval arithmetic, 257 Gaussian nodes, step \(1/32\), cutoff 8, and outward moment radius \(1.3\times10^{-10}\), 13 point intervals were checked:

\[
\begin{gathered}
t=0.025,\ 0.03,\ 0.04,\ 0.05,\ 0.06,\ 0.07,\ 0.08,\\
0.09,\ 0.095,\ 0.10,\ 0.102,\ 0.103,\ 0.104.
\end{gathered}
\]

At every listed point, the interval upper bounds satisfy

\[
\boxed{\mathcal R(t)<0,\qquad \mathcal C(t)<0.}
\]

These are point checks, not a continuous curvature certificate. The earlier finite-mode N=400/600/800 threshold estimates near 0.1046 disagree with the corrected CDF contour and are no longer used as theorem inputs.

## 4. Analytic endpoint structure

The corrected short-time CDF expansion has the form

\[
F_\theta(t)=K_\theta t^{-1/2}e^{-\beta_\theta/t}
\left(1+a_{1,\theta}t+O(t^2)\right),
\]

with

\[
\beta_X=\frac{(7/22)^2}{4},\qquad
\beta_T=\frac{(1/2)^2}{4},
\]

\[
a_{1,X}=\frac{2(-4/5)}{7/22},\qquad
a_{1,T}=\frac{2(-4)}{1/2}.
\]

Consequently,

\[
\mathcal R(t)=R_0+O(t),
\]

where

\[
R_0=
\frac{2(a_{1,T}-\alpha)}{\beta_T}-\frac{1}{4\beta_T^2}
-\frac{2(a_{1,X}+\beta)}{\beta_X}+\frac{1}{4\beta_X^2}
\simeq -245.96<0.
\]

At the other endpoint, write

\[
h_T(t)-\alpha=(t_\star-t)g(t),\qquad
g(t_\star)=-h_T'(t_\star)>0.
\]

Then

\[
\mathcal R(t)=-\frac{1}{(t_\star-t)^2}+O(1),
\qquad t\uparrow t_\star,
\]

so the threshold-side curvature is strictly negative sufficiently close to \(t_\star\).

## 5. Remaining proof task

The remaining compact interval is bounded away from both the optical origin and the threshold. It requires a continuous outward-rounded proof of

\[
\boxed{\mathcal R(t)<\Delta(t)}
\]

throughout that interval; if possible, prove the stronger \(\mathcal R(t)<0\). The corrected \(\Delta\)-certificate covers \([0.025,0.14]\), with lower bound \(0.1906902045\). The continuous \(\mathcal R\)-cover is not yet complete.

The short-time and first-spectral-edge components of the all-time \(\Delta\)-proof are also being checked against the corrected CDF transfer convention before the global auxiliary theorem is reassembled.
