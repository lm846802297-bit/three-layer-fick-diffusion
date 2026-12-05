# Local hazard-envelope comparison for the remaining curvature interval

## 1. Remaining target

The already recorded coverage is
\[
\mathcal R(t)<0\quad\text{on}\quad
(0,1/256]\cup[0.114,t_\star).
\]
The remaining compact interval is
\[
I_{\rm rem}=[1/256,0.114].
\]
The X-component satisfies \(R_X(t)<0\) analytically for \(t\ge0.0231\). The threshold-neighborhood certificate supplies a continuous T-hazard enclosure on \([0.114,t_\star]\).

## 2. Exact hazard representation

Set
\[
g_T(t)=h_T(t)-\alpha,\qquad A_T(t)=-h_T'(t)>0,
\qquad \delta=t_\star-t.
\]
Then
\[
g_T(t)=\int_t^{t_\star}A_T(s)\,ds
\]
and
\[
R_T(t)=\frac{h_T''(t)}{g_T(t)}
-\frac{A_T(t)^2}{g_T(t)^2}.
\]

Suppose, on a tail segment \([t,t_\star]\), we have certified bounds
\[
0<m\le A_T(s)\le M,\qquad h_T''(t)\le H,
\]
where \(H\ge0\). The endpoint identity gives
\[
m\delta\le g_T(t)\le M\delta.
\]
Consequently,
\[
\boxed{
R_T(t)\le\frac{H}{m\delta}
-\frac{(m/M)^2}{\delta^2}.
}
\]
This is the threshold estimate already used near \(t_\star\).

## 3. Stronger comparison using the X-component margin

On the remaining interval define
\[
B_X(t)=-R_X(t)>0.
\]
If a panel \(J=[a,b]\) has a certified lower bound
\[
B_X(t)\ge B_J>0\qquad(t\in J),
\]
and the T-hazard bounds on the full tail \([a,t_\star]\) are
\[
A_{\min,J}\le A_T\le A_{\max,J},\qquad h_T''\le H_J,
\]
then for \(t\in J\), with \(\delta=t_\star-t\),
\[
\mathcal R(t)
\le
\frac{H_J}{A_{\min,J}\delta}
-\frac{(A_{\min,J}/A_{\max,J})^2}{\delta^2}
-B_J.
\]
Thus a sufficient condition for the panel is
\[
\boxed{
B_J\delta^2
-\frac{H_J}{A_{\min,J}}\delta
+\left(\frac{A_{\min,J}}{A_{\max,J}}\right)^2>0
}
\]
for every \(\delta\in[t_\star-b,t_\star-a]\).

This is strictly more flexible than requiring \(R_T<0\). The negative X curvature is used quantitatively, not only by sign.

## 4. Panelwise certification strategy

Partition \([1/256,0.114]\) into rational panels \(J_j=[a_j,b_j]\). For each panel:

1. Certify \(B_X=-R_X\ge B_j>0\) on \(J_j\), using the analytic X score identity and a centered interval enclosure of its derivative.
2. Certify \(A_T\in[m_j,M_j]\) and \(h_T''\le H_j\) on the tail \([a_j,t_\star]\). A nested tail partition or monotonicity lemma can reduce repeated work.
3. Evaluate the quadratic
   \[
   P_j(\delta)=B_j\delta^2-(H_j/m_j)\delta+(m_j/M_j)^2
   \]
   over \([t_\star-b_j,t_\star-a_j]\) with rational interval arithmetic.
4. Accept the panel only if \(\inf P_j>0\). Otherwise bisect the panel or sharpen the relevant component bound.

The root bracket is retained as
\[
0.115214306249<t_\star<0.115214326249.
\]
For outward safety, use \(t_{\star,\rm lo}\) and \(t_{\star,\rm hi}\) separately when constructing the \(\delta\)-interval; do not replace the root by its midpoint.

## 5. Why this is the preferred next route

The previous direct natural interval evaluation of \(R_T+R_X\) suffered severe dependency inflation. This decomposition isolates the two sources of curvature and replaces the cancellation-sensitive quotient by:

- a one-sided T-hazard envelope;
- a positive X-curvature margin;
- a scalar quadratic positivity check.

The method reuses the existing spectral enclosures, the X score theorem, and the CDF moment engine. It does not require new spectral root calculations.

## 6. Fixed acceptance criterion

The remaining interval is closed only when every rational panel has
\[
\inf_{\delta\in[t_{\star,\rm lo}-b_j,\,
t_{\star,\rm hi}-a_j]}P_j(\delta)>0
\]
with saved per-panel input, output, and source hashes.

No numerical panel bounds are asserted in this note. It records an exact sufficient criterion and the execution protocol; the continuous cover remains pending.
