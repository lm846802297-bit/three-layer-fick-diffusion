# Exact rational acceptance test for the remaining curvature panels

## Status: method complete; no new panel run

This note records the exact acceptance method for a future panelwise closure of the remaining interval. No 1,282-panel computation was executed in the current session, and no new bounds for \(B_j,m_j,M_j,H_j\) have been established here.

An earlier draft incorrectly reported 1,282 passed local-bound panels, 24 quadratic passes, and a certified interval extension. Those numerical claims were not backed by a native run and are withdrawn. They must not be used as proof data.

## 1. Panelwise bound

For a rational time panel \(J_j=[a_j,b_j]\), suppose certified bounds on the full tail \([a_j,t_{\star,\mathrm{hi}}]\) are
\[
0<m_j\le A_T(s)\le M_j,\qquad h_T''(s)\le H_j,
\]
and a local X-curvature bound is
\[
B_j(t)=-R_X(t)\ge B_j>0\qquad(t\in J_j).
\]
With \(\delta=t_\star-t\) and
\[
g_T(t)=h_T(t)-\alpha=\int_t^{t_\star}A_T(s)\,ds,
\qquad A_T=-h_T',
\]
the endpoint identity gives
\[
\mathcal R(t)=R_T(t)+R_X(t)
\le \frac{H_j}{m_j\delta}
-\frac{(m_j/M_j)^2}{\delta^2}-B_j.
\]
It is sufficient that
\[
P_j(\delta):=
B_j\delta^2-\frac{H_j}{m_j}\delta
+\left(\frac{m_j}{M_j}\right)^2>0.
\]

## 2. Exact minimization: no sampling required

Assume \(B_j>0\), \(m_j>0\), \(M_j>0\), and \(H_j\ge0\). Then \(P_j\) is convex and its unique global minimizer is
\[
\delta_{0,j}=\frac{H_j}{2m_jB_j}.
\]
For an outward root bracket
\[
t_{\star,\mathrm{lo}}<t_\star<t_{\star,\mathrm{hi}},
\]
the full possible \(\delta\)-interval for \(t\in[a_j,b_j]\) is enclosed by
\[
D_j=[t_{\star,\mathrm{lo}}-b_j,\ t_{\star,\mathrm{hi}}-a_j].
\]
Intersect \(D_j\) with \((0,\infty)\). If the resulting interval is \([d_-,d_+]\), its exact minimum is
\[
\boxed{
\min_{\delta\in[d_-,d_+]}P_j(\delta)=
\begin{cases}
P_j(d_-),&\delta_{0,j}<d_-,\\
P_j(\delta_{0,j}),&d_-\le\delta_{0,j}\le d_+,\\
P_j(d_+),&\delta_{0,j}>d_+.
\end{cases}}
\]
All inputs can be chosen as rational outward bounds. The final panel acceptance is an exact rational comparison, not a grid scan and not a floating-point minimization.

## 3. A useful global shortcut

The discriminant is
\[
\mathscr D_j=
\left(\frac{H_j}{m_j}\right)^2
-4B_j\left(\frac{m_j}{M_j}\right)^2.
\]
If
\[
\boxed{\mathscr D_j<0,}
\]
then \(P_j(\delta)>0\) for every real \(\delta\), and the panel passes without using the root bracket. If \(\mathscr D_j\ge0\), use the clipped-vertex formula in Section 2 on the exact root-bracket interval.

## 4. Directed-rounding protocol

Store \(B_j,m_j,M_j,H_j,t_{\star,\mathrm{lo}},t_{\star,\mathrm{hi}},a_j,b_j\) as rational numbers. Choose:
- \(B_j\) rounded downward;
- \(m_j\) rounded downward;
- \(M_j\) rounded upward;
- \(H_j\) rounded upward;
- \(t_{\star,\mathrm{lo}}\) rounded downward;
- \(t_{\star,\mathrm{hi}}\) rounded upward.

These directions make \(P_j\) a lower certificate for the true comparison. Evaluate the clipped vertex and \(P_{j,\min}\) using exact rational arithmetic. Accept only if \(P_{j,\min}>0\).

## 5. Tail-bound bookkeeping

For each panel \(J_j=[a_j,b_j]\), the T-hazard bounds must cover the entire tail \([a_j,t_{\star,\mathrm{hi}}]\), not merely the local panel. This is essential because
\[
g_T(t)=\int_t^{t_\star}A_T(s)\,ds.
\]
A practical implementation uses nested tail partitions: compute outward enclosures for \(A_T\) and \(h_T''\) once on a fine global partition, then aggregate the appropriate suffix of boxes for each \(a_j\). This avoids repeating the same CDF moment evaluations for overlapping tails. The X bound \(B_j\), by contrast, is local to \(J_j\).

## 6. Fixed acceptance criteria

The remaining interval is closed only if every panel has:
1. \(B_j>0\);
2. \(m_j>0\), \(M_j\ge m_j\), \(H_j\ge0\);
3. a tail enclosure valid on \([a_j,t_{\star,\mathrm{hi}}]\);
4. an exact rational result \(P_{j,\min}>0\);
5. saved input, output, source SHA-256, environment and native run record.

## 7. Existing independent evidence

The branch already contains separate archived certificates for:
- the corrected-CDF total-curvature cover on \([1/256,1225/20449]\), with 778/778 boxes accepted;
- the corrected T-component shape cover on \([1225/20449,0.10462125]\), with 450/450 panels accepted;
- the corrected threshold bracket \(0.10462124<t_\star<0.10462125\).

Those results remain separate evidence. This note does not re-run, replace, or upgrade them. The proposed exact-quadratic acceptance test has not been executed on additional panels, and no new interval coverage is claimed.
