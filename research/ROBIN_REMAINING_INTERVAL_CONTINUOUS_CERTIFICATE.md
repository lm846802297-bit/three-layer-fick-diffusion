# Continuous curvature certificate for the remaining interval

## 1. Result

For the fixed three-layer Robin benchmark at \(\kappa=4\), the remaining interval is now continuously certified:
\[
\boxed{\mathcal R(t)<0,\qquad \frac1{256}\le t\le0.114.}
\]
The proof uses two complementary covers:

1. A direct total-curvature mean-value cover on \([1/256,0.07]\), with 1,210 rational panels.
2. A T-component shape cover on \([0.07,0.114]\), with 440 rational panels, proving \(h_T''>0\) and \(\Xi_T=(-h_T')^2-(h_T-\alpha)h_T''>0\). Together with the threshold-neighborhood hazard certificate and the analytic X-score theorem, this gives \(R_T<0\) and \(R_X<0\) there.

The minimum certified total-curvature margin on the direct cover is
\[
\boxed{\mathcal R(t)\le-76.03915984300719\ldots}
\]
The T-shape cover gives
\[
\boxed{h_T''(t)>832.2891234580177\ldots,\qquad
\Xi_T(t)>1666.5669358263004\ldots.}
\]

## 2. Direct total-curvature cover on \([1/256,0.07]\)

Write
\[
\phi_\theta(t)=(\log g_\theta(t))'',\qquad
\mathcal R(t)=\phi_T(t)-\phi_X(t),
\]
where \(g_T=h_T-\alpha\) and \(g_X=h_X+\beta\). The CDF moment representation gives
\[
h_\theta'=\frac{\kappa_2}{t^2},\qquad
h_\theta''=\frac{\kappa_3}{t^3},\qquad
h_\theta'''=\frac{\kappa_4}{t^4},
\]
with the second through fourth cumulants formed from \(J_0,\ldots,J_4\). Hence
\[
\phi_\theta=\frac{h_\theta''}{g_\theta}
-\frac{(h_\theta')^2}{g_\theta^2},
\]
\[
\phi_\theta'=\frac{h_\theta'''}{g_\theta}
-\frac{3h_\theta'h_\theta''}{g_\theta^2}
+\frac{2(h_\theta')^3}{g_\theta^3}.
\]
For each rational panel \(I=[a,b]\), with midpoint \(m\), the interval calculation certifies
\[
\mathcal R(t)\le
\overline{\mathcal R(m)}
+\sup_{s\in I}|\mathcal R'(s)|\frac{b-a}{2}.
\]
The partition is:

| Interval | Panels | Width |
|---|---:|---:|
| \([1/256,0.01]\) | 610 | less than \(10^{-5}\) |
| \([0.01,0.07]\) | 600 | \(10^{-4}\) |
| Total | **1,210** | |

All 1,210 panels pass. The largest certified upper bound is
\[
\max_I\overline{\mathcal R(I)}
=-76.03915984300719488896\ldots<0.
\]
It occurs in panel 704:
\[
I_{704}=\left[\frac{97}{5000},\frac{39}{2000}\right].
\]
The largest interval bound on \(|\mathcal R'|\) is less than
\[
8.5578245344\times10^7.
\]

## 3. T-component sign on \([0.07,0.114]\)

Set
\[
g_T=h_T-\alpha,\qquad A_T=-h_T'>0,
\qquad H_2=h_T'',\qquad H_3=h_T'''.
\]
Define the denominator-free curvature numerator
\[
\boxed{\Xi_T=A_T^2-g_TH_2.}
\]
Whenever \(g_T>0\),
\[
R_T=(\log g_T)''
=\frac{H_2}{g_T}-\frac{A_T^2}{g_T^2}
=-\frac{\Xi_T}{g_T^2}.
\]
The exact derivative identities are
\[
H_2'=H_3,
\qquad
\boxed{\Xi_T'=-A_TH_2-g_TH_3.}
\]
They use only \(J_0,\ldots,J_4\).

The interval \([0.07,0.114]\) was divided into 440 equal rational panels of width \(10^{-4}\). On each panel, midpoint Taylor--Lagrange bounds were used for both \(H_2\) and \(\Xi_T\):
\[
H_2(t)\ge\underline{H_2(m)}
-\sup_I|H_3|\frac{|I|}{2},
\]
\[
\Xi_T(t)\ge\underline{\Xi_T(m)}
-\sup_I|\Xi_T'|\frac{|I|}{2}.
\]
All 440 panels pass, with global lower bounds
\[
\boxed{H_2>832.2891234580177663,}
\]
\[
\boxed{\Xi_T>1666.5669358263004590.}
\]
The weakest panel is the final one,
\[
\left[\frac{1139}{10000},\frac{57}{500}\right].
\]

The independent 64-panel threshold certificate gives
\[
A_T>27.44\quad\text{on }[0.114,t_\star].
\]
Since \(A_T'=-H_2<0\) on \([0.07,0.114]\), it follows that
\[
A_T(t)\ge A_T(0.114)>27.44
\quad (0.07\le t\le0.114).
\]
Thus \(A_T>0\) on \([0.07,t_\star]\), and the exact endpoint identity
\[
g_T(t)=\int_t^{t_\star}A_T(s)\,ds
\]
gives \(g_T(t)>0\). Therefore \(\Xi_T>0\) implies
\[
\boxed{R_T(t)<0\quad(0.07\le t\le0.114).}
\]
The analytic X-score certificate gives \(q_X'>0\) and \(q_X<0\) for \(t\ge0.0231\), hence \(R_X<0\) throughout this interval. Consequently,
\[
\boxed{\mathcal R(t)<0\quad(0.07\le t\le0.114).}
\]

## 4. Combined remaining-interval conclusion

The direct cover closes \([1/256,0.07]\), and the T-shape/X-score argument closes \([0.07,0.114]\). Therefore
\[
\boxed{\mathcal R(t)<0\quad\left(\frac1{256}\le t\le0.114\right).}
\]
Combining with the independently archived optical-origin and optical-bridge certificates on \((0,1/256]\), and the threshold-neighborhood certificate on \([0.114,t_\star)\), yields the full result
\[
\boxed{\mathcal R(t)<0\qquad(0<t<t_\star),}
\]
where
\[
0.115214306249<t_\star<0.115214326249.
\]

## 5. Numerical provenance

- Environment: ChatGPT Linux container; Linux 6.18.64 x86_64, glibc 2.41.
- CPU: AMD EPYC 9V74, five worker processes.
- Python 3.13.5; mpmath 1.3.0; `mpmath.iv` at 60 decimal digits.
- CDF contour: 257 Gaussian nodes, step \(1/32\), cutoff 8.
- Outward raw-moment radius: \(1.3\times10^{-10}\), valid for \(u\le4\). All T and X saddle parameters in these two covers lie in that range.
- GPU unused. No spectral roots or residues were recomputed.
- R-cover accumulated wall time across 12 checkpointed chunks: 354.7517395 s.
- T-shape cover accumulated wall time across five checkpointed chunks: 65.6234097 s.

## 6. Reproduction artifacts

- `remaining_R_cover.py`: direct total-curvature mean-value cover.
- `t_component_shape_cover.py`: T-component \(H_2,\Xi_T\) cover.
- `robin_threshold_cdf_moment_support.py`: common CDF moment engine.
- `robin_remaining_R_1210_panel_certificate.csv`: all 1,210 direct-curvature panels.
- `robin_T_component_H2_Xi_440_panel_certificate.csv`: all 440 T-shape panels.
- Separate input, output and provenance JSON files preserve parameters, aggregate results, and SHA-256 hashes.

Run the direct cover in chunks:
~~~bash
for start in 0 100 200 300 400 500 600 700 800 900 1000 1100; do
  python remaining_R_cover.py --start $start --count 100 --workers 5
done
~~~
Run the T-shape cover in chunks:
~~~bash
for start in 0 100 200 300 400; do
  python t_component_shape_cover.py --start $start --count 100 --workers 5
done
~~~

## 7. Independent tail-average quadratic verification on [0.07,0.114]

A second continuous route has now been completed on the upper part of the remaining interval. It uses the endpoint identity
\[
g_T(t)=\int_t^{t_\star}A_T(s)\,ds,\qquad
\overline A_T(t)=\frac{g_T(t)}{t_\star-t},
\]
and
\[
\overline A_T'(t)=\frac{\overline A_T(t)-A_T(t)}{t_\star-t}.
\]
The exact T-component curvature identity becomes
\[
R_T(t)=\frac{h_T''(t)}{\delta\overline A_T(t)}
-\frac{A_T(t)^2}{\delta^2\overline A_T(t)^2},
\qquad \delta=t_\star-t.
\]
With panelwise outward bounds \(B_j\le -R_X\), \(a_j\le A_T\),
\(\underline A_j\le\overline A_T\le\overline A_j\), and
\(h_T''\le H_j\), it is sufficient that
\[
P_j(\delta)=B_j\delta^2-\frac{H_j}{\underline A_j}\delta
+\left(\frac{a_j}{\overline A_j}\right)^2>0.
\]

The 440 equal rational panels on \([0.07,0.114]\) all pass. The minimum exact-rational margin is
\[
\boxed{\min_j\min_{\delta\in I_{\delta,j}}P_j(\delta)
=0.7883126986454061\ldots>0,}
\]
at panel 1396, \(J_{1396}=[0.0886,0.0887]\). A separate direct-cumulant implementation confirms the tail-average identity and strict negativity of \(\mathcal R\) at 32 panel midpoints. The complete local SHA-256 manifest passes all nine artifact checks.

This gives an independent direct-curvature verification of the same interval already closed by the \(H_2,\Xi_T\) shape cover in Section 3. The lower interval \([1/256,0.07]\) is already closed by the 1,210-panel direct total-curvature cover in Section 2; no additional tail-average computation is required there.

Reproduction artifacts:
- ROBIN_TAIL_AVERAGE_QUADRATIC_CERTIFICATE.md
- robin_tail_average_quadratic_cover.py
- robin_tail_average_440_panel_certificate_input.json
- robin_tail_average_440_panel_certificate_output.json
- robin_tail_average_440_panel_certificate.csv
- robin_tail_average_440_panel_certificate_provenance.json
- robin_full_domain_coverage_audit.py
- robin_full_domain_coverage_audit_2026-12-05.json
- robin_full_domain_coverage_audit_provenance_2026-12-05.json
