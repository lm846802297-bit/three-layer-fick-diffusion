# Robin remaining-interval exact quadratic acceptance

## Result

The rational-panel computation covers the target interval
\[
t\in\left[\frac{1}{256},\frac{57}{500}\right].
\]
The X-component lower bound and the T-hazard monotonicity bound pass on all 1282 panels. The exact quadratic test passes on 24 panels and fails on 1258 panels.

The new certified interval is
\[
\boxed{\mathcal R(t)<0,\qquad
t\in[0.11039578486594363,0.114].}
\]
Combining it with the accepted threshold-neighborhood result gives
\[
\boxed{\mathcal R(t)<0,\qquad
t\in(0,1/256]\cup[0.11039578486594363,t_\star).}
\]
The interval still requiring a stronger comparison is
\[
\boxed{1/256<t<0.11039578486594363.}
\]

## 1. Panel bounds

The panel coordinate is \(u_T\), with \(t=1/(16u_T^2)\). The rational partition has 1282 panels over
\[
u_T\in[740436/10^6,4].
\]
The first raw panel extends only \(2.9930126\times10^{-8}\) above 0.114; its acceptance interval is clipped at the exact endpoint \(57/500\). The interval bounds remain valid on this clipped subset.

The outward rational bounds are
\[
\boxed{B_j\ge\frac{50308379}{500000}=100.616758>0,}
\]
\[
\boxed{h_T''(t)\ge\frac{391862353}{500000}=783.724706>0.}
\]
The global upper bounds are
\[
H_j\le\frac{63840241382847}{40000},\qquad
M_j\le\frac{258028515831}{125000}.
\]
The common lower tail bound is
\[
m_j=\frac{686}{25}=27.44.
\]

Since \(A_T=-h_T'\), the second inequality gives
\[
A_T'(t)=-h_T''(t)<0
\quad\text{on }[1/256,0.114].
\]
Combining this monotonicity with the accepted threshold bounds
\(27.44<A_T<56.61\) on \([0.114,t_\star]\) yields
\[
m_j=\frac{686}{25},\qquad
M_j=\max\{\overline{A_T(a_j)},56.61\}.
\]

## 2. Exact quadratic test

The offset is
\[
\delta=t_\star-t.
\]
For \(J_j=[a_j,b_j]\), the allowed interval is
\[
\delta\in[t_{\star,-}-b_j,\ t_{\star,+}-a_j],
\]
with
\[
t_\star\in[0.115214306249,0.115214326249].
\]

Using exact rational arithmetic, each convex quadratic
\[
P_j(\delta)=B_j\delta^2-\frac{H_j}{m_j}\delta
+\left(\frac{m_j}{M_j}\right)^2
\]
was minimized on its allowed interval.

| Result | Panels |
|---|---:|
| Passed | 24 |
| Failed | 1258 |
| Total | 1282 |

The passed panels are contiguous and cover
\[
[0.11039578486594363,0.114].
\]
The smallest positive panel minimum is
\(P_{23,\min}=0.009488651623928548\).
The first failed panel is panel 24, with
\(P_{24,\min}=-1.5630295784998034\times10^{-5}\).

Every quadratic minimum occurs at the right endpoint of its allowed interval. The smallest ratio of the unconstrained vertex to the allowed upper endpoint is greater than 11.6164. No panel has a negative discriminant, so the all-real-axis shortcut does not apply.

The 1258 failed panels are inconclusive for this sufficient criterion; they do not establish a sign change of \(\mathcal R\).

## 3. Independent algebraic check

A separate direct-cumulant implementation was evaluated at 27 panel midpoints. It checked
\[
-R_X=\frac{h_X''}{h_X+\beta}
-\left(\frac{h_X'}{h_X+\beta}\right)^2
\]
against the rational \(B_j\) lower bounds, and
\(h_T''=\kappa_3/t^3\) against the rational monotonicity lower bounds. All 27 checks passed.

## 4. Reproducibility

The calculation used the existing CDF moment support, 257 quadrature nodes, moment error radius \(1.3\times10^{-10}\), and validity domain \(u\le4\). Runtime environment: Python 3.13.5, mpmath 1.3.0, mpmath interval arithmetic at 60 digits, five CPU workers, no GPU. Rational rounding is outward; the quadratic minimization uses exact Fraction arithmetic.

The accompanying run package contains the input, output, provenance, source scripts, raw interval table, rational panel table, exact quadratic table, independent point checks, and SHA-256 manifest.
