# Analytic positivity of the reverse-hazard gap at the origin

## 1. Result

For the fixed three-layer Fick-Robin benchmark,
\[
\Delta(t)=h_X'(t)-h_T'(t).
\]
The complete optical CDF-transfer certificate gives, uniformly for \(u_\theta\ge4\),
\[
q_2^{(\theta)}=t^2|\ell_\theta''(t)|<0.021342004,
\qquad \theta=0,1.
\]
For \(0<t\le10^{-4}\),
\[
u_T=\frac1{4\sqrt t}\ge25,\qquad
u_X=\frac7{44\sqrt t}\ge\frac{175}{11}>4.
\]
Thus the optical derivative bound applies to both endpoints.

The exact short-time CDF-hazard expansion is
\[
h_\theta(t)=\frac{\beta_\theta}{t^2}
-\frac1{2t}+c+\ell_\theta'(t),
\]
where
\[
\beta_T=\frac1{16},\qquad \beta_X=\frac{49}{1936}.
\]
Differentiating and subtracting cancels the common \(1/(2t^2)\) and common-tilt terms:
\[
\Delta(t)=
\frac{2(\beta_T-\beta_X)}{t^3}
+\ell_X''(t)-\ell_T''(t).
\]
The leading coefficient is exactly
\[
2(\beta_T-\beta_X)
=2\left(\frac1{16}-\frac{49}{1936}\right)
=\frac9{121}.
\]
Therefore
\[
\begin{aligned}
\Delta(t)
&\ge\frac9{121t^3}
-\frac{0.021342004+0.021342004}{t^2}\\
&=\frac1{t^3}\left(\frac9{121}-0.042684008t\right).
\end{aligned}
\]
For \(0<t\le10^{-4}\),
\[
\frac9{121}-0.042684008t
\ge
\frac9{121}-4.2684008\times10^{-6}
=0.0743758968884562.
\]
Hence
\[
\boxed{
\Delta(t)>\frac{0.0743758968884562}{t^3}>0,
\qquad 0<t\le10^{-4}.
}
\]
At the right endpoint this gives
\[
\Delta(10^{-4})>7.4375896888\times10^{10}.
\]

## 2. Reused optical certificate

The bound \(q_2<0.021342004\) is the complete optical-tail result, including the main path, all powers of the first reflected factor, the \(v_2/e_2\) paths, the \(v e_3\) path, and the transmission-denominator corrections. It is recorded in ROBIN_ELASTICITY_OPTICAL_MAINPATH_ANALYTIC_BOUND.md, Section 8, and its native output robin_elasticity_complete_optical_q2q3_bounds_output.txt.

No new spectral roots, residues, numerical time grids, or optical coefficients are introduced here. The only new calculation is the exact rational simplification of the leading coefficient and the final outward lower bound.

## 3. Full reverse-hazard gap coverage

The independent continuous certificates cover:

| Time interval | Method | Result |
|---|---|---|
| \(0<t\le10^{-4}\) | Analytic optical expansion | \(\Delta>0.0743758968884562/t^3\) |
| \([10^{-4},0.0015]\) | 273 geometric interval panels | \(\Delta>2.0817709\times10^7\) |
| \([0.0015,0.025]\) | 108 adaptive interval panels | \(\Delta>4083.7186872\) |
| \([0.025,0.070]\) | 180 interval panels | \(\Delta>121.1386367\) |
| \([0.070,\infty)\) | Scalar comparison | \(\mathcal D(0.035)>16.6704063459\) |

Consequently,
\[
\boxed{\Delta(t)>0\qquad\forall\,t>0.}
\]

## 4. Consequence for the capture-rate ratio

The exact decomposition is
\[
(\log r(t))''=-\Delta(t)+\mathcal R(t).
\]
Thus, once the full-domain curvature-component theorem
\[
\mathcal R(t)<0,\qquad 0<t<t_\star
\]
has passed its independent certificate audit, the two results combine to give
\[
\boxed{(\log r(t))''<0,\qquad 0<t<t_\star.}
\]
This final implication uses the strict positivity of \(\Delta\) proved above and the separate strict negativity of \(\mathcal R\).
