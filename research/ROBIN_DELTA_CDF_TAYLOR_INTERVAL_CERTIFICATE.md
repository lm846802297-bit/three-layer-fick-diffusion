# Continuous CDF-contour certificate for the Robin reverse-hazard gap

## 1. Result

For the fixed static equal-resistance three-layer Robin benchmark with \(\kappa=4\), the corrected CDF power-zero contour calculation proves

\[
\boxed{\Delta(t)=h_X'(t)-h_T'(t)>1.8>0,\qquad 0.025\le t\le0.14.}
\]

The continuous cover contains 87 accepted rational time boxes, zero unresolved boxes, and no adaptive subdivisions. The smallest outward lower bound is

\[
\boxed{\min_{\text{87 boxes}}\underline{\Delta}>1.8196591045707464.}
\]

The independent finite-mode T-residue product check is positive at all nine diagnostic times for each of \(N=400,600,800\), including both endpoints \(t=0.025\) and \(t=0.14\).

## 2. Exact relation to the CDF moments

Let \(F_\theta\) be the CDF of \(X+Z_\theta\), with \(F_0=F_X\) and \(F_1=F_T\). Define

\[
h_\theta(t)=(\log F_\theta(t))',\qquad A_\theta(t)=-h_\theta'(t).
\]
Then

\[
\Delta(t)=h_X'(t)-h_T'(t)=A_1(t)-A_0(t).
\]

For a rational time box \([t_-,t_+]\), set

\[
t_0=\frac{t_-+t_+}{2},\qquad
\delta=\frac{t-t_0}{t_0},\qquad
\nu_\theta=\frac{7/22+(2/11)\theta}{2\sqrt{t_0}}.
\]
On the fixed saddle contour, write \(p=\nu_\theta+s+iy\), where \(s\ge0\) is the contour shift, and put

\[
H=p^2-\nu_\theta^2.
\]
The normalized CDF moments are the contour integrals with multipliers \(1,H,H^2\), respectively. If

\[
j_1=\frac{J_1}{J_0},\qquad j_2=\frac{J_2}{J_0},
\]
then the cumulant identity gives

\[
\boxed{j_1^2-j_2=-t_0^2 h_\theta'(t)=t_0^2A_\theta(t).}
\]

Consequently, on the entire time box,

\[
\boxed{
\Delta(t)=
\frac{(j_1^2-j_2)_{\theta=1}-(j_1^2-j_2)_{\theta=0}}
{t_0^2}.
}
\]
This evaluates the target directly from the two endpoint CDFs; no interpolation-parameter integration or finite spectral truncation is used in the certificate.

## 3. Full transfer factor and time Taylor enclosure

The transfer factor used in the certified run is

\[
\mathcal T_\theta(p)=
\exp\!\big(\theta\,\ell_Z(p)\big)
\frac{(1+G h_p^2)(1+C h_p^2)(1+v e_3)}
{(1+4h_p/5)(1+B h_p^2)n_{\rm full}},
\]
where \(h_p=\sqrt{t_0}/p\), and \(n_{\rm full}\) contains the complete \(e_1,e_2,e_3\) reflection factors and the final transmission denominator.

Both X spectral pole factors, \((1+G h_p^2)\) and \((1+C h_p^2)\), are retained. The earlier exploratory CDF helper omitted the second factor; that helper was not used for this certificate. The archived production kernel and cover source include both factors.

For each moment, the time dependence is expanded as

\[
e^{H\delta}=1+H\delta+\frac{H^2\delta^2}{2}+R_3,
\qquad
|R_3|\le\frac{|H\delta|^3e^{|H\delta|}}{6}.
\]
All coefficient sums, the time interval, the Taylor remainder, the reflection replacements, and the contour quadrature radius are propagated with outward Arb/Acb arithmetic. The common contour error radius is \(10^{-6}\), matching the conservative full-transfer contour bound in the archived kernel.

The positive CDF mass is checked on every box before forming the normalized moments. Both endpoint reverse-hazard curvatures \(A_0,A_1\) are also checked positive on every box.

## 4. Continuous cover and acceptance

The exact domain is \([1/40,7/50]\). Starting from \(t_0=1/40\), the cover advances the right endpoint by a factor \(1.02\), capped at \(7/50\). This gives 87 rational slabs.

The predeclared acceptance conditions were:

1. every time slab has a strictly positive Arb lower bound for \(\Delta\);
2. the minimum lower bound exceeds \(1.8\);
3. no unresolved box remains;
4. the independent finite-mode T-residue diagnostic is positive at the nine listed times for \(N=400,600,800\).

All four conditions pass. Every initial slab was accepted directly, so the maximum bisection depth is zero.

## 5. Independent spectral validation

A separate calculation constructs the X density residues and the T density residues from the finite product over the Robin half-spectra. It does not use the CDF contour moment kernel or the time Taylor cover.

\[
\begin{array}{c|rrrrrrrrr}
N & 0.025 & 0.0255 & 0.03 & 0.04 & 0.05 & 0.075 & 0.10 & 0.12 & 0.14\\\hline
400 & 4336.4602 & 4071.1431 & 2420.1442 & 954.4324 & 455.5798 & 108.3139 & 34.3488 & 15.0618 & 6.8693\\
600 & 4347.5453 & 4081.3668 & 2425.4033 & 956.0567 & 456.2381 & 108.4419 & 34.3867 & 15.0780 & 6.8766\\
800 & 4353.1033 & 4086.4928 & 2428.0395 & 956.8706 & 456.5680 & 108.5060 & 34.4056 & 15.0861 & 6.8803
\end{array}
\]

All values are positive and increase consistently with the spectral cutoff. This is an independent implementation check; the proof itself is the continuous interval cover above.

## 6. Combination with the already closed time regions

The existing certificates give:

- \(\Delta(t)>22.726634\) for \(0<t\le0.01103\), by the Brascamp--Lieb T0 extension;
- \(J_\theta''(t)>0\) on the curved bridge \(0.01103\le t\le t_{\rm e}(\theta)\), by the full Arb partitioned-lobe certificate;
- \(J_\theta''(t)>0\) for \(t_{\rm e}(\theta)\le t\le0.025\): the compact 5,158-box elasticity cover and complete optical-tail \(q_2,q_3\) bounds give \(2.9\le e_\theta\le3.2\); the two-sided elasticity lemma then gives one positive-to-negative crossing of \(H_{\theta,t}\). Combined with the first-edge upward crossing, this propagates positivity to every spectral rate above \(\rho_2\);
- \(\Delta(t)>1.8\) for \(0.025\le t\le0.14\), by the present CDF-contour certificate;
- \(\Delta(t)>0\) for \(t\ge0.070\), by the late-time scalar \(\mathcal D(0.035)\) certificate.

The time regions overlap. Therefore the reverse-hazard comparison is now established on the full positive time axis:

\[
\boxed{h_X'(t)-h_T'(t)>0\qquad\text{for every }t>0.}
\]

This closes the reverse-hazard comparison lemma for the frozen \(\kappa=4\) benchmark. The subsequent insertion into the full capture-rate curvature identity remains a separate final-theorem step.

## 7. Reproducibility files

- 'certify_interpolation.py': archived full-transfer interval kernel and fixed contour quadrature grid (reused unchanged);
- 'robin_delta_taylor_cover.py': time-Taylor CDF moment cover;
- 'robin_delta_taylor_cover_input.json': frozen benchmark, interval cover, precision, and acceptance criteria;
- 'robin_delta_taylor_cover_output.txt': native output with all 87 accepted boxes;
- 'robin_delta_mid_diagnostic.py' and 'robin_delta_mid_diagnostic_output.txt': independent finite-mode spectral validation;
- 'robin_delta_taylor_cover_provenance.json': source, input, output hashes, dependencies, and runtime.
