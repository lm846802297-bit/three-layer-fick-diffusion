# Continuous T-component curvature certificate on the remaining middle interval

## Result

The T-component curvature is strictly negative on the remaining middle interval:
\[
\boxed{R_T(t)<0,\qquad 0.0675\le t\le0.114.}
\]
Since the analytic X-component result gives \(R_X(t)<0\) for \(t\ge0.0231\), it follows that
\[
\boxed{\mathcal R(t)=R_T(t)+R_X(t)<0,\qquad0.0675\le t\le0.114.}
\]

The numerical cover actually includes the slightly larger interval
\[
\frac{1000000}{14814801}\le t\le\frac{390625}{3426201},
\]
which contains the requested interval \([0.0675,0.114]\).

## Exact sign reduction

Let
\[
g_T=h_T-\alpha,\qquad A_T=-h_T'>0,
\]
\[
\kappa_2=t^2h_T',\quad \kappa_3=t^3h_T'',\quad \kappa_4=t^4h_T'''.
\]
Define
\[
S_T=-\frac{\kappa_3}{\kappa_2}g_T+\frac{\kappa_2}{t}.
\]
The exact identity is
\[
\boxed{R_T=\frac{A_T}{t g_T^2}S_T.}
\]
The derivative used in the interval cover is
\[
S_T'(t)=\frac{t g_T(\kappa_3^2-\kappa_2\kappa_4-\kappa_2\kappa_3)+\kappa_2^3}
{t^2\kappa_2^2},
\]
and, with \(u_T=1/(4\sqrt t)\),
\[
\frac{dS_T}{du_T}=-\frac{1}{8u_T^3}S_T'(t).
\]

## Positivity of the prefactor

The 1,308-box interval cover establishes
\[
A_T(t)>18.1969920268>0
\]
throughout the computed interval. At its largest time endpoint,
\[
g_T(t_{\max})>0.0504104847102.
\]
Since \(g_T'=-A_T<0\), for every earlier time in the interval,
\[
g_T(t)\ge g_T(t_{\max})>0.
\]
Thus the prefactor \(A_T/(t g_T^2)\) is strictly positive throughout.

## Continuous mean-value cover

Use the common saddle parameter
\[
u_T=\frac1{4\sqrt t},\qquad
u_X=\frac7{11}u_T.
\]
The T-component domain is \(u_T\in[0.7404,0.96225]\). It was partitioned into 1,308 rational boxes. For each box \(I=[a,b]\), midpoint \(m\), the code evaluates outward enclosures of \(S_T(m)\) and \(S_T'\) on the full interval, then accepts only if
\[
\overline{S_T(m)}+\overline{\sup_I|dS_T/du_T|}\frac{b-a}{2}<0.
\]
All 1,308 boxes passed:

| Quantity | Certified result |
|---|---:|
| Boxes | 1,308 |
| Accepted | 1,308 |
| Failed | 0 |
| Minimum negative margin | \(0.3782791631751524\ldots\) |
| Maximum \(S_T\) upper bound | \(-0.3782791631751524\ldots\) |
| Minimum \(A_T\) lower bound | \(18.1969920268303\ldots\) |
| Endpoint \(g_T\) lower bound | \(0.0504104847102976\ldots\) |

The minimum margin occurs in box 1307.

## Numerical provenance

- ChatGPT Linux; Python 3.13.5; mpmath 1.3.0.
- mpmath.iv at 60 decimal digits; five CPU workers; GPU unused.
- CDF contour: 257 Gaussian nodes, step \(1/32\), cutoff 8.
- Raw-moment outward radius: \(1.3\times10^{-10}\), valid for \(u_T\le4\).
- Exact moment support is the repository file robin_threshold_cdf_moment_support.py, Git blob 24c936de001a0e07fce3a92c65ce8c94e405e7df.
- Exact numerical run source SHA-256: ee29fd7bc4ca2285bb458e276b0393671e04014cc7ed1caaac69118a632ad616.
- Reproduction source SHA-256: ed4144aaa6a6b7ce9cb36d2fd9505acb3e4d94767dfc932ac2266d55cb761386; its only difference is corrected rational time-endpoint metadata.
- Full per-box interval bounds are retained in the companion CSV; the aggregate and 25-chunk run manifest are archived in JSON.

## Scope

This closes the middle interval \([0.0675,0.114]\). Together with the optical-origin, optical-bridge, lower-middle and threshold-neighborhood certificates, the curvature sign is now covered on the full positive interval \((0,t_\star)\).
