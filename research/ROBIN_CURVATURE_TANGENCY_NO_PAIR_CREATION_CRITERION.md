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


## 8. The history function has at most one sign change at a first extra-pair tangency

Assume the original first switch \(z\) is already present and that a candidate nondegenerate local-maximum tangency \(t_*>z\) occurs before any other curvature zero. Then
\[
C_\theta(s)>0\quad(0<s<z),\qquad
C_\theta(s)<0\quad(z<s<t_*),
\]
with \(C_\theta(t_*)=C_\theta'(t_*)=0\). Since \(q_\theta'=-C_\theta\), the score decreases on \((0,z)\) and increases on \((z,t_*)\). Also \(q_\theta(0+)=+\infty\). Hence there is a unique \(s_0\in(0,z)\) satisfying
\[
q_\theta(s_0)=q_\theta(t_*).
\]
It follows that
\[
A(x)=q_\theta(t_*-x)-q_\theta(t_*)
\begin{cases}
<0,&0<x<t_*-s_0,\\
>0,&t_*-s_0<x<t_*.
\end{cases}
\tag{8.1}
\]
Because \(W(x)>0\), \(I'(x)=W(x)A(x)\) has exactly one sign change, from negative to positive. Since \(I(0)=0\), the history function \(I\) first strictly decreases and then strictly increases. In particular:
- \(I(x)<0\) up to and including its unique minimum;
- \(I\) has at most one zero after that minimum;
- if \(I(t_*)\le0\), then \(I(x)<0\) for every \(0<x<t_*\).

Thus the signed variance correction in (2.2) has at most one sign change in its integrand \(I(r)V_\Pi(r)\), also from negative to positive. This is a substantial reduction of the global tangency test: the positive and negative parts cannot alternate repeatedly under the stated one-switch history geometry.

If \(I(t_*)>0\), denote its unique zero by \(r_I\in(t_*-s_0,t_*)\). Then the no-pair-creation condition becomes the single balance
\[
\boxed{
\int_{r_I}^{t_*}I(r)V_\Pi(r)dr
<
-I(t_*)[q_\theta(t_*)+M_\Pi(t_*)]
+\int_0^{r_I}|I(r)|V_\Pi(r)dr.
}
\tag{8.2}
\]
The left side is the positive late-history variance contribution; the final integral is the negative early-history contribution. The inequality (8.2) is equivalent to \(\partial_\theta C_\theta(t_*)<0\).

This does not yet prove (8.2), but it removes the possibility of multiple alternating history contributions and identifies the only two competing regions.


## 9. A short sufficient criterion from the endpoint history mass

At a first extra-pair tangency, Section 8 shows that \(I(r)\) first decreases and then increases, with at most one zero. In particular,
\[
I(t_*)\le0\quad\Longrightarrow\quad I(r)<0
\quad(0<r<t_*).
\]
The Lévy logarithmic slope is decreasing:
\[
M_\Pi'(r)=-V_\Pi(r)<0,
\]
so
\[
q_\theta(t_*)+M_\Pi(r)
\ge q_\theta(t_*)+M_\Pi(t_*).
\]
If
\[
q_\theta(t_*)+M_\Pi(t_*)\ge0,
\]
then the endpoint-plus-variance identity gives
\[
\boxed{
\partial_\theta C_\theta(t_*)
=I(t_*)[q_\theta(t_*)+M_\Pi(t_*)]
+\int_0^{t_*}I(r)V_\Pi(r)dr<0.
}
\tag{9.1}
\]
The strict sign follows because \(I\) is strictly negative on a nonempty interval and \(V_\Pi>0\).

Thus the two scalar inequalities
\[
\boxed{
I(t_*)\le0,\qquad
q_\theta(t_*)\ge(\log\Pi_Z)'(t_*)
}
\tag{9.2}
\]
are sufficient to rule out a nondegenerate local-maximum pair birth at \(t_*\) as \(\theta\) increases.

The second inequality also makes \(q_\theta(t_*)+M_\Pi(r)\ge0\) for every \(r\le t_*\), because \(M_\Pi\) is decreasing.

## 10. A renewal-law expression for the endpoint history mass

The endpoint mass has the exact representation
\[
I(t_*)=\frac{t_*}{\theta}
\mathbb E_{\mathsf P_{t_*,\theta}}
\left[
\frac{q_\theta(S)-q_\theta(t_*)}{t_*-S}
\right],
\tag{10.1}
\]
where
\[
\mathsf P_{t_*,\theta}(ds)
=\frac{f_\theta(s)\Lambda_Z(t_*-s)}
{(\Lambda_Z*f_\theta)(t_*)}\,ds.
\]
At a first extra-pair tangency, the divided difference in (10.1) is negative for \(s>s_0\) and positive for \(s<s_0\), where \(s_0\) is the unique solution of \(q_\theta(s_0)=q_\theta(t_*)\). Therefore
\[
I(t_*)\le0
\]
is exactly a lower-tail versus upper-tail balance under a single explicit probability measure:
\[
\boxed{
\mathbb E_{\mathsf P_{t_*,\theta}}
\left[
\frac{q_\theta(S)-q_\theta(t_*)}{t_*-S}
\right]\le0.
}
\tag{10.2}
\]
This is preferable to estimating the singular integral \(W A\) directly. The renewal density is normalized by the exact identity
\[
(\Lambda_Z*f_\theta)(t_*)=\frac{t_*f_\theta(t_*)}{\theta}.
\]

The shape information alone does not fix the sign of (10.2): the positive part is concentrated at earlier \(S\), while the negative part is concentrated near \(t_*\). A proof needs a quantitative comparison of their renewal probabilities and divided-difference magnitudes.

## 11. Status and reduced tangency target

The no-pair-creation problem has now been reduced to the following two scalar tests at a candidate first tangency:
1. the endpoint score gap \(q_\theta(t_*)+M_\Pi(t_*)\ge0\);
2. the renewal divided-difference mean in (10.2) is nonpositive.

If both hold, (9.1) excludes pair birth. If either fails, the full two-region balance (8.2) remains the appropriate criterion.

No uniform-in-\(\theta\) proof of these two tests is claimed here.


## 12. Identification of the endpoint history mass with the parameter derivative of the score

The endpoint history mass is not an independent auxiliary quantity. From the exact Lévy-generator score identity,
\[
\partial_\theta q_\theta(t)
=\frac1{f_\theta(t)}
\int_0^t f_\theta(t-x)
[q_\theta(t-x)-q_\theta(t)]\Pi_Z(x)\,dx,
\]
we have, at any curvature zero \(t_*\),
\[
\boxed{
I(t_*)=\partial_\theta q_\theta(t_*).
}
\tag{12.1}
\]
More generally,
\[
I(r)=\frac1{f_\theta(t_*)}
\int_0^r f_\theta(t_*-x)
[q_\theta(t_*-x)-q_\theta(t_*)]\Pi_Z(x)\,dx
\]
is the truncated parameter response of the score at \(t_*\).

Thus the simple sufficient condition (9.2) has a direct interpretation:
\[
\boxed{
\partial_\theta q_\theta(t_*)\le0,\qquad
q_\theta(t_*)\ge(\log\Pi_Z)'(t_*).
}
\tag{12.2}
\]
If the score at a candidate tangency decreases with the interpolation parameter, while remaining above the Lévy-density score, then the curvature at that tangency moves strictly downward and the local pair-birth mechanism is excluded.

At the tangency itself,
\[
q_\theta'(t_*)=q_\theta''(t_*)=0,\qquad q_\theta'''(t_*)=-C_\theta''(t_*)>0
\]
for a nondegenerate local maximum of \(C_\theta\). Hence the score is increasing on both sides sufficiently close to \(t_*\), with a cubic stationary inflection. This local geometry is consistent with the one-crossing history shape in Section 8.

Equation (12.1) suggests a more direct route to (9.2): study the sign of the parameter derivative of the score at a candidate tangency, rather than estimating the entire history function. The exact generator formula remains
\[
\partial_\theta q_\theta(t_*)
=\frac1{f_\theta(t_*)}\int_0^{t_*}
f_\theta(t_*-x)[q_\theta(t_*-x)-q_\theta(t_*)]\Pi_Z(x)\,dx.
\]
Its integrand has the same single sign change described in Section 8. A proof of nonpositivity is therefore a one-crossing weighted-mean problem, not a general oscillatory integral problem.


## 13. Spectral transform of the parameter-score response at a tangency

The identity \(I(t_*)=\partial_\theta q_\theta(t_*)\) admits a useful spectral representation. Since
\[
\Pi_Z(x)=\int_{\rho_2}^\infty e^{-ux}m(u)du,
\qquad
m(u)=\sum_{j\ge2}\mathbf1_{[\rho_j,\sigma_j)}(u),
\]
Tonelli/Fubini, first with finite spectral truncations, gives
\[
\boxed{
\partial_\theta q_\theta(t_*)
=\frac1{f_\theta(t_*)}
\int_{\rho_2}^\infty m(u)J_{t_*,\theta}(u)du,
}
\tag{13.1}
\]
where
\[
J_{t_*,\theta}(u)
=\int_0^{t_*}f_\theta(s)
[q_\theta(s)-q_\theta(t_*)]e^{-u(t_*-s)}ds.
\tag{13.2}
\]
Equivalently,
\[
\partial_\theta q_\theta(t_*)
=\frac1{f_\theta(t_*)}
\sum_{j\ge2}\int_{\rho_j}^{\sigma_j}J_{t_*,\theta}(u)du.
\tag{13.3}
\]
The integral is absolutely convergent. At a nondegenerate tangency, the high-frequency decay derived below is \(u^{-4}\), while \(m(u)=O(\sqrt u)\).

## 14. The tangency improves the spectral tail from \(u^{-2}\) to \(u^{-4}\)

At a nondegenerate local-maximum tangency,
\[
q_\theta'(t_*)=q_\theta''(t_*)=0,\qquad
q_\theta'''(t_*)=-C_\theta''(t_*)>0.
\]
Set \(x=t_*-s\) and
\[
h(x)=f_\theta(t_*-x)
[q_\theta(t_*-x)-q_\theta(t_*)].
\]
Taylor expansion at \(x=0\) gives
\[
h(x)=-\frac{f_\theta(t_*)q_\theta'''(t_*)}{6}x^3+O(x^4).
\]
Watson's lemma for the Laplace integral (13.2) therefore yields
\[
\boxed{
J_{t_*,\theta}(u)
=-\frac{f_\theta(t_*)q_\theta'''(t_*)}{u^4}
+O(u^{-5}),\qquad u\to\infty.
}
\tag{14.1}
\]
In particular, \(J(u)<0\) for all sufficiently large \(u\). The cubic stationary-inflection geometry of the score removes the \(u^{-2}\) and \(u^{-3}\) terms that occur at a generic endpoint.

At zero frequency,
\[
\begin{aligned}
J(0)
&=\int_0^{t_*}f_\theta(s)[q_\theta(s)-q_\theta(t_*)]ds\\
&=f_\theta(t_*)-q_\theta(t_*)F_\theta(t_*),
\end{aligned}
\]
where \(f_\theta(0+)=0\). Thus \(J(0)>0\) whenever
\[
q_\theta(t_*)<h_\theta(t_*):=\frac{f_\theta(t_*)}{F_\theta(t_*)}.
\tag{14.2}
\]
In particular, the sufficient condition \(q_\theta(t_*)<0\) guarantees \(J(0)>0\).

## 15. One spectral-frequency crossing at a first tangency

Assume the first-extra-pair geometry of Section 8, so
\[
q_\theta(s)-q_\theta(t_*)
\begin{cases}
>0,&0<s<s_0,\\
<0,&s_0<s<t_*,
\end{cases}
\]
for a unique \(s_0\in(0,z)\), and assume (14.2). In the variable \(x=t_*-s\), the positive part of \(h(x)\) is supported in \(x>x_*=t_*-s_0\), while its negative part is supported in \(x<x_*\).

Write
\[
J(u)=P(u)-N(u),
\]
where \(P,N>0\) are the Laplace transforms of the positive and absolute-negative parts, respectively. Their logarithmic derivatives satisfy
\[
\frac{d}{du}\log\frac{N(u)}{P(u)}
=\mathbb E_{P,u}x-\mathbb E_{N,u}x>0,
\]
because the support of \(N\) lies below \(x_*\) and that of \(P\) lies above \(x_*\). Since \(J(0)>0\), we have \(N(0)/P(0)<1\); by (14.1), \(N(u)/P(u)\to\infty\). Therefore there is exactly one \(u_*>0\) such that
\[
\boxed{
J(u)>0\ (u<u_*),\qquad J(u)<0\ (u>u_*).
}
\tag{15.1}
\]

The sign of the parameter response is consequently the competition between the Robin spectral intervals below and above \(u_*\):
\[
\boxed{
I(t_*)=
\frac1{f_\theta(t_*)}
\left[
\sum_{\sigma_j\le u_*}\int_{\rho_j}^{\sigma_j}J(u)du
+\sum_{\rho_j\ge u_*}\int_{\rho_j}^{\sigma_j}J(u)du
+\text{one possible straddling interval}
\right].
}
\tag{15.2}
\]
The first sum is positive and the second is negative. The overlap count \(m(u)\) is oscillatory, so the one-crossing property of \(J\) alone does not determine the sign of \(I(t_*)\).

## 16. A rigorous tail-control strategy

Equation (14.1) gives a concrete route to controlling the negative high-frequency contribution. If a uniform remainder estimate establishes
\[
J(u)\le-\frac{c_*}{u^4},\qquad u\ge U_*,
\]
and the Robin Weyl lower bound gives
\[
m(u)\ge a_-\sqrt u,\qquad u\ge U_0,
\]
then
\[
\boxed{
\int_{\max(U_*,U_0)}^\infty m(u)J(u)du
\le-\frac{2a_-c_*}{5}
\max(U_*,U_0)^{-5/2}.
}
\tag{16.1}
\]
The positive contribution below \(u_*\) is finite and can be bounded using the exact first spectral intervals and the low-frequency representation of \(J\). Comparing these two certified pieces would determine the sign of \(I(t_*)\) without assuming monotonicity of \(m(u)\).

This is the remaining quantitative task. No sign for the full spectral sum is inferred from the asymptotic tail alone.


## 17. Exact mode-by-mode representation without a frequency-grid split

The spectral response (13.3) can be integrated over each Robin interval before any sign estimate. Since
\[
J(u)=\int_0^{t_*}h(x)e^{-ux}dx,\qquad
h(x)=f_\theta(t_*-x)[q_\theta(t_*-x)-q_\theta(t_*)],
\]
Tonelli's theorem on finite truncations gives
\[
\begin{aligned}
\int_{\rho_j}^{\sigma_j}J(u)du
&=\int_0^{t_*}h(x)
\left[\int_{\rho_j}^{\sigma_j}e^{-ux}du\right]dx\\
&=\boxed{
\int_0^{t_*}h(x)
\frac{e^{-\rho_jx}-e^{-\sigma_jx}}{x}\,dx.
}
\end{aligned}
\tag{17.1}
\]
Therefore
\[
\boxed{
I(t_*)=\frac1{f_\theta(t_*)}
\sum_{j\ge2}
\int_0^{t_*}h(x)
\frac{e^{-\rho_jx}-e^{-\sigma_jx}}{x}\,dx.
}
\tag{17.2}
\]
This is exactly the original Lévy-generator response, now resolved into positive mode kernels. It is useful because each mode kernel
\[
\Pi_j(x)=\frac{e^{-\rho_jx}-e^{-\sigma_jx}}x
\]
is positive and completely monotone. The sign of its convolution with the one-sign-change function \(h\), however, is not fixed by positivity of the kernel alone.

The representation also shows why the single crossing of \(J(u)\) is insufficient: each interval contribution is the integral of \(J\) over a different spectral band, and the Robin bands can straddle the unique frequency \(u_*\). No rearrangement of the terms is valid unless the relative band locations and the shape of \(J\) are quantitatively controlled.

## 18. A necessary check on any proposed sign proof

At a nondegenerate tangency with \(q_\theta(t_*)<0\), the spectral transform has
\[
J(0)=f_\theta(t_*)-q_\theta(t_*)F_\theta(t_*)>0,
\]
and
\[
J(u)=-f_\theta(t_*)q_\theta'''(t_*)u^{-4}+O(u^{-5})<0
\]
for large \(u\). Hence \(J\) changes sign at least once. The first-extra-pair geometry proves it changes exactly once.

Consequently, a proof of \(I(t_*)\le0\) must show that the negative high-frequency spectral-band mass outweighs the positive low-frequency band mass:
\[
\boxed{
\sum_{\sigma_j\le u_*}\int_{\rho_j}^{\sigma_j}J(u)du
+
\sum_{\rho_j\ge u_*}\int_{\rho_j}^{\sigma_j}J(u)du
+
\mathcal R_*(t_*)\le0,
}
\tag{18.1}
\]
where \(\mathcal R_*\) is the signed contribution of the (at most one) interval intersecting \(u_*\). This is an exact necessary-and-sufficient spectral balance, not yet an inequality.

The low-frequency part cannot be bounded by \(J(0)\) alone: the spectral interval widths and the decrease of \(J\) up to \(u_*\) both matter. Likewise, the \(u^{-4}\) tail gives convergence and an eventual negative sign, but not a global negative lower bound until a uniform remainder estimate is supplied.

This identifies the precise missing estimates and prevents the asymptotic tail from being mistaken for a proof of the full sign.


## 19. Quantitative low-frequency upper bound from the single-crossing geometry

Assume the first-extra-pair tangency geometry of Section 8 and let
\[
a=t_*-s_0>0,
\]
where \(q_\theta(s_0)=q_\theta(t_*)\). In the variable \(x=t_*-s\), write
\[
h(x)=f_\theta(t_*-x)[q_\theta(t_*-x)-q_\theta(t_*)].
\]
Then \(h(x)<0\) for \(0<x<a\) and \(h(x)>0\) for \(a<x<t_*\). Define
\[
N(u)=\int_0^a|h(x)|e^{-ux}dx,\qquad
P(u)=\int_a^{t_*}h(x)e^{-ux}dx,
\]
so \(J(u)=P(u)-N(u)\).

Let \(\mu_P(u)\) and \(\mu_N(u)\) be the corresponding normalized means of \(x\). Their supports imply
\[
\mu_P(u)>a>\mu_N(u).
\]
Hence
\[
\begin{aligned}
J'(u)
&=-P(u)\mu_P(u)+N(u)\mu_N(u)\\
&<-aP(u)+aN(u)\\
&=-aJ(u).
\end{aligned}
\]
Whenever \(J(u)\ge0\), this proves
\[
\boxed{
J(u)\le J(0)e^{-au}.
}
\tag{19.1}
\]
The initial value and the positive-side mass are explicit:
\[
\boxed{
J(0)=f_\theta(t_*)-q_\theta(t_*)F_\theta(t_*),
\qquad
P(0)=f_\theta(s_0)-q_\theta(t_*)F_\theta(s_0).
}
\tag{19.2}
\]
The identities follow by integrating \(f_\theta(q_\theta-q_\theta(t_*))=f_\theta'-q_\theta(t_*)f_\theta\).

Since \(J\) has exactly one positive-to-negative crossing \(u_*\), the entire positive spectral contribution obeys
\[
\begin{aligned}
\int_{\rho_2}^{u_*}m(u)J(u)du
&\le J(0)\int_{\rho_2}^{u_*}m(u)e^{-au}du\\
&\le\boxed{J(0)\Pi_Z(a).}
\end{aligned}
\tag{19.3}
\]
This is a finite explicit upper bound on all low-frequency positive bands, including any band that straddles the lower endpoint \(\rho_2\).

## 20. Quantitative high-frequency negative tail

At a nondegenerate local-maximum tangency,
\[
h(x)=-\frac{f_\theta(t_*)q_\theta'''(t_*)}{6}x^3+O(x^4),
\qquad q_\theta'''(t_*)>0.
\]
Choose \(\varepsilon\in(0,a)\) sufficiently small that
\[
h(x)\le-c_0x^3,\qquad
0<x\le\varepsilon,\qquad
c_0=\frac{f_\theta(t_*)q_\theta'''(t_*)}{12}.
\]
For every \(u\ge1/\varepsilon\),
\[
N(u)\ge c_0\int_0^{1/u}x^3e^{-ux}dx
=c_0c_3u^{-4},
\qquad
c_3=\int_0^1y^3e^{-y}dy=6-\frac{16}{e}>0.
\]
On the positive support \(x\ge a\),
\[
P(u)\le P(0)e^{-au}.
\]
Choose \(U\) so that
\[
U\ge\max\{U_0,1/\varepsilon,4/a\},
\qquad
P(0)e^{-aU}\le\frac{c_0c_3}{2U^4}.
\tag{20.1}
\]
Because \(u^4e^{-au}\) decreases for \(u\ge4/a\), the same inequality holds for all \(u\ge U\). Thus
\[
\boxed{
J(u)\le-\frac{c_0c_3}{2u^4},
\qquad u\ge U.
}
\tag{20.2}
\]
Using the lower Weyl envelope \(m(u)\ge a_-\sqrt u\) for \(u\ge U_0\),
\[
\boxed{
\int_U^\infty m(u)J(u)du
\le-\frac{a_-c_0c_3}{\,5\,}U^{-5/2}.
}
\tag{20.3}
\]

## 21. A fully explicit sufficient test for \(I(t_*)\le0\)

The intermediate spectral contribution \(u_*\le u\le U\) is nonpositive and may be discarded in an upper bound. Combining (19.3) and (20.3),
\[
\boxed{
\int_{\rho_2}^\infty m(u)J(u)du
\le
J(0)\Pi_Z(a)
-\frac{a_-f_\theta(t_*)q_\theta'''(t_*)}{60}
\left(6-\frac{16}{e}\right)U^{-5/2}.
}
\tag{21.1}
\]
Therefore the explicit scalar inequality
\[
\boxed{
J(0)\Pi_Z(a)
<
\frac{a_-f_\theta(t_*)q_\theta'''(t_*)}{60}
\left(6-\frac{16}{e}\right)U^{-5/2},
}
\tag{21.2}
\]
with \(U\) satisfying (20.1), is sufficient to prove
\[
I(t_*)=\partial_\theta q_\theta(t_*)<0.
\]

All quantities in this test have direct meanings:
- \(a=t_*-s_0\) is the separation between the tangency and the earlier score crossing;
- \(J(0)=f_\theta(t_*)-q_\theta(t_*)F_\theta(t_*)\);
- \(P(0)=f_\theta(s_0)-q_\theta(t_*)F_\theta(s_0)\), which determines the admissible cutoff \(U\);
- \(q_\theta'''(t_*)=-C_\theta''(t_*)>0\);
- \(a_-\) is a lower Weyl constant for the Robin overlap count.

If (21.2) holds and the endpoint score gap \(q_\theta(t_*)+M_\Pi(t_*)\ge0\), Section 9 excludes the local-maximum pair-birth mechanism.

This is a sufficient criterion, not a claim that (21.2) has already been verified for the benchmark. Its advantage is that the entire low-frequency positive mass is controlled by \(J(0)\Pi_Z(a)\), while the high-frequency negative mass has an explicit algebraic lower bound. No assumption of monotonicity of \(m(u)\) is used.


## 22. Replacing the remaining Lévy value by the explicit Weyl envelope

The low-frequency bound (19.3) contains \(\Pi_Z(a)\). The already derived global overlap-count envelope
\[
m(u)\le a_+\sqrt u+b_+,\qquad u\ge\rho_2,
\]
implies
\[
\begin{aligned}
\Pi_Z(a)
&=\int_{\rho_2}^\infty e^{-au}m(u)du\\
&\le a_+\int_0^\infty e^{-au}\sqrt u\,du
+b_+\int_0^\infty e^{-au}du\\
&=\boxed{
a_+\Gamma(3/2)a^{-3/2}+b_+a^{-1}.
}
\end{aligned}
\tag{22.1}
\]
Here \(a=t_*-s_0\) is the sign-change distance, while \(a_+,b_+\) are the fixed Weyl-envelope constants.

Consequently a fully scalar sufficient test for \(I(t_*)<0\) is
\[
\boxed{
J(0)\left[
a_+\Gamma(3/2)a^{-3/2}+b_+a^{-1}
\right]
<
\frac{a_-f_\theta(t_*)q_\theta'''(t_*)}{60}
\left(6-\frac{16}{e}\right)U^{-5/2},
}
\tag{22.2}
\]
where \(U\) satisfies (20.1), and
\[
J(0)=f_\theta(t_*)-q_\theta(t_*)F_\theta(t_*),
\quad
P(0)=f_\theta(s_0)-q_\theta(t_*)F_\theta(s_0).
\]
Thus the Lévy-density evaluation is eliminated from the test. Its inputs are now only:
- the two time points \(s_0,t_*\);
- \(f_\theta,F_\theta,q_\theta(t_*)\) at those points;
- the local tangency coefficient \(q_\theta'''(t_*)\);
- the fixed upper/lower Weyl constants.

The inequality remains a sufficient criterion and has not yet been numerically or interval-certified for the benchmark.


## 23. A derivative hierarchy for the spectral kernel

Under the first-extra-pair geometry, \(h(x)<0\) on \((0,a)\) and \(h(x)>0\) on \((a,t_*)\), with
\[
h(x)=-c_hx^3+O(x^4),\qquad c_h=\frac{f_\theta(t_*)q_\theta'''(t_*)}{6}>0.
\]
For every integer \(k\ge0\), define
\[
J_k(u)=\int_0^{t_*}x^kh(x)e^{-ux}dx.
\]
Then
\[
J^{(k)}(u)=(-1)^kJ_k(u).
\]

At \(u=0\), the single sign change at \(a\) gives, for \(k\ge1\),
\[
\begin{aligned}
J_k(0)
&=a^kJ_0(0)+
\int_0^{t_*}(x^k-a^k)h(x)dx\\
&>a^kJ_0(0)>0.
\end{aligned}
\]
For \(k=0\), \(J_0(0)=J(0)>0\) by assumption.

For large \(u\), the negative endpoint \(x=0\) dominates:
\[
J_k(u)
=-c_h\Gamma(k+4)u^{-(k+4)}
+O(u^{-(k+5)})<0.
\]
The positive and negative parts of \(x^kh(x)\) still have separated supports. Their Laplace-transform ratio is strictly increasing in \(u\), because the tilted mean of \(x\) on the positive support exceeds \(a\), while that on the negative support is below \(a\). Thus each \(J_k\) has exactly one positive-to-negative zero.

In particular:
- \(J\) has one positive-to-negative zero \(u_*\);
- \(J'\) has one negative-to-positive zero \(u_1\);
- \(J\) decreases on \([0,u_1]\) and increases on \([u_1,\infty)\);
- since \(J(u)\to0^-\), necessarily \(u_*<u_1\).

Therefore \(J\) is strictly decreasing throughout its positive region. This strengthens the previous low-frequency estimate.

## 24. Improved low-frequency bound anchored at the first Robin rate

Assume \(u_*\ge\rho_2\). Since
\[
J'(u)<-aJ(u)\quad\text{whenever }J(u)>0,
\]
integration from \(\rho_2\) gives
\[
J(u)\le J(\rho_2)e^{-a(u-\rho_2)},
\qquad \rho_2\le u\le u_*.
\]
Consequently,
\[
\boxed{
\int_{\rho_2}^{u_*}m(u)J(u)du
\le
J(\rho_2)e^{a\rho_2}\Pi_Z(a).
}
\tag{24.1}
\]
If \(u_*<\rho_2\), the positive spectral contribution is zero and this bound is unnecessary.

The anchor value has a direct formula. Put
\[
G_{\rho_2}(t_*)=\int_0^{t_*}e^{\rho_2s}f_\theta(s)ds.
\]
Integration by parts gives
\[
\boxed{
J(\rho_2)
=f_\theta(t_*)
-[\rho_2+q_\theta(t_*)]e^{-\rho_2t_*}G_{\rho_2}(t_*).
}
\tag{24.2}
\]
This quantity can be evaluated using the first-pole resolvent, without integrating \(J(u)\) over a frequency grid.

Since \(J(\rho_2)\le J(0)e^{-a\rho_2}\), (24.1) is never weaker than (19.3), and can be substantially sharper.

More generally, any certified anchor \(\lambda\in[\rho_2,u_*)\) gives
\[
\int_\lambda^{u_*}m(u)J(u)du
\le J(\lambda)e^{a\lambda}\Pi_Z(a).
\tag{24.3}
\]
This allows the first few Robin intervals to be treated exactly and the remaining positive bands by one anchored envelope.

## 25. Refined scalar tangency test

Combining (20.3) with (24.1), a sharper sufficient condition for \(I(t_*)<0\) is
\[
\boxed{
J(\rho_2)e^{a\rho_2}\Pi_Z(a)
<
\frac{a_-f_\theta(t_*)q_\theta'''(t_*)}{60}
\left(6-\frac{16}{e}\right)U^{-5/2},
}
\tag{25.1}
\]
where \(U\) satisfies (20.1). The Weyl envelope (22.1) can again replace \(\Pi_Z(a)\).

This criterion is sharper than (21.2), because it uses the exact first-pole anchored value \(J(\rho_2)\) rather than the zero-frequency mass \(J(0)\).

## 26. Transversality requirement and limitation

The explicit local cutoff in Section 20 can be chosen from a bound on \(h''''\). If
\[
H_4=\sup_{0\le x\le\varepsilon_0}|h''''(x)|<\infty,
\]
then Taylor's theorem gives the valid choice
\[
\boxed{
\varepsilon=
\min\left\{a,\varepsilon_0,
\frac{2f_\theta(t_*)q_\theta'''(t_*)}{H_4}
\right\}.
}
\tag{26.1}
\]
Here
\[
\begin{aligned}
h''''(x)={}&f_\theta^{(4)}(t_*-x)
[q_\theta(t_*-x)-q_\theta(t_*)]\\
&+4f_\theta^{(3)}(t_*-x)q_\theta'(t_*-x)
+6f_\theta''(t_*-x)q_\theta''(t_*-x)\\
&+4f_\theta'(t_*-x)q_\theta'''(t_*-x)
+f_\theta(t_*-x)q_\theta^{(4)}(t_*-x).
\end{aligned}
\tag{26.2}
\]
Thus the test is explicitly computable from local density derivatives through order five.

There is an important limitation: nondegeneracy gives only \(q_\theta'''(t_*)>0\), not a uniform positive lower bound over all candidate tangencies. As \(q_\theta'''(t_*)\downarrow0\), the admissible \(\varepsilon\) shrinks and the negative tail in (25.1) can become arbitrarily weak. Therefore (25.1) cannot exclude every tangency until a uniform transversality bound is proved, or a separate argument handles higher-order contacts.

The useful new reduction is that the needed transversality is now explicit: a uniform lower bound on \(q_\theta'''(t_*)\), together with upper bounds on \(h''''\), \(P(0)\), and the separation \(a=t_*-s_0\), suffices to make the spectral sign test uniform.
