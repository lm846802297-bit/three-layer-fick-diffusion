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

The CDF transfer uses the corrected \(R_\theta=R_XR_Z^\theta\) normalization, including the full reflected-path denominator
\[
n_{\rm full}=n_1\left(1+\frac{v_2}{3}\right)
\left(1-\frac{\frac13+v_2}{1+v_2/3}v_3\right).
\]
The contour uses 193 Gaussian nodes, step \(1/24\), cutoff 8, and 60-digit mpmath.iv arithmetic. The outward alias/tail bound is below \(3.926468\times10^{-8}\); normalized CDF moments receive a symmetric \(10^{-6}\) error radius, and the second-order time Taylor remainder is added symmetrically.

The 273 panels were executed in three checkpointed chunks of 100, 100 and 73 panels. Aggregate wall time was 37.557 s on ChatGPT Linux, Python 3.13.5, mpmath 1.3.0, five CPU workers; GPU unused. Source SHA-256: \`09987ec501c28c1ac8723198c9a1983f471a170d6f314566491b766b433b453d\`.

Together with the continuous certificates on \([0.0015,0.025]\) and \([0.025,0.070]\), and the late scalar proof for \(t\ge0.070\), this establishes
\[
\boxed{\Delta(t)>0,\qquad t\ge10^{-4}.}
\]
The remaining interval for a full-time reverse-hazard gap theorem is \(0<t<10^{-4}\).
