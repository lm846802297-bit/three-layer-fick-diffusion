# Exact rational acceptance test for the remaining curvature panels

## 1. Panelwise bound

For a rational time panel \(J=[a,b]\subset[1/256,0.114]\), suppose certified bounds on the full tail \([a,t_{\star,\mathrm{hi}}]\) are
\[
0<m\le A_T(s)\le M,\qquad h_T''(s)\le H,
\]
and a local X-curvature bound is
\[
B_X(t)=-R_X(t)\ge B>0\quad(t\in J).
\]
With \(\delta=t_\star-t\), the endpoint identity gives
\[
\mathcal R(t)\le
\frac{H}{m\delta}
-\frac{(m/M)^2}{\delta^2}
-B.
\]
It is sufficient that
\[
P(\delta):=B\delta^2-\frac Hm\delta+\left(\frac mM\right)^2>0.
\]

## 2. Exact minimization: no sampling required

Assume \(B>0\), \(m>0\), \(M>0\), and \(H\ge0\). Then \(P\) is convex and its unique global minimizer is
\[
\delta_0=\frac{H}{2mB}.
\]
For an outward root bracket
\[
t_{\star,\mathrm{lo}}<t_\star<t_{\star,\mathrm{hi}},
\]
the full possible \(\delta\)-interval for \(t\in[a,b]\) is enclosed by
\[
D_J=[t_{\star,\mathrm{lo}}-b,\ t_{\star,\mathrm{hi}}-a].
\]
If \(D_J=[d_-,d_+]\), its exact minimum is
\[
\boxed{
\min_{\delta\in D_J}P(\delta)=
\begin{cases}
P(d_-),&\delta_0<d_-,\\
P(\delta_0),&d_-\le\delta_0\le d_+,\\
P(d_+),&\delta_0>d_+.
\end{cases}}
\]
All inputs can be chosen rational outward bounds. Thus the final panel acceptance is an exact rational comparison, not a grid scan and not a floating-point minimization.

## 3. A useful global shortcut

The discriminant is
\[
\mathscr D=\left(\frac Hm\right)^2
-4B\left(\frac mM\right)^2.
\]
If
\[
\boxed{\mathscr D<0,}
\]
then \(P(\delta)>0\) for every real \(\delta\), and the panel passes without using the root bracket. If \(\mathscr D\ge0\), use the clipped-vertex formula in Section 2 on the exact root-bracket interval.

## 4. Directed rounding protocol

Store \(B,m,M,H,t_{\star,\mathrm{lo}},t_{\star,\mathrm{hi}},a,b\) as rational numbers. Choose:
- \(B\) rounded downward;
- \(m\) rounded downward;
- \(M\) rounded upward;
- \(H\) rounded upward;
- \(t_{\star,\mathrm{lo}}\) rounded downward;
- \(t_{\star,\mathrm{hi}}\) rounded upward.

These directions make \(P\) a lower certificate for the true comparison. Evaluate the clipped vertex and \(P_{\min}\) using exact rational arithmetic. Accept only if \(P_{\min}>0\).

## 5. Tail-bound bookkeeping

For each panel \(J_j=[a_j,b_j]\), the T-hazard bounds must cover the entire tail \([a_j,t_{\star,\mathrm{hi}}]\), not merely the local panel. This is essential because
\[
g_T(t)=\int_t^{t_\star}A_T(s)\,ds.
\]
A practical implementation uses nested tail partitions: compute outward enclosures for \(A_T\) and \(h_T''\) once on a fine global partition, then aggregate the appropriate suffix of boxes for each \(a_j\). This avoids repeating the same CDF moment evaluations for overlapping tails.

The X bound \(B_j\), by contrast, is local to \(J_j\).

## 6. Fixed acceptance criteria

The remaining interval is closed only if every panel has:
1. \(B_j>0\);
2. \(m_j>0\), \(M_j\ge m_j\), \(H_j\ge0\);
3. a tail enclosure valid on \([a_j,t_{\star,\mathrm{hi}}]\);
4. an exact rational result \(P_{j,\min}>0\);
5. saved input, output, source SHA-256, environment and native run record.

This note derives the exact scalar acceptance test. It contains no numerical panel certificate and makes no claim that the remaining interval has passed.
