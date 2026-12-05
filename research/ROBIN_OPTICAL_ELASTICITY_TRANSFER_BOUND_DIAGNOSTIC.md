# Diagnostic: reuse limits of the existing fourth-order optical constants

## 1. Existing constants and their domain

The archived file `robin_score_optical_fourth_order_constants.py` derives the following coarse bounds for the logarithmic correction in the **base-score \(X\)-only density**:
\[
|\ell''|<3.2\times10^3,\qquad
|\ell'''|<5.6\times10^7,\qquad
|\ell''''|<2.24\times10^{12},
\]
on \(0<t\le t_0=0.0015\). These constants arise from the \(X\)-only factorization and its reflected-path estimates. They are not yet bounds for the \(\theta\)-dependent convolution CDF correction \(\ell_\theta=\log(F_\theta/F_{\theta,0})\).

## 2. Test against the new elasticity perturbation criterion

The interpolation-family optical criterion is
\[
\mathcal R_\theta(t):=
30q_2+14q_3+2q_4+
\frac{q_2q_3+q_3^2+q_2q_4}{16}<1,
\]
where
\[
q_2=t^2|\ell_\theta''|,\quad
q_3=t^3|\ell_\theta'''|,\quad
q_4=t^4|\ell_\theta''''|.
\]
For diagnostic purposes only, insert the three \(X\)-only constants above. This gives
\[
q_2=3200t^2,\quad q_3=5.6\times10^7t^3,\quad
q_4=2.24\times10^{12}t^4.
\]
The resulting upper-bound polynomial is
\[
\begin{aligned}
\mathcal R_{\rm X,diag}(t)
={}&30(3200t^2)+14(5.6\times10^7t^3)
+2(2.24\times10^{12}t^4)\\
&+\frac{(3200t^2)(5.6\times10^7t^3)
+(5.6\times10^7t^3)^2
+(3200t^2)(2.24\times10^{12}t^4)}{16}.
\end{aligned}
\]
An 80-digit Decimal calculation gives:

| \(t\) | \(\mathcal R_{\rm X,diag}(t)\) |
|---:|---:|
| 0.0015 | 25.5494206125 |
| 0.0010 | 5.3606552 |
| 0.0008 | 2.298028490752 |
| 0.0007 | 1.39167764834 |
| 0.0006 | 0.784542917376 |
| 0.0005 | 0.4020104125 |

The unique positive solution of \(\mathcal R_{\rm X,diag}(t)=1\) in this range is
\[
t_{\rm diag}=0.0006406030422607766401879\ldots.
\]
Using the worst-case \(\beta_{\max}=1/16\), the corresponding saddle threshold is
\[
u_{\rm diag}=\sqrt{\frac{\beta_{\max}}{t_{\rm diag}}}
=9.87746524545\ldots.
\]

## 3. Correct interpretation

This calculation does **not** certify the interpolation-family optical tail, because the input constants belong to the \(X\)-only density correction, whereas the target is the CDF correction for \(X+Z_\theta\). It is a diagnostic showing that even the existing \(X\)-only coarse fourth-derivative bound is too weak to close the perturbation criterion at \(t=0.0015\) or at the whole \(u\ge4\) boundary.

It does identify a useful engineering target: if a fresh derivation proves comparable \(\theta\)-uniform bounds for the full convolution correction, the simple absolute-value perturbation criterion becomes effective only for approximately \(t<6.4061\times10^{-4}\), i.e. \(u>9.8775\) under the worst-case \(\beta\).

The band between \(u=4\) and this threshold should therefore be handled by an enlarged compact Arb cover, unless sharper correlated derivative estimates for the full \(\ell_\theta\) are obtained.

## 4. Next step

1. Do not copy the \(X\)-only constants into the \(\theta\)-dependent CDF certificate.
2. Extend the compact fourth-moment calculation to cover at least \(u\in[4,10]\), deriving a fresh strip majorant for that wider saddle range.
3. Independently derive full \(X+Z_\theta\) optical correction jets if the compact cover becomes too expensive.
4. Keep the final optical acceptance condition \(\mathcal R_\theta(t)<1\) unchanged.

No new spectral roots were computed. This is an exact diagnostic from already archived constants and the previously derived perturbation inequality.
