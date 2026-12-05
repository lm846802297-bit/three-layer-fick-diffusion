# Continuous reverse-hazard gap certificate on the short-to-middle interval

The corrected CDF-contour Taylor method certifies
\[
\boxed{\Delta(t)=h_X'(t)-h_T'(t)>4083.7186872>0,
\qquad \frac3{2000}\le t\le\frac1{40}.}
\]
The interval \([0.0015,0.025]\) was covered by 100 initial rational panels, adaptively subdivided into 108 terminal boxes. Every terminal box passed; the maximum subdivision depth was 2. The weakest terminal box is
\[
\left[\frac{4953}{200000},\frac1{40}\right],
\]
with lower bound \(4083.71868721613348828822655010441841805085218563484610048699\).

The CDF transfer is the corrected \(R_\theta=R_XR_Z^\theta\) transfer, with the common density tilt canceled and all three reflected path factors retained. The contour uses 193 Gaussian nodes, step \(1/24\), cutoff 8, and 60-digit mpmath interval arithmetic. The outward alias/tail expression is below \(3.926468\times10^{-8}\); each normalized CDF moment receives a symmetric \(10^{-6}\) error radius, with the second-order time Taylor remainder added symmetrically.

Runtime: ChatGPT Linux, Python 3.13.5, mpmath 1.3.0, five workers, 15.984 s, GPU unused. Source SHA-256: \`f802ae2f038de59ae66bcfa9b2a79918cb90376981f3c568f667d6592aedfc20\`. Native output SHA-256: \`6b43cba69d617887a4dfb6da2e38eb27fc681bf18380ca7ece64d430893001dc\`. Per-panel CSV SHA-256: \`670906ac3bfb3400209673f50489526885a7d7876ee2bd1980754fcaf20f3365\`.

This certificate joins the middle-interval certificate on \([0.025,0.070]\). Together they establish \(\Delta(t)>0\) on \([0.0015,0.070]\). The late scalar certificate already establishes it for \(t\ge0.070\). The remaining short-time interval is \(0<t<0.0015\).
