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
\boxed{\Delta(t)>130.7068366401>0,\qquad
\frac1{40}\le t\le\frac7{100}.}
\]
All 180 equal rational panels pass without subdivision. The weakest panel is
\[
\left[\frac{279}{4000},\frac7{100}\right],
\]
with outward lower bound
\[
130.706836640131465766793419199821945932080525292320319624381.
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
- Source SHA-256: \`e3f28e73633d18fce832467e2e99719e51af48d9aa236a8b9b8303e5ff10ced6\`.
- Native output SHA-256: \`dce23b1034b787d40419a0ac4015da3c48e45c1d0efafa8c56aab802914f1d3a\`.
- Native full-panel CSV SHA-256: \`28c8c9ad37f70a91d0abf8c0eb4eccae5497d0b62a4a5525506fde8bcf6ce72a\`.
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
The corrected short-time geometric cover on \([10^{-4},0.0015]\), the adaptive cover on \([0.0015,0.025]\), and the analytic origin bound on \(0<t\le10^{-4}\), together with the present middle and late certificates, establish \(\Delta(t)>0\) for every \(t>0\).

## 7. Scope

This certificate closes the middle interval for the fixed benchmark. Since the full curvature-component theorem has already established \(\mathcal R(t)<0\) on \((0,t_\star)\), it follows on this middle interval that
\[
(\log r(t))''=-\Delta(t)+\mathcal R(t)<0.
\]
The full positive-half-line conclusion follows from the adjacent corrected short-time, origin, and late-scalar certificates.


Corrected-transfer archive (2026-12-06): input SHA-256 `9a769873f67058b4ce8138228ec8f9c342a519b17c24abc20212973adb343c33`; compact ledger uncompressed SHA-256 `9dc986e7f125170cf2cef5870ec0adbb283eb3909e972f3dae0c6de248404d92`; compact ledger compressed SHA-256 `ac8ae562fde2a84e5b1bbb144932e074445c36f02d63864d8f21c8a2a80f9d32`. Current provenance: `robin_delta_corrected_transfer_middle_provenance_2026-12-06.json`.
