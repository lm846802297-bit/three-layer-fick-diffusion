# Continuous interval certificate for the reverse-hazard gap on the middle interval

## 1. Result

For the fixed three-layer Fick-Robin benchmark
\[
\kappa=4,\quad
(w_1,w_2,w_3)=\left(\frac{25}{66},\frac4{33},\frac12\right),\quad
(D_1,D_2,D_3)=\left(25,\frac14,1\right),
\]
define
\[
\Delta(t)=h_X'(t)-h_T'(t).
\]
The corrected CDF-contour Taylor calculation certifies
\[
\boxed{\Delta(t)>121.1386367095>0,\qquad
\frac1{40}\le t\le\frac7{100}.}
\]
All 180 equal rational panels pass without subdivision. The weakest panel is
\[
\left[\frac{279}{4000},\frac7{100}\right],
\]
with outward lower bound
\[
121.138636709546101627502433262725973381249361674887472660454.
\]

## 2. Exact CDF transfer and reverse-hazard derivative

The normalized CDF transfer is
\[
R_\theta(p)=R_X(p)R_Z(p)^\theta,\qquad 0\le\theta\le1,
\]
where
\[
R_X(p)=\frac{1+Gp^2}{(1+\frac45p)(1+Bp^2)},\qquad
R_Z(p)=\frac{1+\frac45p}{1+4p}\frac{1+Bp^2}{1+Lp^2}.
\]
The common density-tilt normalization \(c=\lambda_2\) cancels in the CDF normalization and is not an additional transfer zero.

The reflected factors use path lengths \(5/33,16/33,1\). Put
\[
e_j(p)=\exp(-L_jp/\beta),\quad
w=\frac{1-\frac45p^{-1}\beta}{1+\frac45p^{-1}\beta},\quad
v=\frac{1-4p^{-1}\beta}{1+4p^{-1}\beta},
\]
with the exact \(n_1,v_2\) factors retained in the source. The transfer is evaluated as
\[
\mathcal T_\theta(p)=\exp(\theta\ell_Z(p))\,\mathcal T_X(p),
\]
including the complete three reflected-path factors.

For the contour moments \(J_0,J_1,J_2\), let \(j_k=J_k/J_0\). The exact endpoint identity is
\[
h_\theta'(t)=-\frac{j_1(t)^2-j_2(t)}{t^2}.
\]
Consequently, with \(\kappa_\theta=j_1^2-j_2\),
\[
\boxed{\Delta(t)=\frac{\kappa_1(t)-\kappa_0(t)}{t^2}.}
\]

## 3. Time-centered CDF-contour Taylor enclosure

Each rational time panel \(I=[a,b]\) is centered at
\[
t_0=\frac{a+b}{2},\qquad
\beta=\sqrt{t_0},\qquad
u_\theta=\frac{D_X+\delta_D\theta}{2\sqrt{t_0}},
\]
where \(D_X=7/22\) and \(\delta_D=2/11\). The contour is shifted by
\[
s=\max\left(0,2\beta+\frac13-u_\theta\right),
\qquad p=u_\theta+s+iy.
\]
The CDF moments are expanded to second order in the relative time displacement
\[
\tau=\frac{t-t_0}{t_0},\qquad
|\tau|\le\frac{b-a}{a+b}.
\]
The exponential Taylor remainder at each contour node is bounded by
\[
\frac{|w|^3e^{|w|}}6,\qquad w=\tau(p^2-u_\theta^2).
\]

The Gaussian trapezoid uses step \(1/24\), cutoff \(8\), and 193 nodes. The strip-alias plus Gaussian-tail expression is evaluated outward and gives
\[
E_{\rm alias}+E_{\rm tail}<3.926468\times10^{-8}.
\]
Each normalized CDF moment is assigned a symmetric outward error radius \(10^{-6}\), which covers this quadrature bound and the remaining moment error allowance. The time-Taylor remainder is added symmetrically panel by panel.

The corrected transfer contains the \(G\) numerator factor and all reflected paths. The separate factor \(1+cp^{-2}\), with \(c=\lambda_2\), is absent because the common density tilt cancels in the CDF normalization.

## 4. Continuous cover

The interval \([1/40,7/100]\) is partitioned into 180 equal rational panels of width \(1/4000\). On every panel the computation encloses both endpoint CDF moment vectors, forms \(\kappa_0,\kappa_1\), and evaluates
\[
\Delta(I)=\frac{\kappa_1(I)-\kappa_0(I)}{t_0(I)^2}.
\]
Every lower endpoint is strictly positive. No panel required bisection:
\[
\boxed{180/180\text{ panels accepted},\quad
0\text{ unresolved},\quad d_{\max}=0.}
\]
The global lower bound is
\[
\boxed{\inf_{t\in[0.025,0.070]}\Delta(t)>121.1386367095.}
\]
The full per-panel ledger is preserved in \`robin_delta_middle_interval_180_panel_certificate.csv\`.

## 5. Numerical provenance

- Environment: ChatGPT Linux container; Linux 6.18.64 x86_64, glibc 2.41.
- CPU: AMD EPYC 9V74 80-Core Processor; five worker processes; GPU unused.
- Python 3.13.5; mpmath 1.3.0; \`mpmath.iv\` at 60 decimal digits.
- 193 Gaussian contour nodes; step \(1/24\); cutoff \(8\).
- Alias/tail upper bound: \(3.92646735494574685635\times10^{-8}\).
- Symmetric CDF moment error radius: \(10^{-6}\).
- Source SHA-256: \`5dc0af9652502a682a4175ce55d98b8ae8d0243755f84b4fabc6e0a139d031bd\`.
- Native output SHA-256: \`dbf010dd940a0b245aeeb4c4c07594e653a5c8926ae1010397fa4023fb47f94b\`.
- Per-panel CSV SHA-256: \`e1b4e833773bb46ae18fa065e1544899f3ff9129a5d7cb7084fd7b566c9cc90f\`.
- Wall time: 25.554 s.

The calculation reuses the existing transfer constants and does not recompute spectral roots or residues.

## 6. Relation to the late-time certificate

The existing scalar certificate proves
\[
\Delta(t)>0,\qquad t\ge0.070,
\]
with \(\mathcal D(0.035)>16.6704063459\). The present certificate joins it at \(t=0.070\), establishing
\[
\boxed{\Delta(t)>0,\qquad t\ge0.025.}
\]
The short-time interval \(0<t\le0.025\) remains governed by its separate first-edge/short-time certificates and should be audited independently before stating a full-time log-concavity theorem.

## 7. Scope

This certificate closes the middle interval for the fixed benchmark. Since the full curvature-component theorem has already established \(\mathcal R(t)<0\) on \((0,t_\star)\), it follows on this middle interval that
\[
(\log r(t))''=-\Delta(t)+\mathcal R(t)<0.
\]
No claim about the full positive half-line is made here; the short-time \(\Delta\) certificate is a separate dependency.
