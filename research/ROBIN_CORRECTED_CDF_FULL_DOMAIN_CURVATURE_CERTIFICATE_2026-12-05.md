# Corrected CDF transfer and curvature certificates (2026-12-05)

The exact right-wall transfer requires the CDF logarithmic term
\[
-\log(1+ve_3).
\]
The former implementation used \(-\log(1-ve_3)\), which leaves an extraneous factor in the right-wall CDF transfer. Four independent transfer points are enclosed by the corrected interval support and direct hyperbolic resolvent.

The static-tie threshold is
\[
t_\star=0.104621244272626653168192274368849325977121\ldots,
\qquad
0.10462124<t_\star<0.10462125.
\]
The former bracket near \(0.1152143\) is superseded.

The corrected total-curvature cover certifies \(\mathcal R<0\) on \([1/256,1225/20449]\) with 778/778 boxes accepted and maximum upper bound \(-224.7363716441\ldots\). The corrected T-shape cover certifies \(H_2>2432.01686\) and \(\Xi_T>518.16577\) on \([1225/20449,0.10462125]\), with 450/450 panels accepted.

The exact saddle-domain split is \(u_X=(7/11)u_T\ge13/20\), giving \(t\le1225/20449\) for the direct total-curvature enclosure. The T-only moment calculation covers its own stated \(u_T\)-domain.

Together with the archived full-half-line reverse-hazard gap \(\Delta=h_X'-h_T'>0\), the corrected certificates establish
\[
(\log r)''=-\Delta+\mathcal R<0,\qquad 0<t<t_\star,
\]
and the first-mode/Rolle reduction gives at most two distinct positive-time zeros of the physical cumulative-capture difference.

Native source, inputs, per-panel outputs, SHA-256 hashes, and runtime details are archived in the corrected audit bundle.