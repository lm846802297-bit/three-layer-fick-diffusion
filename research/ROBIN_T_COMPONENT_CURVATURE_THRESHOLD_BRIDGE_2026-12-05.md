# Corrected T-component curvature bridge to the static-tie threshold

For the fixed kappa=4 benchmark, on
\[
\boxed{\frac{1225}{20449}\le t\le 0.10462125,}
\]
450 rational interval panels certify
\[
\boxed{H_2=h_T''>2432.0168606317,\qquad
\Xi_T=A_T^2-g_TH_2>518.1657763921.}
\]
Here \(A_T=-h_T'\), \(g_T=h_T-\alpha\), and
\(\Xi_T=A_T^2-g_TH_2\).

The corrected CDF moment support is used throughout; its \(1.3\times10^{-10}\) raw-moment radius is valid on the actual T-saddle interval
\([0.772912011\ldots,1.021428571\ldots]\). Every panel passes both centered mean-value inequalities using \(H_3\) and \(\Xi_T'\).

The independent direct hyperbolic-resolvent inversion gives
\[
t_\star=0.104621244272626653168192274368849325977121\ldots.
\]
The corrected CDF moment engine independently encloses the root in
\[
0.10462124<t_\star<0.10462125,
\]
with \(g_T\) positive at the lower endpoint, negative at the upper endpoint, and \(A_T>61.10171\) at the upper endpoint. Since \(H_2>0\), \(A_T'=-H_2<0\); hence \(A_T\) remains positive to the left of the root. Therefore \(g_T(t)=\int_t^{t_\star}A_T(s)\,ds>0\) for \(t<t_\star\), and
\[
R_T=-\frac{\Xi_T}{g_T^2}<0.
\]
The analytic X-component theorem supplies \(R_X<0\) for \(t\ge0.0231\).

The driver, frozen input, aggregate output, 450-panel compact table and full native per-panel table hash are recorded in the provenance file.