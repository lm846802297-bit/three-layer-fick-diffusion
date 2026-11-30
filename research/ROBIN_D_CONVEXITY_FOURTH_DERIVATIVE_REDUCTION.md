# Robin D-convexity: fourth-derivative integral reduction

## 1. Exact integral identity

Recall
\[
\mathcal D(r)=C_Z(z_*-r)-C_Z(z_*+r)
-\int_{a-r}^{a+r}h_X''(u)\,du.
\]
The second derivative is
\[
\mathcal D''(r)=
C_Z''(z_*-r)-C_Z''(z_*+r)
-h_X'''(a+r)+h_X'''(a-r).
\]
Applying the fundamental theorem of calculus to each difference gives
\[
\boxed{
\mathcal D''(r)=
-\int_{z_*-r}^{z_*+r}C_Z'''(s)\,ds
-\int_{a-r}^{a+r}h_X''''(u)\,du.
}
\tag{1.1}
\]
Equivalently, in symmetric coordinates,
\[
\boxed{
\mathcal D''(r)=
\int_0^r\left[
-C_Z'''(z_*-s)-C_Z'''(z_*+s)
-h_X''''(a+s)-h_X''''(a-s)
\right]ds.
}
\tag{1.2}
\]
Thus strict convexity is an integrated competition between the third derivative of the delayed log-curvature and the fourth derivative of the base reverse hazard.

## 2. A quantitative sufficient condition

Suppose on the relevant intervals
\[
-C_Z'''(s)\ge M_Z,\qquad
h_X''''(u)\le M_X,
\]
with \(M_Z>M_X\). Then (1.1) gives
\[
\boxed{
\mathcal D''(r)\ge2r(M_Z-M_X)>0.
}
\tag{2.1}
\]
A more flexible version allows separate interval-dependent bounds:
\[
\mathcal D''(r)\ge
2r\left[
\inf_{s\in[z_*-r,z_*+r]}(-C_Z'''(s))
-\sup_{u\in[a-r,a+r]}h_X''''(u)
\right].
\tag{2.2}
\]
This suggests a direct interval-certification strategy: certify the bracket in (2.2) positive on a compact range of \(r\), rather than separately bounding the four terms in \(\mathcal D''\).

The condition \(-C_Z'''>0\) is not assumed to hold globally. It must be checked from the Robin spectral representation. If it changes sign, the exact integrated inequality (1.1), not the pointwise sufficient condition (2.2), remains the appropriate target.

## 3. Spectral-moment expression for \(C_Z'''\)

Let
\[
S_k(s)=\sum_{j\ge2}A_j\rho_j^k e^{-\rho_js},
\qquad m_k(s)=\frac{S_k(s)}{S_0(s)},\quad m_0=1.
\]
Since \(S_k'=-S_{k+1}\),
\[
m_k'=-m_{k+1}+m_1m_k.
\]
The log-curvature and its first two derivatives are
\[
C_Z=m_1^2-m_2,
\]
\[
C_Z'=m_3-3m_1m_2+2m_1^3,
\]
\[
C_Z''=-m_4+4m_1m_3+3m_2^2-12m_1^2m_2+6m_1^4.
\]
Differentiating once more yields
\[
\boxed{
\begin{aligned}
C_Z'''={}&m_5-5m_1m_4-10m_2m_3
+20m_1^2m_3\\
&+30m_1m_2^2-60m_1^3m_2+24m_1^5.
\end{aligned}
}
\tag{3.1}
\]
This formula uses spectral moments only through \(S_5\). The residue sequence need not be positive; all interval estimates must retain the signed residues and bound the complete tail.

## 4. Density-derivative expression for \(h_X''''\)

For \(h_X=f_X/F_X\), with \(F_X'=f_X\), direct differentiation gives
\[
\boxed{
\begin{aligned}
h_X''''={}&\frac{f_X''''}{F_X}
-\frac{5f_Xf_X'''+10f_X'f_X''}{F_X^2}\\
&+\frac{20f_X^2f_X''+30f_X(f_X')^2}{F_X^3}\\
&-\frac{60f_X^3f_X'}{F_X^4}
+\frac{24f_X^5}{F_X^5}.
\end{aligned}
}
\tag{4.1}
\]
This can be evaluated using the same \(X\)-spectrum, now with density moments through fourth derivative. No new eigenvalues are required.

## 5. Endpoint structure

As \(r\uparrow z_*\), put \(s=z_*-r\downarrow0\). The Robin optical asymptotic has
\[
C_Z(s)\sim \frac{\alpha}{s^3},\qquad \alpha>0.
\]
Therefore
\[
-C_Z'''(s)\sim \frac{60\alpha}{s^6}>0.
\]
The other \(Z\)-term \(C_Z'''(z_*+r)\) remains regular because its argument tends to \(2z_*>0\). The \(X\)-interval \([a-r,a+r]\) tends to the compact interval \([a-z_*,a+z_*]\), which stays strictly inside \((0,\infty)\) since \(a>z_*\). Thus \(h_X''''\) is bounded there. It follows that
\[
\boxed{
\mathcal D''(r)\longrightarrow+\infty
\qquad(r\uparrow z_*).
}
\tag{5.1}
\]
This closes the optical endpoint asymptotically. A rigorous implementation still needs explicit constants and a certified endpoint threshold.

## 6. Origin expansion

Because \(\mathcal D''(0)=0\), equation (1.2) gives
\[
\mathcal D''(r)=rE(r),
\]
where
\[
E(r)=\frac1r\int_0^r
\left[
-C_Z'''(z_*-s)-C_Z'''(z_*+s)
-h_X''''(a+s)-h_X''''(a-s)
\right]ds.
\]
The continuous extension at zero is
\[
\boxed{
E(0)=-2C_Z'''(z_*)-2h_X''''(a)
=\mathcal D'''(0).
}
\tag{6.1}
\]
The existing exploratory calculation gives a positive candidate for \(E(0)\), approximately \(1.5242643\times10^{11}\). This value must be recomputed with the explicit fourth-derivative formulas and enclosed outwardly before it is treated as a certified lower bound.

## 7. Fixed acceptance criteria

The strict-convexity proof is accepted only if all three checks pass:

1. **Origin:** outward-rounded Taylor enclosure proves \(E(r)>0\) on \(0\le r\le r_0\).
2. **Middle:** interval evaluation of (1.1) or (2.2) proves \(\mathcal D''>0\) on \(r_0\le r\le r_1\).
3. **Optical endpoint:** explicit differentiated optical remainder bounds prove \(\mathcal D''>0\) on \(r_1\le r<z_*\).

The current 475-point scan is exploratory evidence only. No all-interval strict-convexity theorem is claimed in this note.


## 8. Sharp optical-endpoint asymptotic for \(\mathcal D''\)

The short-time reflection decomposition gives
\[
f_Z(s)=K e^{cs}g_\delta(s)H_0(s)[1+\varepsilon(s)],
\qquad
g_\delta(s)=\frac{\delta}{2\sqrt\pi}s^{-3/2}
e^{-\delta^2/(4s)},
\]
where \(\delta=2/11\), \(H_0\) has a positive analytic extension to \(s=0\), and the reflected correction is exponentially small:
\[
\varepsilon^{(j)}(s)=O(s^{-N_j}e^{-\alpha/s})
\]
for every fixed derivative order \(j\), with finite \(N_j\) and \(\alpha>0\). The latter follows by differentiating the reflected Bromwich representation a fixed finite number of times; polynomial powers of the Laplace variable only change the power \(N_j\), not the positive optical gap \(\alpha\).

Since
\[
\log g_\delta(s)=\text{constant}-\frac32\log s-\frac{\delta^2}{4s},
\]
we have
\[
C_Z(s)=\frac{\delta^2}{2s^3}-\frac{3}{2s^2}
-(\log H_0)''(s)-(\log(1+\varepsilon))''(s).
\]
Differentiating twice gives
\[
\boxed{
C_Z''(s)=
\frac{6\delta^2}{s^5}-\frac9{s^4}
-(\log H_0)''''(s)
-(\log(1+\varepsilon))''''(s).
}
\tag{8.1}
\]
Because \(H_0(0)>0\) and is analytic, \((\log H_0)''''\) is bounded near zero. The reflected term satisfies
\[
(\log(1+\varepsilon))''''(s)
=O(s^{-N}e^{-\alpha/s})=o(1).
\]
The remaining terms in \(\mathcal D''\),
\[
C_Z''(z_*+r),\qquad h_X'''(a+r),\qquad h_X'''(a-r),
\]
are bounded as \(r\uparrow z_*\), because their arguments stay in compact subsets of \((0,\infty)\). Therefore
\[
\boxed{
\mathcal D''(r)
=\frac{6\delta^2}{(z_*-r)^5}
-\frac9{(z_*-r)^4}+O(1)
+O((z_*-r)^{-N}e^{-\alpha/(z_*-r)}).
}
\tag{8.2}
\]
In particular,
\[
\boxed{
\lim_{r\uparrow z_*}(z_*-r)^5\mathcal D''(r)
=6\delta^2=\frac{24}{121}>0.
}
\tag{8.3}
\]
This proves the existence of an \(\epsilon_{\rm opt}>0\) such that
\[
\mathcal D''(r)>0,\qquad z_*-\epsilon_{\rm opt}<r<z_*.
\]
The argument is asymptotic and does not yet give a numerical value of \(\epsilon_{\rm opt}\). To obtain an explicit endpoint interval, the bounded fourth derivative of \(\log H_0\), the compact regular terms, and the differentiated reflection remainder must be enclosed with explicit constants.

## 9. Revised certification architecture

The endpoint is now analytically closed in the existence sense. The remaining rigorous task is the compact interval from the origin to the start of the explicit optical neighborhood.

The cleanest certificate should use
\[
E(r)=\frac{\mathcal D''(r)}r,\qquad E(0)=\mathcal D'''(0),
\]
on the origin segment, and the direct spectral-moment expression for \(\mathcal D''\) on the compact middle. The fixed acceptance criteria are:

1. enclose \(E(0)\) independently from \(S_0,\ldots,S_5\) and \(f_X,\ldots,f_X''''\);
2. propagate a Taylor remainder to certify \(E(r)>0\) on \([0,r_0]\);
3. use outward-rounded spectral-moment boxes to certify \(\mathcal D''>0\) on \([r_0,z_*-\epsilon_{\rm opt}]\);
4. use (8.2) with explicit constants on the optical endpoint.

The 475-point high-precision scan remains a guide for selecting box widths and subdivisions; it is not used as a proof of the compact-middle sign.
