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

## 6. Remaining proof task

The origin neighborhood is closed analytically on
\[
0<t\le\frac1{6400}.
\]
The adjacent compact bridge is now continuously certified:
\[
\boxed{\mathcal R(t)<0,\qquad \frac1{6400}\le t\le\frac1{256}.}
\]
This cover uses the CDF transfer contour with 193 Gaussian nodes, step \(1/24\), cutoff \(8\), and a freshly evaluated alias-plus-tail raw-moment error bound below \(10^{-6}\). Thirty-two initial time panels are adaptively bisected until every terminal interval has a strictly negative upper endpoint.

The threshold-side asymptotic in Section 5 closes a neighborhood of \(t_\star\). The remaining target is the compact interval between \(1/256\) and that threshold neighborhood:
\[
\boxed{\mathcal R(t)<\Delta(t),}
\]
with the stronger \(\mathcal R<0\) retained as the preferred route. The previously reported 2,140-box claim remains withdrawn; the new compact-bridge certificate is separately archived with its own source, input, output, and provenance.
