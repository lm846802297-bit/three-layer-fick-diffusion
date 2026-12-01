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


## 27. Closed form for the optimal tail cutoff

The condition in (20.1) is
\[
P(0)e^{-aU}\le DU^{-4},
\qquad D=\frac{c_0c_3}{2}.
\]
Let
\[
\eta=\frac a4\left(\frac{D}{P(0)}\right)^{1/4}.
\]
If \(\eta<e^{-1}\), the larger solution of equality is
\[
\boxed{
U_{\min}=-\frac4aW_{-1}(-\eta).
}
\tag{27.1}
\]
If \(\eta\ge e^{-1}\), the inequality already holds at \(U=4/a\), so set
\[
U_{\min}=4/a.
\]
The admissible cutoff is therefore
\[
\boxed{
U=\max\{U_0,\varepsilon^{-1},U_{\min}\}.
}
\tag{27.2}
\]
This removes the remaining implicit cutoff choice. The only local analytic input is \(H_4\) in (26.1), together with the tangency data.


## 28. Higher-order tangencies and the hierarchy of spectral tail powers

The previous sections treat a nondegenerate local-maximum tangency, for which \(C''(t_*)<0\). The same argument extends to a flat contact.

Assume \(C_\theta\) is analytic and that the first nonzero time derivative at a local-maximum tangency is of order \(2m\):
\[
C_\theta(t_*)=C_\theta'(t_*)=\cdots
=C_\theta^{(2m-1)}(t_*)=0,
\qquad
C_\theta^{(2m)}(t_*)<0,
\]
for some integer \(m\ge1\). Since \(q_\theta'=-C_\theta\),
\[
q_\theta^{(1)}(t_*)=\cdots=q_\theta^{(2m)}(t_*)=0,
\qquad
q_\theta^{(2m+1)}(t_*)=-C_\theta^{(2m)}(t_*)>0.
\]
Consequently,
\[
\boxed{
h(x)=
-\frac{f_\theta(t_*)q_\theta^{(2m+1)}(t_*)}{(2m+1)!}
x^{2m+1}
+O(x^{2m+2}).
}
\tag{28.1}
\]
Watson's lemma gives
\[
\boxed{
J(u)=
-\frac{f_\theta(t_*)q_\theta^{(2m+1)}(t_*)}{u^{2m+2}}
+O(u^{-2m-3}).
}
\tag{28.2}
\]
Thus the spectral response remains eventually negative, but its tail weakens with the contact order. With \(m(u)\ge a_-\sqrt u\), the corresponding integrated negative tail is of order
\[
U^{-(2m+1/2)}.
\]
The nondegenerate case \(m=1\) gives the strongest algebraic tail among finite-order local-maximum contacts.

For a quantitative bound, if
\[
h(x)\le-c_mx^{2m+1}\quad(0<x\le\varepsilon),
\qquad
c_m=\frac{f_\theta(t_*)q_\theta^{(2m+1)}(t_*)}
{2(2m+1)!},
\]
then, for \(u\ge1/\varepsilon\),
\[
N(u)\ge c_m c_{2m+1}u^{-(2m+2)},
\qquad
c_{2m+1}=\int_0^1y^{2m+1}e^{-y}dy.
\]
Together with \(P(u)\le P(0)e^{-au}\), one obtains an eventual negative bound by choosing \(U\) so that
\[
P(0)e^{-aU}
\le\frac12c_mc_{2m+1}U^{-(2m+2)},
\qquad U\ge\max\{U_0,\varepsilon^{-1},(2m+2)/a\}.
\]
Integration against the Weyl lower envelope then gives
\[
\boxed{
\int_U^\infty m(u)J(u)du
\le
-\frac{a_-c_mc_{2m+1}}{2m+1/2}
U^{-(2m+1/2)}.
}
\tag{28.3}
\]

This shows that higher-order contacts are not automatically easier to exclude: their negative spectral tail is weaker. A complete zero-pair exclusion proof therefore needs either:
- a transversality theorem ensuring \(m=1\) and a uniform lower bound on \(q_\theta'''(t_*)\); or
- a separate uniform argument covering every possible finite contact order.

Analyticity rules out infinite-order flatness unless \(C_\theta\) is locally identically zero, which is incompatible with the known optical and tail asymptotics. It does not provide a uniform bound on the finite contact order or on the first nonzero derivative.

## 29. Final status of the scalar tangency route

The scalar spectral test is now explicit for every finite tangency order. For the generic nondegenerate case, the strongest available test is (25.1), with the closed cutoff (27.1)–(27.2). The remaining mathematical issue is no longer the derivation of the tail estimate; it is a uniform transversality/compactness result for candidate tangencies, followed by evaluation of the low-frequency versus high-frequency balance.

No candidate tangency has been located or excluded by a new computation in this step.


## 30. Direct density-derivative formula for the transversality coefficient

At a tangency,
\[
q_\theta'(t_*)=q_\theta''(t_*)=0.
\]
Writing \(q=(\log f)'\), the Bell-polynomial identities are
\[
\frac{f''}{f}=q'+q^2,\qquad
\frac{f'''}f=q''+3qq'+q^3,
\]
\[
\frac{f''''}f
=q'''+4qq''+3(q')^2+6q^2q'+q^4.
\]
Hence at the tangency,
\[
\boxed{
q_\theta'''(t_*)
=\frac{f_\theta''''(t_*)}{f_\theta(t_*)}
-q_\theta(t_*)^4.
}
\tag{30.1}
\]
Equivalently, with the curvature numerator
\[
Q_\theta(t)=f_\theta(t)f_\theta''(t)-f_\theta'(t)^2,
\]
one has \(Q_\theta(t_*)=Q_\theta'(t_*)=0\) and
\[
\boxed{
q_\theta'''(t_*)=\frac{Q_\theta''(t_*)}{f_\theta(t_*)^2}.
}
\tag{30.2}
\]
Thus a rigorous lower bound on the transversality coefficient can be obtained directly from a fourth-derivative enclosure of the interpolation density and a positive lower bound on \(f_\theta(t_*)\). This avoids differentiating the logarithm four times in interval arithmetic.

For a simple interval box \(T_*\) containing a candidate tangency, a sufficient interval acceptance condition is
\[
\inf_{t\in T_*}
\left[
\frac{f_\theta''''(t)}{f_\theta(t)}
-\left(\frac{f_\theta'(t)}{f_\theta(t)}\right)^4
\right]>0,
\]
together with the tangency equations \(Q_\theta=Q_\theta'=0\) enclosed on that box. A uniform positive lower bound over all candidate boxes would supply the missing transversality constant needed in (25.1).

This formula identifies the most economical numerical/analytic input if a later interval stage is justified: \(f_\theta,f_\theta',f_\theta''''\) at the tangency, with the already existing spectral or transfer-matrix derivative machinery. It does not itself provide a lower bound before a candidate tangency box is isolated.


## 31. Conditional mixed-cumulant hierarchy for the tangency coefficient

Let
\[
\pi_{t,\theta}(du)
=\frac{f_X(u)f_{Z_\theta}(t-u)}{f_\theta(t)}\,du,
\qquad 0<u<t,
\]
and define
\[
A=q_X(U),\qquad B=q_{Z_\theta}(t-U).
\]
The conditional score identity gives \(q_\theta(t)=\mathbb EA=\mathbb EB\). For a differentiable posterior observable \(G_t(U)\),
\[
\frac d{dt}\mathbb E G_t
=\mathbb E[\partial_tG_t]+\operatorname{Cov}(G_t,B).
\tag{31.1}
\]
Writing \(B_t=q_{Z_\theta}'(t-U)\) and \(B_{tt}=q_{Z_\theta}''(t-U)\), successive differentiation yields
\[
\boxed{q_\theta'=\operatorname{Cov}(A,B),}
\tag{31.2}
\]
\[
\boxed{q_\theta''=\operatorname{Cov}(A,B_t)+\kappa(A,B,B),}
\tag{31.3}
\]
\[
\boxed{
q_\theta'''=\operatorname{Cov}(A,B_{tt})
+3\kappa(A,B,B_t)+\kappa(A,B,B,B).
}
\tag{31.4}
\]
All cumulants are under the same posterior \(\pi_{t,\theta}\). In particular,
\[
\kappa(A,B,B)=\mathbb E[(A-\mathbb EA)(B-\mathbb EB)^2],
\]
\[
\kappa(A,B,B_t)=\mathbb E[(A-\mathbb EA)(B-\mathbb EB)(B_t-\mathbb EB_t)],
\]
and
\[
\kappa(A,B,B,B)
=\mathbb E[(A-\mathbb EA)(B-\mathbb EB)^3]
-3\operatorname{Cov}(A,B)\operatorname{Var}(B).
\]

At a candidate nondegenerate local-maximum tangency,
\[
C_\theta(t_*)=C_\theta'(t_*)=0,\qquad C_\theta''(t_*)<0,
\]
the conditions become
\[
\operatorname{Cov}(A,B)=0,\qquad
\operatorname{Cov}(A,B_t)+\kappa(A,B,B)=0,
\]
and
\[
\boxed{
\operatorname{Cov}(A,B_{tt})
+3\kappa(A,B,B_t)+\kappa(A,B,B,B)>0.
}
\tag{31.5}
\]
Since \(B_t=-C_{Z_\theta}(t-U)\) and \(B_{tt}=-C_{Z_\theta}'(t-U)\), this decomposes the transversality coefficient into a covariance with the component-curvature slope and two mixed score-curvature cumulants.

No individual term in (31.5) has a fixed sign from the one-zero shape of \(C_{Z_\theta}\) alone. This is an exact structural reduction, not yet a positive lower bound.

## 32. Equivalence with the density-derivative formula

The posterior identity (31.4) and the density formula (30.1) are two exact representations of the same quantity:
\[
\boxed{
\operatorname{Cov}(A,B_{tt})
+3\kappa(A,B,B_t)+\kappa(A,B,B,B)
=\frac{f_\theta''''(t_*)}{f_\theta(t_*)}-q_\theta(t_*)^4.
}
\tag{32.1}
\]
The left side is suited to posterior covariance and partition inequalities; the right side is suited to direct interval evaluation of convolution derivatives. The two tangency equations must be retained in any estimate: bounding the terms of (31.5) independently loses the cancellations defining the tangency.


## 33. Literature boundary: exact Robin bell-shape results do not transfer to this spectral family

Eom and Park (2026), *Strict unimodality of the exact time-domain diffuse-light response under a Robin boundary condition*, arXiv:2610.21431, prove bell-shape for a different exact Robin half-space response. Their mechanism is an explicit Stieltjes representation of the Robin boundary factor, hyperbolic complete monotonicity, and closure of the generalized gamma convolution (GGC) class. Their theorem concerns a convolution of two half-space Green-function factors.

The present Robin delay law has a different spectral structure:
\[
\Pi_Z(x)=\int_{\rho_2}^{\infty}e^{-ux}m(u)du,
\qquad
m(u)=\sum_{j\ge2}\mathbf1_{[\rho_j,\sigma_j)}(u).
\]
Its exponent derivative is
\[
\phi_Z'(s)=\int_{\rho_2}^{\infty}\frac{m(u)}{(s+u)^2}du.
\]
This gives a complete Bernstein exponent/Bondesson-class subordinator, but the step-overlap measure \(m(u)du\) is not the positive Thorin measure needed to infer a GGC representation. In particular, the Eom–Park bell-shape theorem cannot be imported to prove a one-zero theorem for \(C_\theta=-(\log f_{Z_\theta})''\).

The useful transferable idea is methodological: derive an exact positive-mixture or conditional-probability representation before attempting a derivative sign argument. In the present problem, the posterior mixed-cumulant hierarchy (31.2)–(31.5) is the corresponding exact representation. The missing ingredient remains a sign/variance inequality that uses the Robin interlacing measure rather than a GGC closure theorem.

Reference: J. Eom and J. Park, “Strict unimodality of the exact time-domain diffuse-light response under a Robin boundary condition,” arXiv:2610.21431 (2026), https://app.cochat.ai/from/chatgpt/fetch/papers/10.48550/arxiv.2610.21431.


## 34. Green-operator representation of curvature and tangency transversality

Let
\[
p_{t,\theta}(u)=\frac{f_X(u)f_{Z_\theta}(t-u)}{f_\theta(t)},\qquad
P_{t,\theta}(u)=\int_0^u p_{t,\theta}(s)ds,
\]
and
\[
K_{t,\theta}(u,v)=P_{t,\theta}(u\wedge v)
[1-P_{t,\theta}(u\vee v)].
\]
The one-dimensional covariance Green identity is
\[
\operatorname{Cov}(g(U),h(U))
=\int_0^t\!\!\int_0^t
g'(u)K_{t,\theta}(u,v)h'(v)\,du\,dv.
\tag{34.1}
\]
Taking \(g=q_X\), \(h(u)=q_{Z_\theta}(t-u)\), gives
\[
g'(u)=-C_X(u),\qquad h'(v)=C_{Z_\theta}(t-v).
\]
Since \(q_\theta'=\operatorname{Cov}(g,h)\),
\[
\boxed{
C_\theta(t)=
\int_0^t\!\!\int_0^t
C_X(u)K_{t,\theta}(u,v)C_{Z_\theta}(t-v)\,du\,dv.
}
\tag{34.2}
\]
Define
\[
H_{t,\theta}(u)=\int_0^tK_{t,\theta}(u,v)C_{Z_\theta}(t-v)dv.
\]
Then
\[
C_\theta(t)=\int_0^tC_X(u)H_{t,\theta}(u)du.
\tag{34.3}
\]

The kernel is the Dirichlet Green function of
\[
\boxed{
-\frac d{du}\left(\frac1{p_{t,\theta}(u)}
\frac{\partial}{\partial u}K_{t,\theta}(u,v)\right)
=\delta_v(u),\qquad K(0,v)=K(t,v)=0.
}
\tag{34.4}
\]
Thus \(H=H_{t,\theta}\) solves
\[
\boxed{
-\frac d{du}\left(\frac{H'(u)}{p_{t,\theta}(u)}\right)
=C_{Z_\theta}(t-u),\qquad H(0)=H(t)=0.
}
\tag{34.5}
\]

At a candidate tangency,
\[
\int_0^{t_*}C_X(u)H_{t_*,\theta}(u)du=0,\qquad
\int_0^{t_*}C_X(u)\partial_tH_{t,\theta}(u)|_{t_*}du=0,
\]
while the nondegenerate local-maximum condition becomes
\[
\boxed{
-\int_0^{t_*}C_X(u)\partial_t^2H_{t,\theta}(u)|_{t_*}du
=q_\theta'''(t_*)>0.
}
\tag{34.6}
\]

This formulation preserves posterior correlations and converts the tangency problem into a parameter-dependent Sturm–Liouville Green problem. Positivity of \(K\) alone does not determine the sign of \(H\) when \(C_{Z_\theta}\) changes sign; TP2 controls the number of sign changes of \(H\), not the sign of its second parameter derivative. Hence (34.6) is an exact transversality test, not yet a sign theorem.

The two orthogonality conditions above must be retained when estimating (34.6). This is the Green-operator counterpart of retaining the two posterior cumulant cancellations in Sections 31–32.


## 35. Energy form of the Green representation

Let \(L_{t,\theta}=-\frac d{du}(p_{t,\theta}^{-1}\frac d{du})\) with Dirichlet boundary conditions. Besides \(H=L^{-1}[C_{Z_\theta}(t-\cdot)]\), define
\[
G_{t,\theta}=L_{t,\theta}^{-1}C_X.
\]
Green symmetry and integration by parts give
\[
\boxed{
C_\theta(t)
=\int_0^t C_X(u)H(u)du
=\int_0^t\frac{G'(u)H'(u)}{p_{t,\theta}(u)}du.
}
\tag{35.1}
\]
The individual Green energies are positive:
\[
\boxed{
\int_0^tG(u)C_X(u)du
=\int_0^t\frac{G'(u)^2}{p_{t,\theta}(u)}du>0,
}
\tag{35.2}
\]
\[
\boxed{
\int_0^tH(u)C_{Z_\theta}(t-u)du
=\int_0^t\frac{H'(u)^2}{p_{t,\theta}(u)}du>0,
}
\tag{35.3}
\]
provided the corresponding source is not identically zero.

Thus the curvature \(C_\theta(t)\) is the cross-energy of two nontrivial Green potentials. A tangency imposes
\[
\langle G,H\rangle_{L_{t,\theta}}=0,\qquad
\frac d{dt}\langle G,H\rangle_{L_{t,\theta}}=0,
\]
and a local-maximum tangency requires the second derivative of this cross-energy to be negative.

This identifies the geometric content of the two tangency equations: the two Green potentials are orthogonal in the weighted Dirichlet energy inner product, and their cross-energy is stationary as the endpoint \(t\) moves. Positivity of the two self-energies (35.2)–(35.3) does not force the cross-energy or its second derivative to have a fixed sign. The remaining task is to exploit the one-crossing shapes of the two source curvatures to constrain the angle and its variation.


## 36. Explicit derivative formula for the Green potential

The boundary-value equation (34.5) can be integrated once without differentiating the Green kernel. Put
\[
c_t(u)=C_{Z_\theta}(t-u),\qquad
S_t(u)=\int_0^u c_t(v)dv.
\]
Then
\[
-\left(\frac{H'(u)}{p_{t,\theta}(u)}\right)'=c_t(u)
\]
implies
\[
\frac{H'(u)}{p_{t,\theta}(u)}=\kappa_t-S_t(u).
\]
The Dirichlet condition \(H(t)-H(0)=0\) fixes the constant:
\[
0=\int_0^tH'(u)du
=\int_0^tp_{t,\theta}(u)[\kappa_t-S_t(u)]du.
\]
Since \(p_{t,\theta}\) is normalized,
\[
\boxed{
\kappa_t=\int_0^tp_{t,\theta}(u)S_t(u)du.
}
\]
Therefore the Green-potential derivative has the exact form
\[
\boxed{
H_{t,\theta}'(u)
=p_{t,\theta}(u)
\left[
\mathbb E_{p_{t,\theta}}S_t(U)-S_t(u)
\right].
}
\tag{36.1}
\]
This is a centered cumulative-curvature formula. It is the one-dimensional weighted Poincaré/Stein solution for the source \(c_t\).

### 36.1 Before the component curvature switch

If \(t\le z_\theta\), then \(t-u\le z_\theta\) for all \(u\in(0,t)\), so
\[
c_t(u)=C_{Z_\theta}(t-u)>0.
\]
Thus \(S_t\) is strictly increasing. Since \(\kappa_t\) is its strict \(p\)-average, there is exactly one \(u_H\in(0,t)\) with
\[
S_t(u_H)=\kappa_t.
\]
Equation (36.1) gives
\[
\boxed{
H'(u)>0\ (u<u_H),\qquad
H'(u)<0\ (u>u_H).
}
\]
Together with \(H(0)=H(t)=0\), this proves
\[
\boxed{H_{t,\theta}(u)>0\quad(0<u<t),\qquad t\le z_\theta.}
\tag{36.2}
\]
This recovers positivity of the Green potential directly from its ODE, with no appeal to a pointwise sign argument for the kernel.

### 36.2 After the component curvature switch

Assume \(t>z_\theta\) and that \(C_{Z_\theta}\) has its established single sign change:
\[
C_{Z_\theta}(s)>0\quad(s<z_\theta),\qquad
C_{Z_\theta}(s)<0\quad(s>z_\theta).
\]
Then
\[
c_t(u)<0\quad(0<u<t-z_\theta),\qquad
c_t(u)>0\quad(t-z_\theta<u<t).
\]
Consequently \(S_t\) strictly decreases and then strictly increases: it has one strict minimum. The sublevel set
\[
\{u:S_t(u)<\kappa_t\}
\]
is an interval (possibly touching one endpoint). Hence (36.1) proves that \(H'\) has at most two sign changes, with orientation
\[
-\ \longrightarrow\ +\ \longrightarrow\ -,
\]
after omission of any empty end segment. In particular, the Green potential cannot have an arbitrary oscillatory derivative.

This sharpens the abstract TP2 conclusion: for the Robin one-switch source, the derivative of the Green potential has at most two zeros, and its positive set is a single interval.

### 36.3 Consequence for the curvature cross-energy

The curvature remains
\[
C_\theta(t)=\int_0^t C_X(u)H_{t,\theta}(u)du
=\int_0^t\frac{G_{t,\theta}'(u)H_{t,\theta}'(u)}
{p_{t,\theta}(u)}du.
\]
Thus the sign geometry of \(H'\) is now explicit. If \(C_X\) has one sign change, its Green derivative \(G'\) has the same centered-cumulative representation with
\[
S_X(u)=\int_0^u C_X(v)dv.
\]
When \(C_X\) changes from positive to negative, \(S_X\) has one maximum, and \(G'\) has at most two sign changes with the opposite orientation. The tangency problem is consequently reduced to the relative placement of two intervals on which \(G'\) and \(H'\) are positive.

No ordering of those intervals is asserted here. Their relative placement, together with the two orthogonality conditions at tangency, is the next quantitative target.


## 37. Sign variation of the Green potential itself

The derivative formula also determines the sign variation of \(H\), not just of \(H'\).

For \(t>z_\theta\), \(S_t\) is U-shaped and \(\kappa_t\) lies strictly between its minimum and maximum. Hence the sign of \(H'\) has one of the patterns
\[
+\,-,\qquad -\,+,\qquad -\,+\,-,
\]
with each displayed interval nonempty. The boundary conditions \(H(0)=H(t)=0\) then imply:
- in the \(+\,-\) case, \(H>0\) throughout \((0,t)\);
- in the \(-\,+\) case, \(H<0\) throughout \((0,t)\);
- in the \(-\,+\,-\) case, \(H\) has exactly one interior zero, changing from negative to positive.

Therefore
\[
\boxed{
H_{t,\theta}\text{ has at most one sign change, always oriented }
-\ \longrightarrow\ +.
}
\tag{37.1}
\]
For \(t\le z_\theta\), the stronger positivity (36.2) holds.

This is the ODE-level variation-diminishing property for the Green potential. It complements the TP2 proof and additionally gives the derivative's at-most-two-zero structure. The result is conditional only on the established one-sign-change curvature profile of the component density \(f_{Z_\theta}\).

If the base source \(C_X\) has one sign change from positive to negative, the same argument applied to \(G=L^{-1}C_X\) gives that \(G\) has at most one sign change from negative to positive, while \(G'\) has at most two sign changes with orientation \(+\to-\to+\). This last statement is conditional on that one-crossing property of \(C_X\).


## 38. The cross-energy is exactly a covariance of cumulative curvatures

For a source \(c\), let \(Y=L_{t,\theta}^{-1}c\) solve
\[
-\left(\frac{Y'}p\right)'=c,\qquad Y(0)=Y(t)=0,
\]
and choose any antiderivative \(S_c'=c\). Integrating once and using \(\int_0^tY'=0\) gives
\[
\boxed{
Y'(u)=p(u)\,[\mathbb E_pS_c(U)-S_c(u)].
}
\tag{38.1}
\]
The additive constant in \(S_c\) cancels.

Apply this to
\[
G=L^{-1}C_X,\qquad H=L^{-1}C_{Z_\theta}(t-\cdot),
\]
with antiderivatives \(S_X'=C_X\) and \(S_Z'=C_{Z_\theta}(t-\cdot)\). The cross-energy becomes
\[
\begin{aligned}
C_\theta(t)
&=\int_0^t\frac{G'(u)H'(u)}{p(u)}du\\
&=\int_0^tp(u)
[\mathbb E S_X-S_X(u)]
[\mathbb E S_Z-S_Z(u)]du\\
&=\boxed{
\operatorname{Cov}_{p_{t,\theta}}
(S_X(U),S_Z(U)).
}
\end{aligned}
\tag{38.2}
\]
Thus the two tangency conditions are precisely
\[
\boxed{
\operatorname{Cov}_p(S_X,S_Z)=0,\qquad
\partial_t\operatorname{Cov}_p(S_X,S_Z)=0.
}
\tag{38.3}
\]
This is the cumulative-curvature counterpart of the posterior score-cumulant hierarchy. It is a useful reduction because the Green derivatives and their cross-energy are now represented by two scalar functions under one probability measure.

## 39. Correct sign geometry of the two Green derivatives

The source \(C_{Z_\theta}(t-u)\) is negative then positive when \(t>z_\theta\). Hence \(S_Z\) is U-shaped, with \(S_Z(0)=0\) under the natural normalization and \(S_Z(u)\to+\infty\) as \(u\uparrow t\) from the optical singularity. A horizontal level can therefore intersect it in at most two points. By (38.1), \(H'\) has one of the patterns
\[
+\,-\quad\text{or}\quad-\,+\,-,
\]
with degenerate endpoint cases obtained by limits. The pattern \(-,+\) without a final negative segment is excluded by \(S_Z(u)\to+\infty\).

For the base source, \(C_X(u)\) is positive then negative. Choose \(S_X'=C_X\), normalized at any fixed interior reference point. Since \(C_X(u)\sim c/u^3>0\) at the optical endpoint, \(S_X(u)\to-\infty\) as \(u\downarrow0\). Thus \(S_X\) is single-peaked, starts below its posterior mean, and its horizontal mean level can intersect it in at most two points. Accordingly \(G'\) has one of the patterns
\[
+\,-\quad\text{or}\quad+\,-\,+.
\]
Using \(G(0)=G(t)=0\), it follows that \(G\) is positive throughout or has at most one sign change, oriented positive to negative.

Consequently, \(G\) and \(H\) have opposite one-crossing orientations:
\[
G:\ +\to-,\qquad H:\ -\to+,
\]
when each has an interior zero. This is stronger than merely knowing that both Green potentials have at most one zero.

## 40. What the opposing crossing orientations do and do not imply

If \(G\) and \(H\) each have one zero, say \(g_0\) and \(h_0\), then
\[
G(u)H(u)<0
\quad\text{for }u<\min(g_0,h_0)
\text{ and }u>\max(g_0,h_0),
\]
while
\[
G(u)H(u)>0\quad\text{for }\min(g_0,h_0)<u<\max(g_0,h_0).
\]
The curvature itself is the weighted source cross-energy, equivalently \(\int C_XH\), not \(\int GH\). Therefore the opposite crossing orientations do not by themselves fix the sign of \(C_\theta\). They do, however, localize the region where the two Green potentials have the same sign.

At a tangency, the exact covariance constraints (38.3) impose two cancellations on the cumulative-curvature functions. The next viable estimate is a covariance identity using independent posterior copies:
\[
\operatorname{Cov}_p(S_X,S_Z)
=\frac12\mathbb E[(S_X(U)-S_X(V))(S_Z(U)-S_Z(V))].
\]
If the relative locations of the maximum of \(S_X\) and minimum of \(S_Z\) are ordered, the integrand has a controlled sign on the corresponding rectangles in \((U,V)\)-space. A quantitative lower bound on the dominant rectangles, with the two zero-covariance constraints retained, is the remaining route to a tangency exclusion inequality.

No global sign for \(\partial_t^2 C_\theta(t_*)\) follows from the one-crossing geometry alone.


## 41. Exact relative location of the two cumulative-curvature extrema

Assume the base curvature has its established unique switch \(a_X\):
\[
C_X(u)>0\quad(0<u<a_X),\qquad
C_X(u)<0\quad(u>a_X).
\]
Since \(S_X'=C_X\), the cumulative base curvature has its unique maximum at
\[
\boxed{u_X=a_X}
\]
whenever \(t>a_X\).

For \(t>z_\theta\), the component curvature has
\[
C_{Z_\theta}(s)>0\quad(0<s<z_\theta),\qquad
C_{Z_\theta}(s)<0\quad(s>z_\theta).
\]
Thus
\[
S_Z'(u)=C_{Z_\theta}(t-u)
\begin{cases}
<0,&0<u<t-z_\theta,\\
>0,&t-z_\theta<u<t.
\end{cases}
\]
Consequently \(S_Z\) has its unique minimum at
\[
\boxed{u_Z=t-z_\theta.}
\]

The relative displacement is therefore exactly
\[
\boxed{\Delta_{\rm ext}(t,\theta)=u_Z-u_X=t-z_\theta-a_X.}
\tag{41.1}
\]
The extrema coincide at the single time
\[
\boxed{t_{\rm align}(\theta)=a_X+z_\theta.}
\tag{41.2}
\]
For \(t<t_{\rm align}\), the maximum of \(S_X\) lies to the left of the minimum of \(S_Z\); for \(t>t_{\rm align}\), their order is reversed.

This is an exact geometric result conditional only on the two established one-switch curvature profiles. It does not require an additional spectral-root calculation.

## 42. Consequence for the independent-copy covariance integrand

For independent \(U,V\sim p_{t,\theta}\), orient the pair so \(U<V\). The covariance has the representation
\[
\operatorname{Cov}(S_X,S_Z)
=\mathbb E\left[
(S_X(V)-S_X(U))(S_Z(V)-S_Z(U))
\mathbf1_{\{U<V\}}
\right].
\tag{42.1}
\]
The signs of the two increments are determined by whether \([U,V]\) lies to the left or right of the respective extrema:
- \(S_X(V)-S_X(U)>0\) on intervals wholly left of \(a_X\), and is negative on intervals wholly right of \(a_X\);
- \(S_Z(V)-S_Z(U)<0\) on intervals wholly left of \(t-z_\theta\), and is positive on intervals wholly right of \(t-z_\theta\).

Hence intervals lying wholly to the left of both extrema or wholly to the right of both extrema contribute negatively to (42.1). Intervals lying between the two extrema contribute positively when the extrema are separated. Intervals spanning either extremum require the actual increment magnitudes and cannot be assigned a sign from the extrema locations alone.

At the alignment time \(t=t_{\rm align}\), both extrema coincide. For every interval \([U,V]\) not crossing the common extremum, the two increments have opposite signs, so its contribution is nonpositive. Intervals crossing the common extremum remain undetermined.

Thus the alignment time is a natural distinguished point for the covariance balance, but the extremum ordering alone does not determine the covariance sign or exclude a tangency.

## 43. Reduction of the candidate tangency location

A candidate tangency with \(t_*>z_\theta\) falls into exactly one of three geometric regimes:
\[
t_*<a_X+z_\theta,\qquad
t_*=a_X+z_\theta,\qquad
t_*>a_X+z_\theta.
\]
The covariance-zero condition
\[
\operatorname{Cov}_{p_{t_*,\theta}}(S_X,S_Z)=0
\]
can now be studied separately in these three regimes.

The most economical next target is the aligned case. At \(t=a_X+z_\theta\), the two cumulative-curvature extrema coincide, and every pair interval that does not cross the common extremum contributes nonpositively to the independent-copy covariance. A proof that the crossing intervals also have nonpositive aggregate contribution would imply
\[
C_\theta(a_X+z_\theta)<0,
\]
excluding tangency at the alignment time. Away from alignment, a quantitative bound on the positive between-extrema region is required.

No sign of the full covariance is asserted from the extremum ordering alone.


## 44. Local slope ratio and the exact aligned-interval decomposition

At the alignment time \(t=a_X+z_\theta\), put \(c=a_X\). The two source curvatures are centered at the same point:
\[
C_X(c)=0,\qquad C_{Z_\theta}(z_\theta)=0.
\]
Their cumulative functions satisfy
\[
S_X'(c+r)=C_X(c+r),\qquad
S_Z'(c+r)=C_{Z_\theta}(z_\theta-r).
\]
For small \(r\),
\[
S_X(c+r)-S_X(c)
=\frac12 C_X'(c)r^2+O(r^3),
\]
\[
S_Z(c+r)-S_Z(c)
=-\frac12 C_{Z_\theta}'(z_\theta)r^2+O(r^3).
\]
Since both curvature crossings are downward,
\[
C_X'(c)<0,\qquad C_{Z_\theta}'(z_\theta)<0,
\]
the two local quadratic coefficients have opposite signs. Their magnitude ratio is
\[
\boxed{
\mathfrak r_{\rm loc}(\theta)
=\frac{-C_X'(a_X)}{-C_{Z_\theta}'(z_\theta)}.
}
\tag{44.1}
\]
This is the local slope ratio proposed in the preceding step. It controls only infinitesimal increments; it does not by itself compare increments over intervals crossing the common extremum.

For an arbitrary crossing interval \(U<c<V\), write
\[
L=c-U,\qquad R=V-c,
\]
and define the four positive one-sided curvature profiles
\[
X_-(s)=C_X(c-s),\quad X_+(s)=-C_X(c+s),
\]
\[
Z_-(s)=-C_{Z_\theta}(z_\theta+s),\quad
Z_+(s)=C_{Z_\theta}(z_\theta-s).
\]
Then the two increments are exactly
\[
\boxed{
S_X(V)-S_X(U)
=\int_0^L X_-(s)ds-\int_0^R X_+(s)ds,
}
\tag{44.2}
\]
\[
\boxed{
S_Z(V)-S_Z(U)
=-\int_0^L Z_-(s)ds+\int_0^R Z_+(s)ds.
}
\tag{44.3}
\]
Thus the crossing-rectangle contribution is governed by the relative cumulative ratios
\[
\mathcal R_X(L,R)=
\frac{\int_0^L X_-(s)ds}{\int_0^R X_+(s)ds},
\qquad
\mathcal R_Z(L,R)=
\frac{\int_0^L Z_-(s)ds}{\int_0^R Z_+(s)ds}.
\]
The product in the independent-copy covariance is nonpositive precisely when
\[
\boxed{
[\mathcal R_X(L,R)-1]
[\mathcal R_Z(L,R)-1]\le0.
}
\tag{44.4}
\]
This is the exact finite-interval comparison needed at alignment. A pointwise comparison of the local slopes in (44.1) would be sufficient only if it extended to the corresponding cumulative ratios for every \(L,R\).

## 45. A sufficient cumulative-ratio ordering

A strong sufficient condition for all crossing intervals to contribute nonpositively is
\[
\boxed{
\mathcal R_X(L,R)\ge1
\quad\Longrightarrow\quad
\mathcal R_Z(L,R)\le1,
}
\tag{45.1}
\]
and conversely with \(X,Z\) interchanged. Equivalently, the two ratios must lie on opposite sides of one simultaneously:
\[
[\mathcal R_X(L,R)-1][\mathcal R_Z(L,R)-1]\le0
\quad\text{for every }L,R>0.
\]
One way to establish this would be a single-crossing order between the normalized one-sided curvature profiles
\[
\frac{X_-(s)}{X_+(s)}
\quad\text{and}\quad
\frac{Z_-(s)}{Z_+(s)}.
\]
However, the local slope ratio (44.1) supplies only the limit as \(L,R\downarrow0\), not this global order. No global cumulative-ratio ordering is presently established.

The aligned covariance can now be written without ambiguity as
\[
\operatorname{Cov}_p(S_X,S_Z)
=\mathcal A_{\rm same}
+\int_0^c\int_c^t p(u)p(v)
\Delta_X(u,v)\Delta_Z(u,v)\,dv\,du,
\]
where \(\mathcal A_{\rm same}\le0\) is the contribution from intervals wholly on one side of \(c\), and the crossing integrand is determined by (44.4). Thus (45.1) would imply strict negativity of the covariance, but remains a sufficient condition rather than an established Robin inequality.

## 46. Status and next quantitative input

Established:
- the exact alignment time \(t=a_X+z_\theta\);
- the local quadratic expansions and slope ratio (44.1);
- the exact finite-interval decomposition (44.2)–(44.4);
- a sufficient cumulative-ratio ordering (45.1) for nonpositive crossing contributions.

Not established:
- a global comparison of the one-sided curvature profiles \(X_\pm,Z_\pm\);
- the cumulative-ratio ordering for all \(L,R\);
- negativity of the aligned covariance or exclusion of tangency.

The next useful input is a certified comparison of the one-sided curvature profiles, not another estimate of the Green kernel. In particular, one should compare the logarithmic derivatives of \(X_-/X_+\) and \(Z_-/Z_+\), then integrate that comparison to test (45.1). No claim of tangency exclusion follows until this finite-interval ordering is proved.


## 47. Cubic asymmetry controls the aligned symmetric crossing rectangle

At the aligned extrema \(t=a_X+z_\theta\), \(c=a_X\), define
\[
A_X=-C_X'(c)>0,\qquad A_Z=-C_{Z_\theta}'(z_\theta)>0.
\]
For small \(s>0\),
\[
X_-(s)=A_Xs+\frac12C_X''(c)s^2+O(s^3),\quad
X_+(s)=A_Xs-\frac12C_X''(c)s^2+O(s^3),
\]
\[
Z_-(s)=A_Zs-\frac12C_{Z_\theta}''(z_\theta)s^2+O(s^3),\quad
Z_+(s)=A_Zs+\frac12C_{Z_\theta}''(z_\theta)s^2+O(s^3).
\]
Integrating gives
\[
\boxed{\mathcal R_X(s,s)=1+\frac{2C_X''(c)}{3A_X}s+O(s^2),}
\tag{47.1}
\]
\[
\boxed{\mathcal R_Z(s,s)=1-\frac{2C_{Z_\theta}''(z_\theta)}{3A_Z}s+O(s^2).}
\tag{47.2}
\]
Therefore
\[
\boxed{
[\mathcal R_X(s,s)-1][\mathcal R_Z(s,s)-1]
=-\frac49\frac{C_X''(c)C_{Z_\theta}''(z_\theta)}{A_XA_Z}s^2+O(s^3).
}
\tag{47.3}
\]
If \(C_X''(a_X)C_{Z_\theta}''(z_\theta)>0\), every sufficiently small symmetric interval crossing the common extremum contributes strictly negatively to the independent-copy covariance. If the product is negative, the local contribution is positive. If either second derivative vanishes, higher-order terms must be retained. This is local only and does not prove the finite-interval ordering (45.1).

## 48. Combined pointwise asymmetry function

Define
\[
D_\theta(s)=\log\frac{X_-(s)}{X_+(s)}
+\log\frac{Z_-(s)}{Z_+(s)}.
\]
Near zero,
\[
\boxed{
D_\theta(s)=
\left[
\frac{C_X''(a_X)}{-C_X'(a_X)}
+\frac{C_{Z_\theta}''(z_\theta)}
{-C_{Z_\theta}'(z_\theta)}
\right]s+O(s^2).
}
\tag{48.1}
\]
Its derivative is
\[
\begin{aligned}
D_\theta'(s)
={}&-\frac{C_X'(a_X-s)}{C_X(a_X-s)}
-\frac{C_X'(a_X+s)}{C_X(a_X+s)}\\
&-\frac{C_{Z_\theta}'(z_\theta+s)}{C_{Z_\theta}(z_\theta+s)}
-\frac{C_{Z_\theta}'(z_\theta-s)}{C_{Z_\theta}(z_\theta-s)}.
\end{aligned}
\tag{48.2}
\]
A global estimate on this expression, together with a compatible weighted single-crossing comparison, is a possible route to (45.1). Monotonicity of \(D_\theta\) alone is not claimed to imply the cumulative-ratio ordering.

## 49. Status and next input

Established: the local expansions (47.1)–(47.2), sign criterion (47.3), and asymmetry derivative (48.2).

Open: signs of \(C_X''(a_X)\) and \(C_{Z_\theta}''(z_\theta)\); global weighted single-crossing order; aligned covariance sign and tangency exclusion.

The next economical test is to determine
\[
\alpha_X=\frac{C_X''(a_X)}{-C_X'(a_X)},\qquad
\alpha_Z(\theta)=\frac{C_{Z_\theta}''(z_\theta)}{-C_{Z_\theta}'(z_\theta)}.
\]
Their sum is the initial slope of \(D_\theta\). These signs must come from the archived spectral/transfer representations with remainder controls.


## 50. Spectral-cumulant formula for the local asymmetry coefficients

For either spectral density with a convergent exponential expansion
\[
f(t)=\sum_j A_j e^{-\lambda_jt},
\]
define the normalized signed spectral moments at time \(t\):
\[
M_n(t)=\frac{\sum_j A_j\lambda_j^n e^{-\lambda_jt}}{f(t)}.
\]
They are moments of a signed unit-mass measure; no positivity is assumed. Define its algebraic cumulants by
\[
\kappa_2=M_2-M_1^2,
\]
\[
\kappa_3=M_3-3M_2M_1+2M_1^3,
\]
\[
\kappa_4=M_4-4M_3M_1-3M_2^2
+12M_2M_1^2-6M_1^4.
\]
Differentiating the logarithm of the exponential sum gives
\[
q=(\log f)'=-M_1,\quad
q'=\kappa_2,\quad
q''=-\kappa_3,\quad
q'''=\kappa_4.
\]
Since \(C=-(\log f)''=-\kappa_2\),
\[
C'=\kappa_3,\qquad C''=-\kappa_4.
\]
At a downward curvature switch, \(C=0\) and \(C'<0\), so \(\kappa_2=0\), \(\kappa_3<0\). The normalized local asymmetry coefficient becomes
\[
\boxed{
\alpha_f:=\frac{C''}{-C'}=\frac{\kappa_4}{\kappa_3}.
}
\tag{50.1}
\]
In particular,
\[
\boxed{
\alpha_X+\alpha_Z(\theta)
=\frac{\kappa_{4,X}(a_X)}{\kappa_{3,X}(a_X)}
+\frac{\kappa_{4,Z_\theta}(z_\theta)}
{\kappa_{3,Z_\theta}(z_\theta)}.
}
\tag{50.2}
\]
Thus the local aligned-rectangle sign test can be evaluated directly from the archived spectral residues and rates through fourth signed moment. This avoids numerical differentiation of the curvature profile and reuses the same spectral data already used for the zero locations.

The signed nature of the residue measure is essential: ordinary probability inequalities for cumulants cannot be invoked. A rigorous sign determination requires interval enclosures of \(M_1,\ldots,M_4\), including the infinite spectral tail, at the already certified switch intervals. Equation (50.2) is an exact reduction, not yet a sign result.


## 51. Related aligned-score covariance: keep it distinct from the curvature Green covariance

The repository also contains a separate aligned-score problem. There, \(a_\psi\) is the minimum of the base score-like function \(\psi_X\), and \(z_*\) is the minimum of \(\ell_Z=(\log f_Z)'\). At \(t_{\rm al}=a_\psi+z_*\), one studies
\[
\psi_T'(t_{\rm al})
=\operatorname{Cov}_{p_*}(\psi_X(U),\ell_Z(t_{\rm al}-U)).
\]
This is not the same covariance as the cumulative-curvature identity
\[
C_\theta(t)=\operatorname{Cov}_{p_{t,\theta}}(S_X(U),S_Z(U))
\]
in Sections 38–43. In particular, \(a_\psi\) is not the maximum point \(a_C\) of a primitive \(S_X\) satisfying \(S_X'=C_X\). The two alignment times must not be identified.

For the aligned-score problem only, fold \(U\) around \(a_\psi\), put \(R=|U-a_\psi|\), and define the even/odd parts \(\phi_e,\phi_o,\chi_e,\chi_o\) of the centered score observables. With the conditional side bias
\[
m(r)=\frac{p_*(a_\psi+r)-p_*(a_\psi-r)}
{p_*(a_\psi+r)+p_*(a_\psi-r)},
\]
the exact law of total covariance is
\[
\boxed{
\begin{aligned}
\psi_T'(t_{\rm al})
={}&\operatorname{Cov}_{R}
(\phi_e+m\phi_o,\chi_e+m\chi_o)\\
&+\mathbb E_R[(1-m^2)\phi_o\chi_o].
\end{aligned}
}
\tag{51.1}
\]
The archived full-spectrum interval certificate for this distinct score-covariance problem gives
\[
\psi_X'''(a_\psi)<0,\qquad C_Z''(z_*)>0,
\]
and
\[
\boxed{
\frac{\psi_X'''(a_\psi)C_Z''(z_*)}{36}
\in[-3.240015088086389352408352281,\,
-3.240015088086389352393634271]\times10^{18}<0.
}
\tag{51.2}
\]
Thus its within-radius odd correction is strictly negative near \(r=0\). The even radial baseline is positive on the common two-branch interval, and the one-branch tail has positive within-tail covariance; the full aligned score covariance still requires comparison with the negative odd correction and the between-region term.

This archived result is reusable for the aligned-score derivative \(\psi_T'(t_{\rm al})\), but it does not establish the sign of the curvature covariance in Sections 38–43. The latter uses \(S_X'=C_X\), \(S_Z'=C_{Z_\theta}(t-\cdot)\), and its extrema are located at the curvature switches, not at the score minima.

The two problems can be studied in parallel, but their variables, alignment points, and covariance observables must remain distinct.


## 52. Scope check for the local asymmetry coefficients

The interval values in ROBIN_ALIGNED_ODD_COVARIANCE_LOCAL_SIGN.md are for the aligned-score observables \(\psi_X\) and \(\ell_Z\), centered at \(a_\psi\) and \(z_*\). They do not enclose \(C_X''(a_C)\) for the primitive-curvature observable \(S_X'=C_X\) used in (47.3), unless a separate exact identity between \(\psi_X\) and \(-S_X\) is established. No such identity is assumed here.

Accordingly, the sign condition
\[
C_X''(a_C)C_{Z_\theta}''(z_\theta)>0
\]
in (47.3) remains an analytic local criterion without a benchmark interval evaluation. The previously certified negative odd correction belongs to the distinct score covariance \(\operatorname{Cov}(\psi_X,\ell_Z)\). This scope separation is necessary to keep the curvature tangency proof logically independent of the aligned-score sign problem.
