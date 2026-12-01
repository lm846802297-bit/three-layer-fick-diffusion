# Tangential curvature zeros: exact parameter derivative and local sign

## 1. Tangency geometry

Let
\[
C_\theta(t)=-(\log f_\theta(t))''.
\]
A possible birth or death of a pair of curvature zeros occurs at a tangency
\[
C_\theta(t_*)=0,\qquad \partial_t C_\theta(t_*)=0.
\tag{1.1}
\]
For a nondegenerate local maximum touching zero,
\[
\partial_t^2 C_\theta(t_*)<0.
\tag{1.2}
\]
The exact nonlocal interpolation equation is
\[
\partial_\theta C_\theta(t)
=\int_0^t
\frac{f_\theta(t-x)}{f_\theta(t)}\Pi_Z(x)
\left[
C_\theta(t-x)-C_\theta(t)
-\left(\int_{t-x}^tC_\theta(v)dv\right)^2
\right]dx.
\tag{1.3}
\]

## 2. Exact zero identity valid at any zero

At any \(t_*\) satisfying \(C_\theta(t_*)=0\), define
\[
A(x)=q_\theta(t_*-x)-q_\theta(t_*),
\qquad
W(x)=\frac{f_\theta(t_*-x)}{f_\theta(t_*)}\Pi_Z(x).
\]
Then
\[
A'(x)=C_\theta(t_*-x)
\]
and (1.3) gives
\[
\partial_\theta C_\theta(t_*)
=\int_0^{t_*}W(x)[A'(x)-A(x)^2]dx.
\]
Since
\[
\frac{W'(x)}{W(x)}
=-q_\theta(t_*-x)-M_\Pi(x),
\]
integration by parts (the endpoint terms vanish by the Lévy \(x^{-3/2}\) singularity paired with \(A(0)=0\), and the Robin optical suppression at \(x=t_*\)) yields
\[
\boxed{
\partial_\theta C_\theta(t_*)
=\int_0^{t_*}W(x)A(x)
[q_\theta(t_*)+M_\Pi(x)]dx.
}
\tag{2.1}
\]

The Lévy spectral mixture gives
\[
M_\Pi'(x)=-V_\Pi(x),\qquad
V_\Pi(x)=\operatorname{Var}_{\nu_x}(U)>0.
\]
Consequently, with
\[
I(r)=\int_0^rW(x)A(x)dx,
\]
Fubini gives the exact identity
\[
\boxed{
\partial_\theta C_\theta(t_*)
=I(t_*)[q_\theta(t_*)+M_\Pi(t_*)]
+\int_0^{t_*}I(r)V_\Pi(r)dr.
}
\tag{2.2}
\]
No sign assumption on \(A\) or \(I\) is required for (2.2).

## 3. Local expansion at a tangential zero

At a tangency (1.1), Taylor expansion gives
\[
C_\theta(t_*-s)
=\frac12 C_\theta''(t_*)s^2+O(s^3).
\]
Therefore
\[
\begin{aligned}
A(x)
&=\int_{t_*-x}^{t_*}C_\theta(v)dv\\
&=\frac16 C_\theta''(t_*)x^3+O(x^4).
\end{aligned}
\tag{3.1}
\]
The Robin Lévy density has
\[
\Pi_Z(x)=\frac{\delta}{2\sqrt\pi}x^{-3/2}[1+O(x^{1/2})].
\]
Also \(f_\theta(t_*-x)/f_\theta(t_*)=1+O(x)\). Hence
\[
W(x)A(x)
=\frac{\delta C_\theta''(t_*)}{12\sqrt\pi}
x^{3/2}+O(x^2).
\]
Integrating,
\[
\boxed{
I(r)=\frac{\delta C_\theta''(t_*)}{30\sqrt\pi}
r^{5/2}+O(r^3).
}
\tag{3.2}
\]
For a nondegenerate local maximum, \(C_\theta''(t_*)<0\), so
\[
I(r)<0
\]
for all sufficiently small positive \(r\).

The Lévy spectral variance satisfies
\[
V_\Pi(r)=\frac{3}{2r^2}+O(r^{-3/2}),
\qquad r\downarrow0.
\]
Thus
\[
\boxed{
I(r)V_\Pi(r)
=\frac{\delta C_\theta''(t_*)}{20\sqrt\pi}
r^{1/2}+O(r),
}
\tag{3.3}
\]
which is negative near zero for a local maximum. The local variance correction therefore has the opposite sign from the simple positive-to-negative crossing case, where \(C_\theta'(z)<0\).

This is a genuine obstruction to extending the simple-zero motion argument unchanged to a tangency.

## 4. Why the local sign does not settle pair creation

At a candidate pair-birth point beyond the first curvature switch, the history interval \((0,t_*)\) generally contains both:
- the earlier positive-curvature region;
- the negative-curvature interval immediately preceding the tangency.

Accordingly \(A(x)\), and hence \(I(r)\), need not retain the local negative sign from (3.1)–(3.2) over the full interval. The exact parameter derivative (2.2) contains both the endpoint term and the signed variance correction.

Therefore the local expansion proves
\[
I(r)V_\Pi(r)<0
\quad\text{for sufficiently small }r
\]
at a nondegenerate local-maximum tangency, but does not prove
\(\partial_\theta C_\theta(t_*)<0\) globally. The earlier positive-curvature history can contribute with the opposite sign.

A valid no-pair-creation theorem requires a global history estimate, not just the local Taylor coefficient.

## 5. A precise sufficient criterion excluding a local-maximum tangency

At a tangency \(t_*\), the sign condition
\[
\boxed{
I(t_*)[q_\theta(t_*)+M_\Pi(t_*)]
+\int_0^{t_*}I(r)V_\Pi(r)dr<0
}
\tag{5.1}
\]
implies \(\partial_\theta C_\theta(t_*)<0\).

For a local maximum touching zero as \(\theta\) increases, a pair of zeros can be created only if the maximum moves upward through zero; the strict inequality (5.1) rules out that mechanism.

A directly checkable stronger condition is obtained by splitting at any \(r_0\in(0,t_*)\):
\[
\begin{aligned}
&I(t_*)[q_\theta(t_*)+M_\Pi(t_*)]
+\int_0^{r_0}I(r)V_\Pi(r)dr\\
&\qquad+
\int_{r_0}^{t_*}I(r)V_\Pi(r)dr<0.
\end{aligned}
\tag{5.2}
\]
The first short-time contribution has the known negative asymptotic (3.3). The remaining two terms must be bounded using the actual signed history \(I(r)\). No sign is assigned to them without a separate estimate.

For a nondegenerate tangency, the local normal form is
\[
C_{\theta+\varepsilon}(t_*+\tau)
=
\partial_\theta C_\theta(t_*)\varepsilon
+\frac12 C_\theta''(t_*)\tau^2
+o(|\varepsilon|+\tau^2).
\]
Since \(C_\theta''(t_*)<0\), a positive \(\partial_\theta C_\theta(t_*)\) creates two zeros for \(\varepsilon>0\), whereas a negative value removes the local positive excursion. This fixes the required sign orientation.

## 6. Degenerate tangencies

If
\[
C_\theta(t_*)=C_\theta'(t_*)=C_\theta''(t_*)=0,
\]
the cubic and higher terms determine the local sign of \(A(x)\). Formula (2.2) remains valid, but the leading power in \(I(r)\) changes. Such higher-order contacts require a separate multiplicity analysis; they are not covered by the nondegenerate criterion (5.1).

## 7. Status and next task

Established:
- the exact parameter derivative identity at any curvature zero, including a tangency;
- the exact variance-decomposed form (2.2);
- the local expansion (3.2) at a nondegenerate tangency;
- the negative local sign of the variance-correction integrand at a local maximum;
- the normal-form sign required to exclude pair creation.

Not established:
- the global sign of (2.2) at a tangency;
- exclusion of nondegenerate or higher-order zero-pair creation for all \(0<\theta\le1\);
- global uniqueness of the curvature zero and the final Green–Stein area inequality.

The next mathematically meaningful step is to bound the signed history \(I(r)\) on the full interval by splitting it at the first curvature switch and at the unique earlier solution of \(q_\theta(s)=q_\theta(t_*)\), when that solution exists. This directly targets the only unresolved sign mechanism in (2.2).

No spectral roots were recomputed and no numerical scan was performed.
