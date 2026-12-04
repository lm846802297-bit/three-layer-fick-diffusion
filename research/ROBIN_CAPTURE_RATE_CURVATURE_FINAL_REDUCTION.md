# Original capture-rate ratio: corrected final-curvature reduction

## 1. Exact identity

\[
\mathcal C(t)=(\log r(t))''=-\Delta(t)+\mathcal R(t),
\qquad \Delta=h_X'-h_T',
\]
where
\[
\begin{aligned}
\mathcal R={}&
\frac{h_T''}{h_T-\alpha}
-\frac{(h_T')^2}{(h_T-\alpha)^2}\\
&-\frac{h_X''}{h_X+\beta}
+\frac{(h_X')^2}{(h_X+\beta)^2}.
\end{aligned}
\]
The positive domain ends at \(h_T(t_\star)=\alpha=c-a\).

## 2. Correct CDF transfer

The CDF-normalized transfer is \(R_\theta=R_XR_Z^\theta\). The common density-tilt normalization \(c=\lambda_2\) cancels and does not produce an extra \((1+ch^2)\) factor.

## 3. Actual corrected point diagnostic

An actual mpmath.iv run at 60 decimal digits, 257 Gaussian nodes, step \(1/32\), cutoff 8 and the inherited raw-moment radius \(1.3\times10^{-10}\) gives

\[
t_\star\in(0.115214306249,0.115214326249).
\]

At 13 listed times from \(0.025\) through \(0.104\), the interval upper endpoints for both \(\mathcal R\) and \(\mathcal C\) are negative. The complete native output is archived in robin_capture_curvature_corrected_point_check_output.txt.

The \(1.3\times10^{-10}\) raw-moment radius is inherited from the archived diagnostic setup; its contour alias/tail derivation was not re-executed in this run. These are point diagnostics, not a continuous proof.

## 4. Correct optical-origin asymptotic

Write the CDF transfer expansion as
\[
F_\theta(t)=K_\theta t^{-1/2}e^{-\beta_\theta/t}
\left(1+c_1(\theta)\frac{t}{\sqrt{\beta_\theta}}+O(t^2)\right),
\]
where
\[
c_1(\theta)=-\frac45-\frac{16}{5}\theta.
\]
Consequently
\[
h_\theta(t)=C+\frac{\beta_\theta}{t^2}
-\frac1{2t}+\lambda_\theta
+\frac{c_1(\theta)}{\sqrt{\beta_\theta}}+O(t).
\]
For a fixed shift \(d\), if
\[
h_\theta(t)-d=\frac{\beta_\theta}{t^2}
-\frac1{2t}+\gamma_\theta+O(t),
\]
then
\[
(\log(h_\theta-d))''
=\frac2{t^2}
+\frac{2\gamma_\theta}{\beta_\theta}
-\frac1{4\beta_\theta^2}+O(t).
\]
The \(t^{-1}\) terms cancel within each logarithmic curvature.

For the T and X factors define
\[
\gamma_T=L_1+\frac{c_1(1)}{\sqrt{\beta_T}}
=L_1-16,
\]
\[
\gamma_X=R_1+\frac{c_1(0)}{\sqrt{\beta_X}}
=R_1-\frac{176}{35}.
\]
The certified spectral intervals give
\[
R_0:=\lim_{t\to0^+}\mathcal R(t)
\in[-988.932053916709,\,-988.932053916708].
\]
Thus the origin limit is strictly negative.

More strongly, the corrected all-order optical coefficient recurrence and the full reflected-path derivative envelope prove
\[
\boxed{\mathcal R(t)<-798.56,\qquad 0<t\le1/6400.}
\]
The derivation and exact rational bounds are recorded in
ROBIN_ELASTICITY_OPTICAL_MAINPATH_ANALYTIC_BOUND.md and
robin_capture_curvature_optical_origin_bound.py.

## 5. Threshold-side asymptotic

Let
\[
h_T(t)-\alpha=(t_\star-t)g(t),\qquad g(t_\star)>0.
\]
Then
\[
\boxed{
\mathcal R(t)
=-\frac1{(t_\star-t)^2}
+O\left(\frac1{t_\star-t}\right)
}
\]
as \(t\uparrow t_\star\). Hence the threshold-side curvature is strictly negative sufficiently close to \(t_\star\).

## 6. Final-curvature sign: closed

The full positive-domain sign is now covered by three overlapping arguments.

1. **Optical origin**
   \[
   \mathcal R(t)<-798.56,\qquad 0<t\le1/6400.
   \]
   This is the analytic all-order transfer and reflected-path certificate in Section 4.

2. **Compact interval**
   A fresh continuous interval cover proves
   \[
   \mathcal R(t)<0,\qquad 1/6400\le t\le0.114.
   \]
   The cover uses 193 Gaussian nodes, step \(1/24\), cutoff \(8\), and a newly evaluated trapezoid alias-plus-Gaussian-tail bound below \(10^{-6}\). It uses 64 initial panels and adaptive bisection. The separate cover on \([1/6400,1/256]\) is an independent overlapping verification.

3. **Threshold neighborhood**
   The root is bracketed by
   \[
   0.115214306249<t_\star<0.115214326249.
   \]
   On \([0.114,0.116]\), the interval driver certifies \(A_T=-h_T'>0\), with bounds \(A_{\min}\le A_T\le A_{\max}\) and \(h_T''\le H_{2,\max}\). Since
   \[
   h_T(t)-\alpha=\int_t^{t_\star}A_T(s)\,ds,
   \]
   putting \(\delta=t_\star-t\) gives
   \[
   R_T(t)\le
   \frac{H_{2,\max}}{A_{\min}\delta}
   -\frac{(A_{\min}/A_{\max})^2}{\delta^2}.
   \]
   If \(H_{2,\max}\le0\), then \(R_T<0\) immediately. Otherwise the certified inequality
   \[
   t_\star^{\rm upper}-0.114
   <
   \frac{(A_{\min}/A_{\max})^2A_{\min}}{H_{2,\max}}
   \]
   closes the threshold neighborhood. The analytic result \(R_X<0\) for \(t\ge0.0231\) then gives \(\mathcal R=R_T+R_X<0\).

Combining the three regions,
\[
\boxed{\mathcal R(t)<0\qquad(0<t<t_\star).}
\]

The reproducible drivers, input specifications, acceptance outputs, and Git-blob provenance are archived in:
- robin_capture_curvature_optical_origin_bound.*
- robin_capture_curvature_compact_interval_cover.*
- robin_capture_curvature_final_compact_cover.*

No spectral roots or residues were recomputed in these final-curvature covers.
