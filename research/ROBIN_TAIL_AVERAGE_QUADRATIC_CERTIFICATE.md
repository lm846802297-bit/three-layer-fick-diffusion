# Tail-average quadratic certificate on [0.07, 0.114]

## Result

For the fixed three-layer Robin benchmark at \(\kappa=4\), the tail-average quadratic criterion is continuously certified on
\[
\boxed{\mathcal R(t)<0,\qquad 0.07\le t\le0.114.}
\]
The 440 rational panels all pass. The minimum exact-rational quadratic margin is
\[
\boxed{\min_j\min_{\delta\in I_{\delta,j}}P_j(\delta)
=0.7883126986454061\ldots>0,}
\]
attained in panel 1396, \([0.0886,0.0887]\), at its right endpoint in \(\delta\).

## 1. Exact tail-average identity

Let
\[
A_T(t)=-h_T'(t),\qquad g_T(t)=h_T(t)-\alpha,
\qquad \delta=t_\star-t.
\]
The endpoint identity gives
\[
g_T(t)=\int_t^{t_\star}A_T(s)\,ds.
\]
Define
\[
\overline A_T(t)=\frac{g_T(t)}{\delta}.
\]
Then
\[
\boxed{R_T(t)=\frac{h_T''(t)}{\delta\overline A_T(t)}
-\frac{A_T(t)^2}{\delta^2\overline A_T(t)^2}.}
\]
The derivative identity needed for centered interval enclosures is
\[
\boxed{\overline A_T'(t)=\frac{\overline A_T(t)-A_T(t)}{t_\star-t}.}
\]
It follows by differentiating \(g_T/\delta\) and using \(g_T'=-A_T\).

## 2. Panelwise sufficient condition

On a panel \(J_j\), compute outward rational bounds
\[
B_j\le -R_X(t),\quad A_T(t)\ge a_j,
\]
\[
\underline A_j\le\overline A_T(t)\le\overline A_j,
\quad h_T''(t)\le H_j.
\]
Then
\[
\mathcal R(t)\le
\frac{H_j}{\underline A_j\delta}
-\frac{a_j^2}{\overline A_j^2\delta^2}-B_j.
\]
Thus it is sufficient that
\[
\boxed{P_j(\delta)=B_j\delta^2
-\frac{H_j}{\underline A_j}\delta
+\left(\frac{a_j}{\overline A_j}\right)^2>0.}
\]
The allowed offset interval is
\[
\delta\in[t_{\star,-}-b_j,\ t_{\star,+}-a_j],
\quad t_\star\in[0.115214306249,0.115214326249].
\]
Since \(B_j>0\), the quadratic minimum was computed exactly with rational arithmetic by checking its vertex and the two interval endpoints.

## 3. Continuous interval cover

The time interval \([0.07,0.114]\) is divided into 440 equal rational panels of width \(10^{-4}\). For each panel, the driver uses midpoint enclosures and interval derivative bounds:

- \(B_j\): midpoint \(\phi_X\) minus the bound on \(|\phi_X'|\) times half-width;
- \(a_j\): midpoint \(A_T\) minus the bound on \(|h_T''|\) times half-width;
- \(H_j\): midpoint \(h_T''\) plus the bound on \(|h_T'''|\) times half-width;
- \(\overline A_T\): midpoint \(g_T/\delta\), with the derivative bound from \(\overline A_T'=(\overline A_T-A_T)/\delta\).

All interval endpoints are rounded outward to rational multiples of \(10^{-6}\). The final quadratic minimization uses exact \`fractions.Fraction\` arithmetic.

| Quantity | Certified result |
|---|---:|
| Panels | 440 |
| Accepted | 440 |
| Failed | 0 |
| Minimum \(B_j\) | 132.128296 |
| Minimum \(a_j\) | 42.093902 |
| Maximum \(H_j\) | 13955.877665 |
| Minimum \(\underline A_j\) | 38.489516 |
| Maximum \(\overline A_j\) | 110.253947 |
| Minimum quadratic margin | 0.7883126986454061 |

All quadratic minima occur at the right endpoint of the allowed \(\delta\)-interval. The smallest ratio of the unconstrained vertex to the upper endpoint is 3.04422395, so the vertex lies to the right of every allowed interval.

## 4. Comparison with the global-extrema quadratic

Using the same panelwise \(B_j,H_j\) but the earlier global bounds \(m=27.44\), \(M=56.61\), the original quadratic passes only 38 of 440 panels. Its minimum is \(-21.8160597155\) in the first panel. The tail-average formulation passes all 440 panels because it retains the local ratio \(a_j/\overline A_j\) instead of the global ratio \(m/M\).

## 5. Independent checks and provenance

A separate direct-cumulant implementation checked 32 panel midpoints. At every point, the direct formula for \(R_T\) overlaps the tail-average identity and the direct \(\mathcal R\) interval has a strictly negative upper endpoint.

The run used Python 3.13.5, mpmath 1.3.0, \`mpmath.iv\` at 60 decimal digits, five CPU workers, and no GPU. The existing frozen CDF moment support was reused: 257 Gaussian nodes, step \(1/32\), cutoff 8, raw-moment outward radius \(1.3\times10^{-10}\), valid for saddle parameter \(u\le4\). The bound is derived in \`ROBIN_ELASTICITY_FOURTH_MOMENT_REDUCTION.md\` Section 4:
\[
E_{\rm alias}<3.812\times10^{-12},\quad
E_{\rm tail}<1.157\times10^{-10},\quad
E_4<1.3\times10^{-10}.
\]
Here both endpoint saddle parameters remain below 1.

The exact source, input, compact rational per-panel enclosure table, aggregate output, independent spot checks, and SHA-256 provenance are archived alongside this report. The table records the exact outward rational bounds used in every quadratic test; the driver reproduces the underlying interval jets. No spectral roots or residues were recomputed.

## Scope

This certificate closes \([0.07,0.114]\) by the tail-average quadratic route. The already archived direct total-curvature cover remains the certificate on \([1/256,0.07]\), and the threshold-neighborhood certificate remains the certificate on \([0.114,t_\star)\).
