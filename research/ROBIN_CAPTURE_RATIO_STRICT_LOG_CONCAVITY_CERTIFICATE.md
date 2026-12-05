# Strict log-concavity of the three-layer Robin capture-rate ratio

## 1. Theorem

For the fixed equal-resistance three-layer Fick-Robin benchmark
\[
\kappa=4,\qquad
(w_1,w_2,w_3)=\left(\frac{25}{66},\frac4{33},\frac12\right),
\qquad
(D_1,D_2,D_3)=\left(25,\frac14,1\right),
\]
let \(r(t)>0\) be the capture-rate ratio on \(0<t<t_\star\), with
\[
0.115214306249<t_\star<0.115214326249.
\]
The exact curvature decomposition is
\[
\boxed{
(\log r(t))''=-\Delta(t)+\mathcal R(t),
\qquad
\Delta(t)=h_X'(t)-h_T'(t).
}
\]

Two independently certified sign results are now available:
\[
\boxed{\Delta(t)>0\quad\text{for every }t>0,}
\]
and
\[
\boxed{\mathcal R(t)<0\quad\text{for every }0<t<t_\star.}
\]
Therefore
\[
\boxed{
(\log r(t))''<0,\qquad 0<t<t_\star.
}
\]
Thus \(r\) is strictly log-concave on the full positive interval up to the threshold.

## 2. Proof

The reverse-hazard gap is positive on five adjacent regions:

1. \(0<t\le10^{-4}\): the analytic optical expansion gives
   \[
   \Delta(t)>\frac{0.0743758968884562}{t^3}.
   \]
2. \(10^{-4}\le t\le0.0015\): 273 geometric rational panels, all accepted, with minimum lower bound \(2.0817709796\times10^7\).
3. \(0.0015\le t\le0.025\): 108 adaptive rational terminal panels, all accepted, with minimum lower bound \(4083.7186872\).
4. \(0.025\le t\le0.070\): 180 equal rational panels, all accepted, with minimum lower bound \(121.1386367\).
5. \(t\ge0.070\): the late scalar comparison gives
   \[
   \mathcal D(0.035)>16.6704063459,
   \]
   which implies \(\Delta(t)>0\) throughout the late-time half-line.

The final-curvature component is negative on the full threshold domain:

1. \(0<t\le1/6400\): the optical-origin certificate gives \(\mathcal R<-798.56\).
2. \(1/6400\le t\le49/30976\): the endpoint-specific optical comparison gives \(\mathcal R<-256.1658530\).
3. \(49/30976\le t\le1/256\): the mixed optical/contour comparison gives \(\mathcal R<-445.3382252\).
4. \(1/256\le t\le0.07\): 1,210 continuous interval boxes give \(\mathcal R<-76.0391598430\).
5. \(0.07\le t\le0.114\): 440 continuous interval boxes prove \(H_2>0\) and \(\Xi_T>0\), hence \(R_T<0\); the analytic X-component theorem gives \(R_X<0\).
6. \(0.114\le t<t_\star\): the threshold-neighborhood hazard inequality proves \(R_T<0\), while the analytic X-component theorem gives \(R_X<0\).

Combining the two strict signs in the exact decomposition proves the theorem.

## 3. Consequence

Since \((\log r)''<0\), the logarithmic slope
\[
\frac{d}{dt}\log r(t)
\]
is strictly decreasing on \((0,t_\star)\). Consequently, \(r\) has at most one stationary point on this interval; if a stationary point exists, it is a strict global maximum on the interval.

The theorem is for the stated \(\kappa=4\) three-layer benchmark. The proof uses the existing spectral-root and residue enclosures and does not recompute them.

## 4. Reproducibility and evidence

The curvature-component proof and reverse-hazard-gap proof are separately archived. Their exact Git blob identifiers, native outputs, panel ledgers, and numerical provenance are collected in
robin_capture_ratio_strict_log_concavity_provenance.json.

The principal reports are:
- ROBIN_REMAINING_INTERVAL_CONTINUOUS_CERTIFICATE.md
- ROBIN_DELTA_ORIGIN_ANALYTIC_CERTIFICATE.md
- ROBIN_DELTA_SHORT_TIME_GEOMETRIC_CERTIFICATE.md
- ROBIN_DELTA_EARLY_MIDDLE_INTERVAL_CONTINUOUS_CERTIFICATE.md
- ROBIN_DELTA_MIDDLE_INTERVAL_CONTINUOUS_CERTIFICATE.md
- ROBIN_DELTA_LATE_SCALAR_INTERVAL_CERTIFICATE.md
