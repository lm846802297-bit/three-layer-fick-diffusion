# Strict negative sign of the aligned-time interpolation-score covariance

## 1. Result

For the fixed static equal-resistance three-layer Robin benchmark at \(\kappa=4\), let
\[
a=u_\psi,\qquad t_*=a+z_*,
\]
where \(a\) is the unique minimizer of \(\psi_X=f_X'/F_X\), and \(z_*\) is the unique minimizer of \(\ell_Z=(\log f_Z)'\).

The exact interpolation-score identity is
\[
\psi_T'(t_*)=
\operatorname{Cov}_{p_*}\bigl(\psi_X(U),\ell_Z(t_*-U)\bigr),
\qquad
p_*(u)=\frac{F_X(u)f_Z(t_*-u)}{F_T(t_*)}.
\]

The full covariance has been certified to be strictly negative:
\[
\boxed{\psi_T'(t_*)<-237743.17<0.}
\]

The bound is for the fixed \(\kappa=4\) benchmark and uses the certified root intervals
\[
a\in[0.014430718006836199680120105507389843155796590278331906853061500643,\,
0.014430718006836199680120105507473073789247981090197518637328537284],
\]
\[
z_*\in[0.011023155430679305039555552206536320590838793108874712260888282311,\,
0.011023155430679305039555852299477038255710629314744732817061282441].
\]

## 2. Exact moment-determinant reduction

Center the two score profiles at their common minimum:
\[
\phi(u)=\psi_X(u)-\psi_X(a),\qquad
\chi(u)=\ell_Z(t_*-u)-\ell_Z(z_*).
\]
Define
\[
A_X(u)=F_X(u)\phi(u)=f_X'(u)-\psi_X(a)F_X(u),
\]
and, with \(s=t_*-u\),
\[
B_Z(s)=f_Z(s)\bigl[\ell_Z(s)-\ell_Z(z_*)\bigr]
=f_Z'(s)-\ell_Z(z_*)f_Z(s).
\]
Then
\[
I_0=\int_0^{t_*}F_X(u)f_Z(t_*-u)\,du,
\]
\[
I_\phi=\int_0^{t_*}A_X(u)f_Z(t_*-u)\,du,
\]
\[
I_\chi=\int_0^{t_*}F_X(u)B_Z(t_*-u)\,du,
\]
\[
I_{\phi\chi}=\int_0^{t_*}A_X(u)B_Z(t_*-u)\,du.
\]
All four integrands are nonnegative because \(a,z_*\) are the unique minima of the two score profiles. The covariance sign is exactly the sign of
\[
\boxed{\mathcal N=I_0I_{\phi\chi}-I_\phi I_\chi,}
\qquad
\psi_T'(t_*)=\frac{\mathcal N}{I_0^2}.
\]
This formulation avoids division by the small endpoint densities and gives a direct interval target.

## 3. Outward interval integration

The interior interval was
\[
\epsilon_L=0.0015\le u\le t_*-\epsilon_R,\qquad
\epsilon_R=0.0005.
\]
The map
\[
u=\epsilon_L+x(t_*-\epsilon_L-\epsilon_R),\qquad 0\le x\le1
\]
was divided into 300 equal boxes. On each box, the midpoint rule was enclosed using
\[
\left|\int_{x_i}^{x_{i+1}}g(x)\,dx
-\frac1N g(x_i+\tfrac1{2N})\right|
\le \frac{1}{24N^3}\sup_{[x_i,x_{i+1}]}|g''(x)|.
\]
The second derivatives of all four moment integrands were evaluated with outward interval arithmetic. The resulting interior moment enclosures are:

| Moment | Lower bound | Upper bound |
|---|---:|---:|
| \(I_0\) | 0.2785364589861581786 | 0.2786810721161250216 |
| \(I_\phi\) | 814.1347382887385107 | 815.8445825885266706 |
| \(I_\chi\) | 55.23501541106135557 | 55.96798359580530978 |
| \(I_{\phi\chi}\) | 93643.73425772086985 | 95101.76759778265962 |

The calculation uses 60-decimal-digit interval arithmetic, 152 Sturm-indexed global \(X\) roots (150 density-residue modes), 150 Prüfer-indexed right-half \(Z\) roots (149 density-residue modes), interval residues, and analytic Gaussian spectral tails.

## 4. Endpoint-tail bounds

Write \(A_X=F_X\phi\) and \(B_Z=f_Z\chi\). Both are nonnegative.

For the left endpoint \(0<u<\epsilon_L\), use
\[
\int_0^{\epsilon_L}A_X(u)\,du
=f_X(\epsilon_L)-\psi_X(a)\int_0^{\epsilon_L}F_X(u)\,du
\le f_X(\epsilon_L)+|\psi_X(a)|\epsilon_LF_X(\epsilon_L).
\]
On the corresponding \(Z\)-interval \(s\in[t_*-\epsilon_L,t_*]\), the score \(\ell_Z\) is negative and increasing, while \(f_Z\) is decreasing. These facts give
\[
\delta I_0^{(L)}\le
\epsilon_LF_X(\epsilon_L)f_Z(t_*-\epsilon_L),
\]
\[
\delta I_{\phi\chi}^{(L)}
\le
\left[f_X(\epsilon_L)+|\psi_X(a)|\epsilon_LF_X(\epsilon_L)\right]
\left(|\ell_Z(t_*-\epsilon_L)|+|\ell_Z(z_*)|\right)
f_Z(t_*-\epsilon_L).
\]

For the right endpoint \(0<s<\epsilon_R\), interval evaluation gives
\[
\ell_Z(\epsilon_R)>30040>0.
\]
Since \(\ell_Z\) is decreasing on \((0,z_*)\), \(f_Z\) is increasing on \((0,\epsilon_R)\), and
\[
\int_0^{\epsilon_R}B_Z(s)\,ds
=f_Z(\epsilon_R)-\ell_Z(z_*)F_Z(\epsilon_R)
\le f_Z(\epsilon_R)\bigl(1+|\ell_Z(z_*)|\epsilon_R\bigr).
\]
Also \(A_X(u)\) and \(F_X(u)\) are increasing for \(u>a\). Thus
\[
\delta I_0^{(R)}
\le F_X(t_*)\epsilon_Rf_Z(\epsilon_R),
\]
\[
\delta I_{\phi\chi}^{(R)}
\le A_X(t_*)f_Z(\epsilon_R)
\bigl(1+|\ell_Z(z_*)|\epsilon_R\bigr).
\]

The outward upper bounds are
\[
\boxed{\delta I_0<2.58173\times10^{-7},}
\qquad
\boxed{\delta I_{\phi\chi}<6.24978.}
\]
The omitted \(I_\phi\) and \(I_\chi\) endpoint contributions are nonnegative. Dropping them therefore gives an upper bound on the full determinant:
\[
\begin{aligned}
\mathcal N
&\le
(I_0^{\rm hi}+\delta I_0)
(I_{\phi\chi}^{\rm hi}+\delta I_{\phi\chi})
-I_\phi^{\rm lo}I_\chi^{\rm lo}\\
&<
\boxed{-18463.9160129202380}<0.
\end{aligned}
\]
The compact upper bound plus the omitted mass gives \(0<I_0<0.278681331\).
For the negative determinant upper bound, \(\mathcal N/I_0^2\) is bounded above
by dividing by the square of this upper normalizer bound. Using the unrounded
enclosures in the executable certificate gives
\[
\boxed{\psi_T'(t_*)<-237743.17<0.}
\]

## 5. Independent point-quadrature check

A separate 90-digit point-arithmetic calculation used the same spectral representation but a direct composite Gauss–Legendre moment integration. The normalized covariance converged as follows:
\[
\begin{array}{c|r}
N&\operatorname{Cov}_{\rm interior}(\phi,\chi)\\\hline
12&-245050.573149594259\\
16&-245050.573149594264\\
20&-245050.573149594264\\
28&-245050.573149594264\\
36&-245050.573149594264
\end{array}
\]
At \(N=36\), the unnormalised point moments were
\[
\begin{aligned}
I_0&=0.278608762080471163210692860227,\\
I_\phi&=814.989177839952738035432215725,\\
I_\chi&=55.6014061778019005701029343442,\\
I_{\phi\chi}&=94372.5606982838231439959506201.
\end{aligned}
\]
All four point values lie inside the outward interval enclosures in Section 3.

## 6. Interpretation and scope

The complete aligned-score covariance is now settled for the fixed benchmark, with a strict negative sign. The positive covariance of the even radial profiles remains valid, as does the positive within-tail covariance. Their sum is outweighed by the full left/right asymmetry contribution.

The corrected bound concerns the single aligned time \(t_*=a+z_*\) and certifies a strict negative covariance for this benchmark. It does not establish the full-time single-peakedness theorem or the first-spectral-edge continuation result.

## 7. Reproducibility

The exact interval source, frozen input, native output, and provenance are archived alongside this report. The source imports the existing spectral replay module from this research branch and does not rerun or replace the earlier \(\mathcal D\)-convexity or \(m\)-uniqueness certificates.
