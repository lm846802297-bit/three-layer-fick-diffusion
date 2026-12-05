# Derivative-response ratio: corrected final-curvature reduction

## 1. Physical observable and exact identity

The observable is the derivative-response ratio \(r(t)=G_R'(t)/G_L'(t)\), where \(G_L,G_R\) are the transformed normalized cumulative capture responses. Its exact spectral/convolution representation is
\[
r(t)=\frac{bM_Z}{a}\frac{F_T(t)}{F_X(t)}\frac{h_T(t)-\alpha}{h_X(t)+\beta},
\qquad a=L_1,\ c=\lambda_2,\ b=R_1,\ \alpha=c-a,\ \beta=b-c.
\]
Here \(F_X,F_T\) are the CDFs of the tilted variables \(X_c\) and \(T=X_c+Z_c\), and \(h_X=F_X'/F_X\), \(h_T=F_T'/F_T\). The response-ratio identity is equivalent to \(r=(bM_Z/a)(F_T'-\alpha F_T)/(F_X'+\beta F_X)\).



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

## 6. Verified curvature coverage

The following regions now have independently recorded certificates.

1. **Optical origin**
   \[
   \mathcal R(t)<-798.56,\qquad 0<t\le1/6400.
   \]
   The all-order transfer and reflected-path estimate is recorded in
   \`ROBIN_ELASTICITY_OPTICAL_MAINPATH_ANALYTIC_BOUND.md\` and
   \`robin_capture_curvature_optical_origin_bound.*\`.

2. **Optical bridge**
   \[
   \boxed{\mathcal R(t)<0,\qquad 1/6400\le t\le1/256.}
   \]
   The double-optical subinterval has upper bound \(-256.1658530\); the mixed T-optical/X-contour subinterval has upper bound \(-445.3382252\). See \`ROBIN_OPTICAL_CURVATURE_BRIDGE_CERTIFICATE.md\` and \`robin_optical_curvature_comparison.*\`.

3. **X endpoint in the mixed interval**
   \[
   R_X(t)<-612.56316,\qquad 49/30976\le t\le1/256.
   \]
   All 1,455 rational mean-value boxes passed. The per-box records, source hashes and provenance are in \`ROBIN_CAPTURE_X_COMPONENT_CONTINUOUS_CERTIFICATE.md\` and \`robin_capture_curvature_x_u_meanvalue_cover.*\`.

## 7. Remaining interval: continuously certified

The remaining interval has now been closed by two complementary continuous covers.

### 7.1 Direct total-curvature cover

On
\[
\frac1{256}\le t\le0.07,
\]
the exact CDF moment representation gives
\[
\phi_\theta=\frac{h_\theta''}{g_\theta}
-\frac{(h_\theta')^2}{g_\theta^2},
\qquad
\phi_\theta'=\frac{h_\theta'''}{g_\theta}
-\frac{3h_\theta'h_\theta''}{g_\theta^2}
+\frac{2(h_\theta')^3}{g_\theta^3}.
\]
The midpoint Taylor--Lagrange cover uses 1,210 rational panels. Every panel satisfies
\[
\overline{\mathcal R(m)}
+\sup_I|\mathcal R'|\frac{|I|}{2}<0.
\]
The largest certified upper bound is
\[
\boxed{\mathcal R(t)\le-76.03915984300719488896\ldots<0.}
\]
The weakest panel is
\[
\left[\frac{97}{5000},\frac{39}{2000}\right].
\]

### 7.2 T-component shape cover

On \([0.07,0.114]\), set
\[
A_T=-h_T',\qquad H_2=h_T'',\qquad H_3=h_T''',
\qquad g_T=h_T-\alpha,
\]
and
\[
\Xi_T=A_T^2-g_TH_2.
\]
The exact identities
\[
H_2'=H_3,\qquad \Xi_T'=-A_TH_2-g_TH_3
\]
allow midpoint Taylor--Lagrange enclosures on 440 equal rational panels. All panels pass, giving
\[
\boxed{H_2>832.2891234580177,\qquad
\Xi_T>1666.5669358263004.}
\]
The threshold-neighborhood certificate gives \(A_T>27.44\) on \([0.114,t_\star]\). Since \(A_T'=-H_2<0\) on \([0.07,0.114]\), it follows that \(A_T>0\) on \([0.07,t_\star]\). Thus
\[
g_T(t)=\int_t^{t_\star}A_T(s)\,ds>0,
\qquad
R_T=-\frac{\Xi_T}{g_T^2}<0.
\]
The analytic X-score theorem gives \(R_X<0\) for \(t\ge0.0231\), so
\[
\boxed{\mathcal R(t)<0\quad(0.07\le t\le0.114).}
\]

### 7.3 Full-domain theorem

The completed coverage is now:
\[
\begin{array}{ll}
0<t\le1/6400 &: \mathcal R<-798.56,\\
1/6400\le t\le1/256 &: \mathcal R<0,\\
1/256\le t\le0.07 &: \mathcal R\le-76.0391598430\ldots,\\
0.07\le t\le0.114 &: R_T<0,\ R_X<0,\\
0.114\le t<t_\star &: \mathcal R<0.
\end{array}
\]
Therefore the final curvature theorem is closed:
\[
\boxed{\mathcal R(t)<0\qquad(0<t<t_\star),}
\]
with
\[
0.115214306249<t_\star<0.115214326249.
\]

The complete new interval proof, all 1,650 per-panel records, exact source hashes, inputs, outputs and runtime provenance are archived in
\`ROBIN_REMAINING_INTERVAL_CONTINUOUS_CERTIFICATE.md\` and the companion \`robin_remaining_*\` and \`robin_T_component_*\` files. The old compact-cover PASS summaries remain superseded and are not used.


## 8. Consequent strict log-concavity theorem

The reverse-hazard gap has now also been closed on the full positive half-line:
\[
\Delta(t)=h_X'(t)-h_T'(t)>0,\qquad t>0.
\]
The origin interval follows from the complete optical \(q_2\) bound; the remaining intervals are covered by the archived geometric, adaptive, uniform, and late scalar certificates. Combining this with the full-domain curvature result gives the separate theorem
\[
\boxed{(\log r(t))''=-\Delta(t)+\mathcal R(t)<0,\qquad 0<t<t_\star.}
\]
The combined theorem and dependency hashes are archived in
ROBIN_CAPTURE_RATIO_STRICT_LOG_CONCAVITY_CERTIFICATE.md and
robin_capture_ratio_strict_log_concavity_provenance.json.
