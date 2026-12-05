# Corrected static-tie threshold bracket — 2026-12-05

The right-wall CDF transfer uses the corrected logarithmic factor
\[
-\log(1+ve_3),
\]
rather than the previous minus-sign denominator. The corrected support is checked against the exact hyperbolic right-wall resolvent at four points. The direct de Hoog and Cohen inverse-Laplace calculations on the D-prime research branch give
\[
\boxed{t_\star=0.104621244272626653168192274368849325977121\ldots.}
\]
The corrected CDF moment engine independently certifies
\[
\boxed{0.10462124<t_\star<0.10462125,}
\]
with outward signs \(g_T(0.10462124)>0\) and \(g_T(0.10462125)<0\). It also gives \(A_T=-h_T'>61.10171\) at the upper bracket endpoint. The support uses 257 Gaussian nodes, step \(1/32\), cutoff 8, and 60-digit interval arithmetic with the \(1.3\times10^{-10}\) raw-moment radius on its stated \(u\)-domain.