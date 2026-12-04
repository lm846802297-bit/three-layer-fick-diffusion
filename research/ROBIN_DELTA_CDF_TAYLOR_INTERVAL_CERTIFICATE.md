# Corrected continuous CDF-contour certificate for the Robin reverse-hazard gap

## Result

For the fixed static equal-resistance three-layer Fick-Robin benchmark with \(\kappa=4\), the corrected CDF contour calculation proves

\[
\boxed{\Delta(t)=h_X'(t)-h_T'(t)>0.1906902045>0,
\qquad 0.025\le t\le0.14.}
\]

The continuous cover contains 214 accepted rational time boxes, zero unresolved boxes, and maximum bisection depth 4. The smallest outward lower bound is

\[
\boxed{\min_{I\text{ in cover}}\underline{\Delta(I)}
>0.19069020450115203857421875.}
\]

## Exact CDF transfer factor

The CDF-normalized non-reflected transfer factor is

\[
R_X(h)=\frac{1+Gh^2}{(1+4h/5)(1+Bh^2)},
\qquad
R_Z(h)=\frac{1+4h/5}{1+4h}\frac{1+Bh^2}{1+Lh^2},
\]

and

\[
\boxed{R_\theta(h)=R_X(h)R_Z(h)^\theta.}
\]

The constants are enclosed by

\[
G\in[5.85153416378,5.85153416390],
\]
\[
\sqrt B\in[4.57785945620680872,4.57785945620680874],
\qquad L\in[14.2330872273,14.2330872276].
\]

The common density-tilt normalization involving \(c=\lambda_2\) cancels in the CDF normalization. It does not generate an additional independent transfer zero \((1+ch^2)\). The earlier helper inserted this factor into the CDF transfer and therefore did not implement the transfer factor in the analytic optical main-path derivation. The present source removes it.

## Continuous interval calculation

For a rational time box \([t_-,t_+]\), set

\[
t_0=\frac{t_-+t_+}{2},\qquad
\delta=\frac{t-t_0}{t_0},\qquad
u_\theta=\frac{7/22+(2\theta/11)}{2\sqrt{t_0}}.
\]

On the fixed contour \(p=u_\theta+s+iy\), the exponent is expanded with

\[
e^{H\delta}=1+H\delta+\frac{H^2\delta^2}{2}+R_3,
\qquad
|R_3|\le\frac{|H\delta|^3e^{|H\delta|}}6,
\]

where \(H=p^2-u_\theta^2\). The two endpoint CDFs \(F_X=F_0\) and \(F_T=F_1\) are evaluated with the corrected full reflection/transmission denominator. The normalized CDF moments give

\[
j_1=J_1/J_0,\qquad j_2=J_2/J_0,
\]

and the exact cumulant relation

\[
\boxed{j_1^2-j_2=-t_0^2h_\theta'(t_0)=t_0^2A_\theta(t_0).}
\]

All coefficient sums, the time interval, Taylor remainder, reflected paths, and contour quadrature error are propagated with outward Arb/Acb arithmetic. The common conservative CDF moment radius is \(10^{-6}\).

## Cover and acceptance

- Exact domain: \([1/40,7/50]=[0.025,0.14]\).
- Initial rational slabs: 87.
- Accepted final boxes: 214.
- Unresolved boxes: 0.
- Maximum bisection depth: 4.
- Minimum outward lower bound: \(0.19069020450115203857421875\).

Every final box has a strictly positive lower bound, so the corrected contour certificate establishes \(\Delta(t)>0\) continuously on the full interval.

## Runtime and reproducibility

- Source: robin_delta_taylor_cover.py
- Frozen input: robin_delta_taylor_cover_input.json
- Native output: robin_delta_taylor_cover_output.txt
- Provenance: robin_delta_taylor_cover_provenance.json
- Runtime: Python 3.13.5, python-flint 0.9.0, Arb/Acb at 100-bit precision
- Platform: Linux 6.18.64 x86_64; Intel Xeon Platinum 8370C, 5 visible CPU cores; GPU not used

The finite-mode residue calculation is retained as a separate diagnostic only. The proof is the continuous corrected CDF contour cover, not the finite-mode sample.

## Scope of this correction

This certificate replaces the earlier 87-box, \(1.819659\ldots\) result. That earlier run included the extra \((1+ch^2)\) CDF factor. The corrected certificate is the one to cite. The short-time and first-spectral-edge proof components are being audited separately for consistency with the same CDF-normalized transfer convention before the full all-time reverse-hazard theorem is reassembled.
