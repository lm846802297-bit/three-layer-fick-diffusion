# Full-spectrum interval certificate for the origin derivative

For
\[
\mathcal D(r)=C_Z(z_*-r)-C_Z(z_*+r)-\int_{a-r}^{a+r}h_X''(u)\,du,
\]
we have
\[
\boxed{\mathcal D'(0)=-2(C_Z'(z_*)+h_X''(a)).}
\]

The derived roots are isolated as
\[
a\in[0.014430718006836199680120105507389843155796590278331906853061500643,
0.014430718006836199680120105507473073789247981090197518637328537284],
\]
\[
z_*\in[0.011023155430679305039555552206536320590838793108874712260888282311,
0.011023155430679305039555852299477038255710629314744732817061282441].
\]

The full interval propagation uses 102 X global roots (wave-number half-width \(10^{-35}\); Sturm node counts verified), 150 Z right-half roots (half-width \(10^{-30}\); Prüfer phase cells verified), interval residues, and analytic Gaussian tails. Arithmetic uses 90-digit mpmath refinement and 60-digit outward interval arithmetic.

The outward enclosures are
\[
h_X''(a)\in[3059086.7738811111160115092854114017,
3059086.7738811111160115092858317712],
\]
\[
C_Z'(z_*)\in[-1639217.5312618241808930585114483,
-1639217.5312618241808880358106229].
\]
Consequently,
\[
C_Z'(z_*)+h_X''(a)\in
[1419869.2426192869351184507739631,
1420543.6877098327375586342262064]
\]
was the earlier displayed interval. Its upper endpoint was inconsistent with the two component intervals. The full interval calculation has been rerun and the corrected sum enclosure is
\[
\boxed{
C_Z'(z_*)+h_X''(a)\in
[1419869.2426192869351184507739631,
1419869.2426192869351234734752088].
}
\]
Therefore
\[
\boxed{
\mathcal D'(0)\in[-2839738.4852385738702469469504,
-2839738.4852385738702369015479]<0.
}
\]

Thus, since \(\mathcal D(0)=0\), there is an \(\varepsilon>0\) for which \(\mathcal D(r)<0\) on \((0,\varepsilon]\). This closes the local origin sign.

The exact symbolic identities
\[
h_X''=\frac{f_X''}{F_X}-\frac{3f_Xf_X'}{F_X^2}+\frac{2f_X^3}{F_X^3},
\qquad C_Z'=m_3-3m_1m_2+2m_1^3,
\]
and their simplifications at the defining roots pass the independent SymPy checker.

Reproducibility artifacts: robin_Dprime_origin_certificate.py, the frozen input, corrected native output, symbolic checker, and provenance. The source is identified by its Git blob SHA-1 e618a757bb92f9caef2b71a8c579e51ba578c55c.