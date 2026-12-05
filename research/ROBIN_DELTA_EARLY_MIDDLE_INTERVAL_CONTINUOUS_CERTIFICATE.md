# Continuous reverse-hazard gap certificate on the short-to-middle interval

The corrected CDF-contour Taylor method certifies
\[
\boxed{\Delta(t)=h_X'(t)-h_T'(t)>4083.7209030>0,
\qquad \frac3{2000}\le t\le\frac1{40}.}
\]
The interval \([0.0015,0.025]\) was covered by 100 initial rational panels, adaptively subdivided into 108 terminal boxes. Every terminal box passed; the maximum subdivision depth was 2. The weakest terminal box is
\[
\left[\frac{4953}{200000},\frac1{40}\right],
\]
with lower bound \(4083.72090300545235011421765228913243366664289692505163652506\).

The CDF transfer is the corrected \(R_\theta=R_XR_Z^\theta\) transfer, with the common density tilt canceled and all three reflected path factors retained. The contour uses 193 Gaussian nodes, step \(1/24\), cutoff 8, and 60-digit mpmath interval arithmetic. The outward alias/tail expression is below \(3.926468\times10^{-8}\); each normalized CDF moment receives a symmetric \(10^{-6}\) error radius, with the second-order time Taylor remainder added symmetrically.

Runtime: ChatGPT Linux, Python 3.13.5, mpmath 1.3.0, five workers, 15.742 s, GPU unused. Source SHA-256: \`0034d0a5608bac3eb0e7ca08028ff86b94ba5e416f9ff3cec5e1dd23c430735f\`. Native output SHA-256: \`ec40fd9e658f538c7f2a693f6be16e091cbf54fe004ab2f4b41d8a61ff1f20eb\`. Native full-panel CSV SHA-256: \`bb613733596d18df9e4e349430356df84cde8db68d77edda23b341f0c2761abf\`.

This certificate joins the middle-interval certificate on \([0.025,0.070]\). Together they establish \(\Delta(t)>0\) on \([0.0015,0.070]\). The late scalar certificate already establishes it for \(t\ge0.070\). The corrected geometric cover on \([10^{-4},0.0015]\) and the analytic origin bound on \(0<t\le10^{-4}\) close the remaining short-time range.


Corrected-transfer archive (2026-12-06): input SHA-256 `f4ccdec958f11c2fa2c696823ee09b1f5a2169f669a5a088bf1568a63c92716b`; compact ledger uncompressed SHA-256 `2082aaca1add4c9096f892bda9272e3b508a5d5e128e5254e7dd60973458e7b6`; compact ledger compressed SHA-256 `cd64603ebfc12ef740f1e0a169ea1d2fd6d8974d761e5130d081af971fa9ae3a`. Current provenance: `robin_delta_corrected_transfer_early_middle_provenance_2026-12-06.json`.
