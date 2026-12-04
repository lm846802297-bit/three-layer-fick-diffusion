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

Write
\[
F_\theta(t)=K_\theta t^{-1/2}e^{-\beta_\theta/t}
\left(1+a_\theta t+O(t^2)\right),
\]
so
\[
h_\theta(t)=\frac{\beta_\theta}{t^2}-\frac1{2t}+a_\theta+O(t).
\]

For a fixed shift \(d\), direct expansion gives
\[
\frac{h_\theta''}{h_\theta-d}
-\left(\frac{h_\theta'}{h_\theta-d}\right)^2
=\frac2{t^2}+\frac6{\beta_\theta t}+O(1).
\]

Here
\[
\beta_X=\frac{(7/22)^2}{4}=\frac{49}{1936},
\qquad
\beta_T=\frac{(1/2)^2}{4}=\frac1{16}.
\]
The \(2/t^2\) terms cancel in \(\mathcal R\), leaving
\[
\boxed{
\mathcal R(t)
=\frac6t\left(\frac1{\beta_T}-\frac1{\beta_X}\right)+O(1)
=-\frac{6912}{49t}+O(1).
}
\]
Thus \(\mathcal R(t)<0\) for all sufficiently small positive \(t\). This replaces the earlier incorrect finite-limit claim \(R_0\simeq-245.96\).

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

The exact target is a continuous outward-rounded proof of
\[
\boxed{\mathcal R(t)<\Delta(t)}
\]
on the compact interval between the two analytically controlled endpoint regions. The stronger \(\mathcal R<0\) remains the preferred route.

The corrected 214-box Arb cover source is prepared but its execution is pending because python-flint 0.9.0 is unavailable in the current runtime. Its previously claimed 214-box output and lower bound are withdrawn until a real run is performed.
