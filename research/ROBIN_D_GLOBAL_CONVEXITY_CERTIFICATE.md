# Global strict convexity and unique nonzero root

For the fixed static equal-resistance three-layer Robin benchmark at \(\kappa=4\), define
\[
\mathcal D(r)=C_Z(z_*-r)-C_Z(z_*+r)-\int_{a-r}^{a+r}h_X''(u)\,du.
\]

The corrected full-spectrum origin interval gives
\[
\mathcal D'(0)\in[-2839738.4852385738702469469504176959,\,
-2839738.4852385738702369015479262222]<0.
\]

The compact interval certificate covers the range through \(z_*^- -0.0015\). The corrected bridge is covered by 11 Taylor boxes, each no wider than \(5\times10^{-6}\), with minimum lower bound
\[
2.391749453770368891564475252901983865922\times10^{13}>0.
\]
The bridge uses the corrected exact formula for \(h_X^{(5)}\), independently checked by SymPy.

The optical endpoint layer \(s=z_*-r\in(0,0.00145]\) is covered by 290 boxes of width \(5\times10^{-6}\). Each box compares the optical lower bound
\[
C_Z''(s)\ge
\frac{6(2/11)^2}{s^5}-\frac9{s^4}
-3.63139734024589142289108734849\times10^9
-2.42791553909100911180503539\times10^{13}
\]
against the three regular terms on that same box. The minimum same-box margin is
\[
2.827602139275431698588869972942896132416\times10^{12}>0.
\]
The largest regular-term sum and smallest optical lower bound occur in different boxes; the full boxwise comparison is documented in the endpoint recheck report.

Therefore
\[
\boxed{\mathcal D''(r)>0\quad(0<r<z_*).}
\]
The optical expansion gives \(\mathcal D(r)\to+\infty\) as \(r\uparrow z_*\). Together with \(\mathcal D(0)=0\) and \(\mathcal D'(0)<0\), strict convexity proves exactly one positive root.

The interval sign bisection gives
\[
r_D\in(
0.00544947856263531526201977653670049939194086619,\,
0.00544947856263531526202655280027853379465341277).
\]
At the left endpoint \(\mathcal D\) is strictly negative; at the right endpoint it is strictly positive.

Reproducibility files include the corrected endpoint/bridge source, frozen inputs, native output, exact derivative identity checker, and the detailed audit report. The spectral dependency retains the 102 \(X\) Sturm-indexed root intervals, 150 \(Z\) Prüfer-indexed root intervals, residue intervals, and analytic Gaussian tails.
