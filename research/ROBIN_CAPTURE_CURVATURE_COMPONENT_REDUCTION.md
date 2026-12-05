# Derivative-response ratio curvature: componentwise reduction

## 1. Physical observable and exact decomposition

The curvature studied below is that of the derivative-response ratio \(r(t)=G_R'(t)/G_L'(t)\), with exact factorization
\[
r(t)=C_0\frac{F_T(t)}{F_X(t)}\frac{h_T(t)-\alpha}{h_X(t)+\beta},
\qquad C_0=\frac{bM_Z}{a},\quad \alpha=c-a,\quad\beta=b-c.
\]
The CDFs \(F_X,F_T\) belong to the exponentially tilted variables \(X_c\) and \(T=X_c+Z_c\). The functions \(h_X,h_T\) are their reverse-hazard rates.



On the positive domain \(0<t<t_\star\), write
\[
r(t)=C_0\frac{F_T(t)}{F_X(t)}
\frac{h_T(t)-\alpha}{h_X(t)+\beta},
\qquad
\alpha=c-a,\quad \beta=b-c.
\]
Then
\[
(\log r)''=-\Delta+\mathcal R,\qquad
\Delta=h_X'-h_T',
\]
and
\[
\mathcal R=R_T+R_X,
\]
where
\[
R_T=(\log(h_T-\alpha))'',\qquad
R_X=-(\log(h_X+\beta))''.
\]

Put \(A_\theta=-h_\theta'>0\) and \(e_\theta=t h_\theta''/A_\theta\). Then
\[
R_T=\frac{A_T}{(h_T-\alpha)^2}
\left(\frac{e_T(h_T-\alpha)}{t}-A_T\right),
\]
\[
R_X=\frac{A_X}{(h_X+\beta)^2}
\left(A_X-\frac{e_X(h_X+\beta)}{t}\right).
\]

## 2. Analytic closure of the X component

This component is now closed analytically on the entire capture-positive interval \(0<t<t_\star\).

Let \(f=f_X\), \(F=F_X\), \(h=f/F\), and \(q=(\log f)'\). The exact identity
\[
h'=h(q-h)
\]
implies
\[
\boxed{
h h''-(h')^2
=h^2\bigl[q'+h(h-q)\bigr].
}
\tag{2.1}
\]

The existing benchmark score-shape certificates establish
\[
q_X'(t)>0,\qquad q_X(t)<0,\qquad t\ge0.0231.
\]
Therefore \(q_X'+h_X(h_X-q_X)>0\), and (2.1) gives
\[
h_Xh_X''-(h_X')^2>0.
\]
In particular \(h_X''>0\). Adding the positive constant \(\beta\) preserves strict log-convexity:
\[
(h_X+\beta)h_X''-(h_X')^2
=h_Xh_X''-(h_X')^2+\beta h_X''>0.
\]
Consequently
\[
\boxed{
R_X(t)=-(\log(h_X(t)+\beta))''<0,
\qquad t\ge0.0231.
}
\tag{2.2}
\]

The score-shape input is independently archived in:
- ROBIN_SCORE_QPP_MIDDLE_INTERVAL_CERTIFICATE.md: \(q_X''>0\) on \([0.0015,0.0231]\);
- ROBIN_SCORE_QPRIME_LATE_INTERVAL_CERTIFICATE.md: \(q_X'>0\) on \([0.0231,\infty)\) and \(q_X(0.0231)<0\);
- ROBIN_SCORE_THIRD_CUMULANT_SHORT_TIME_ANALYTIC.md: optical short-time score continuation.

Since \(q_X'>0\) and \(q_X(0.0231)<0\), the score remains negative for all later times: the score increases to its negative first-pole limit. Thus \(R_X<0\) on the entire compact capture-positive region \([0.025,t_\star)\).

## 3. Corrected CDF point diagnostics for the T component

The corrected CDF transfer is \(R_\theta=R_XR_Z^\theta\). The mpmath.iv 60-digit point checker gives:

| \(t\) | \(R_T\) | \(R_X\) | \(\mathcal R=R_T+R_X\) |
|---:|---:|---:|---:|
| 0.025 | 3074.2215 | -3336.8346 | -262.6130 |
| 0.040 | 934.9957 | -1291.8896 | -356.8938 |
| 0.060 | 115.5003 | -610.8587 | -495.3584 |
| 0.065 | 0.0052 | -533.4329 | -533.4278 |
| 0.070 | -112.4459 | -469.3956 | -581.8415 |
| 0.080 | -407.6325 | -365.1117 | -772.7442 |
| 0.100 | -3754.9502 | -211.3052 | -3966.2554 |
| 0.110 | -36158.1378 | -155.7922 | -36313.9300 |

The raw-moment radius \(1.3\times10^{-10}\) is inherited from the archived contour setup; its alias/tail derivation was not rerun in this execution. These are point diagnostics only.

The sign change of \(R_T\) is isolated by point interval bisection:
\[
t_{R_T=0}\in(0.065000228882,\,0.065000236511).
\]
This is a diagnostic bracket pending a fresh contour-error derivation.

## 4. Efficient proof split

The X component is already strictly negative. The remaining proof is now a scalar upper bound on \(R_T+R_X\).

1. On the initial compact segment, where \(R_T\) can be positive, prove \(R_T<-R_X\).
2. After the unique zero of \(R_T\), prove \(R_T\le0\). Then \(\mathcal R<0\) follows immediately from (2.2).
3. Use the optical-origin and threshold asymptotics to close the two endpoint neighborhoods.

The exact compact acceptance condition remains \(\mathcal R<\Delta\); proving \(\mathcal R<0\) is the stronger preferred route.

## 5. Historical proof targets (superseded by Sections 6–7)

- Establish a continuous strict upper bound \(R_T<-R_X\) on the initial compact segment.
- Certify the single sign change of \(R_T\), or use a direct continuous cover of \(R_T\) on the later compact segment.
- Re-derive the contour alias/tail bound for the final-curvature moment jets, rather than relying on the inherited point-diagnostic radius.

The point diagnostics were used to select the later interval subdivisions. The original open targets listed in this section were subsequently closed by the continuous origin, compact, and threshold certificates in Sections 6–7.


## 6. Update: optical-origin neighborhood closed (2026-12-05)

The all-order CDF transfer expansion has been corrected. In particular, the linear factors contribute at every order:
\[
\ell_n^X=\frac{(-1)^n}{n}\left(\frac45\right)^n
+\mathbf1_{2\mid n}\frac{(-1)^{m+1}}m(G^m-B^m),
\]
\[
\ell_n^Z=\frac{(-1)^n}{n}\left(4^n-\left(\frac45\right)^n\right)
+\mathbf1_{2\mid n}\frac{(-1)^{m+1}}m(B^m-L^m).
\]
The corrected complete reflected optical-tail bounds are
\[
q_2<0.021342004,\qquad q_3<0.012236891
\quad(\theta\in[0,1],\ u\ge4).
\]

For the final curvature, write
\[
h_T-\alpha=\frac{\beta_T}{t^2}(1+z_T),\qquad
h_X+\beta=\frac{\beta_X}{t^2}(1+z_X).
\]
The common \(2/t^2\) terms cancel:
\[
\mathcal R=(\log(1+z_T))''-(\log(1+z_X))''.
\]
Exact rational derivative envelopes, including all reflected paths, give
\[
\boxed{\mathcal R(t)<-798.56,\qquad 0<t\le1/6400.}
\]
The finite origin limit is
\[
\lim_{t\to0^+}\mathcal R(t)
\in[-988.932053916709,-988.932053916708].
\]

The input, driver, native output, and provenance are archived in:
- robin_capture_curvature_optical_origin_bound.py
- robin_capture_curvature_optical_origin_bound_input.json
- robin_capture_curvature_optical_origin_bound_output.txt
- robin_capture_curvature_optical_origin_bound_provenance.json
- robin_capture_curvature_origin_limit.py and its output.

The remaining final-curvature task is the continuous compact interval from \(1/6400\) to the threshold-side neighborhood. The earlier unverified 2,140-box claim remains withdrawn.


## 7. Update: compact bridge also closed (2026-12-05)

The interval between the origin certificate and the first compact endpoint has now passed a continuous cover:
\[
\boxed{\mathcal R(t)<0,\qquad \frac1{6400}\le t\le\frac1{256}.}
\]
The CDF contour calculation uses 193 Gaussian nodes, step \(1/24\), cutoff \(8\), and a newly evaluated alias-plus-tail raw-moment error bound below \(10^{-6}\). The time interval is covered by 32 initial panels with adaptive bisection; every terminal interval has a strictly negative upper endpoint.

The reproducible source, input, output summary, and provenance are:
- robin_capture_curvature_compact_interval_cover.py
- robin_capture_curvature_compact_interval_cover_input.json
- robin_capture_curvature_compact_interval_cover_output.txt
- robin_capture_curvature_compact_interval_cover_provenance.json

The final threshold-neighborhood cover is also closed. Combining the origin, compact, and threshold certificates gives \(\mathcal R(t)<0\) throughout \(0<t<t_\star\).
