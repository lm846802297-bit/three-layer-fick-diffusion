# Continuous short-time reverse-hazard gap certificate

For the fixed three-layer Fick-Robin benchmark, the corrected CDF-contour Taylor calculation certifies
\[
\boxed{\Delta(t)=h_X'(t)-h_T'(t)>2.0817709\times10^7>0,
\qquad 10^{-4}\le t\le1.5\times10^{-3}.}
\]
The interval was partitioned geometrically with ratio \(101/100\) into 273 rational panels. All 273 panels passed directly; no unresolved panel and no bisection were required. The weakest panel is the final one adjacent to \(t=0.0015\), with lower bound
\[
20817709.7965321705261788709910515767156716037566424276245836.
\]

The 2026-12-06 replay uses the corrected \(R_\theta=R_XR_Z^\theta\) normalization, including the full reflected-path denominator
\[
n_{\rm full}=n_1\left(1+\frac{v_2}{3}\right)
\left(1-\frac{\frac13+v_2}{1+v_2/3}v_3\right).
\]
The contour uses 193 Gaussian nodes, step \(1/24\), cutoff 8, and 60-digit mpmath.iv arithmetic. The outward alias/tail bound is below \(3.926468\times10^{-8}\); normalized CDF moments receive a symmetric \(10^{-6}\) error radius, and the second-order time Taylor remainder is added symmetrically.

The 273 panels were executed in three checkpointed chunks of 100, 100 and 73 panels. Aggregate wall time was 34.254 s on ChatGPT Linux, Python 3.13.5, mpmath 1.3.0, five CPU workers; GPU unused. Source SHA-256: \`f41d0d8ec8246358c8ff1cfb04a9db9b13edc3a4b7326761485d8169312dfe5e\`.

Together with the continuous certificates on \([0.0015,0.025]\) and \([0.025,0.070]\), and the late scalar proof for \(t\ge0.070\), this establishes
\[
\boxed{\Delta(t)>0,\qquad t\ge10^{-4}.}
\]
The analytic origin certificate gives \(\Delta(t)>0.0743758968884562/t^3\) on \(0<t\le10^{-4}\). Together with this 273-panel cover and the later-time certificates, it closes \(\Delta(t)>0\) for all \(t>0\).


Corrected-transfer archive (2026-12-06): input SHA-256 `af23035b74c7fae08e4a1dba571f46333b0dbcde7eb2379ec6a07e5bd4cba908`; aggregate-output SHA-256 `d299785190d08cf1c8072d7904acf2fcbe8788def31434d62ba2dd24c1f3ddfd`; native full-panel CSV SHA-256 `ff6a49c60d89dcaac2e8ef6552761fccf6438dc954c49307986fb61804ed44ea`; compact ledger compressed SHA-256 `784a93d98030c6144a20deaeda08f1650abece7aa84bfb063d943a46dcc5e77e`. Current provenance: `robin_delta_corrected_transfer_short_time_provenance_2026-12-06.json`.
