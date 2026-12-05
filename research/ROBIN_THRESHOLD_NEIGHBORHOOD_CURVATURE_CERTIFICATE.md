# Continuous threshold-neighborhood curvature certificate

## 1. Result

The T-hazard endpoint inequality is continuously certified on
\[
\boxed{0.114\le t<t_\star},
\qquad
0.115214306249<t_\star<0.115214326249.
\]
Together with the analytic X-component result \(R_X(t)<0\) for \(t\ge0.0231\), this proves
\[
\boxed{\mathcal R(t)=R_T(t)+R_X(t)<0\quad(0.114\le t<t_\star).}
\]

## 2. Hazard identity

Write
\[
g_T(t)=h_T(t)-\alpha,\qquad A_T(t)=-h_T'(t)>0.
\]
The exact endpoint identity is
\[
g_T(t)=\int_t^{t_\star}A_T(s)\,ds.
\]
For \(\delta=t_\star-t\), if
\[
A_{\min}\le A_T(s)\le A_{\max},\qquad h_T''(s)\le H_{2,\max},
\]
then
\[
R_T(t)\le \frac{H_{2,\max}}{A_{\min}\delta}
-\frac{(A_{\min}/A_{\max})^2}{\delta^2}.
\]
It is sufficient that
\[
\delta_{\max}<\frac{(A_{\min}/A_{\max})^2A_{\min}}{H_{2,\max}}.
\]

## 3. Continuous interval cover

The interval \([0.114,0.115214326249]\) was partitioned into 64 equal rational panels. Every panel certified \(A_T>0\). The global outward bounds are
\[
A_{\min}>27.44,\qquad A_{\max}<56.61,\qquad H_{2,\max}<2054.24.
\]
Consequently,
\[
\delta_{\mathrm{crit}}>
\frac{(27.44/56.61)^2(27.44)}{2054.24}
=\frac{1291315424}{411450418719}>0.00313844.
\]
The actual maximum distance is
\[
\delta_{\max}=0.115214326249-0.114=0.001214326249.
\]
Thus the threshold inequality passes with a factor greater than 2.58.

The root bracket was independently checked:
\[
g_T(0.115214306249)>0,\qquad
g_T(0.115214326249)<0.
\]
Since \(A_T>0\), \(g_T\) is strictly decreasing, so \(g_T(t)>0\) for every \(t<t_\star\) in the covered interval.

## 4. Numerical provenance

- Environment: ChatGPT Linux, Linux 6.18.64 x86_64, glibc 2.41.
- Python 3.13.5; mpmath 1.3.0; mpmath.iv at 60 decimal digits.
- Five CPU worker processes; AMD EPYC 9V74; GPU unused.
- CDF contour: 257 Gaussian nodes, step \(1/32\), cutoff 8.
- Raw-moment outward radius: \(1.3\times10^{-10}\), inherited from the archived CDF moment certificate; the present interval satisfies \(u_T<1\), within its certified \(u\le4\) domain.
- No spectral roots or residues were recomputed.

The exact driver, moment support, input, output and hashes are archived under the robin_threshold_neighborhood_certificate prefix.

## 5. Combined full-domain result

This threshold-neighborhood certificate closes
\[
\mathcal R(t)<0,\qquad0.114\le t<t_\star.
\]
The remaining compact interval is now independently certified by
\`ROBIN_REMAINING_INTERVAL_CONTINUOUS_CERTIFICATE.md\`, which covers
\[
[1/256,0.114].
\]
Together with the optical-origin and optical-bridge certificates, the full theorem is
\[
\boxed{\mathcal R(t)<0\qquad(0<t<t_\star).}
\]
