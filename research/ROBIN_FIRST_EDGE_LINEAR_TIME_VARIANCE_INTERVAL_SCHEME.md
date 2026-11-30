# Linear-time variance certificate and shared interval partition for the theta=1 first edge

## 1. The bin-pair lower bound is an exact O(n) sum

Let \(q_X\) be decreasing on \([0,t]\), partition
\[
0=x_0<x_1<\cdots<x_n=t,\qquad I_i=[x_{i-1},x_i],
\]
and let \(p_i=\pi^0_t(I_i)\). Define the certified endpoint bounds
\[
\underline q_i\le q_X(u)\le\overline q_i
\quad (u\in I_i),
\]
with the monotone choices
\[
\underline q_i=q_X(x_i),\qquad
\overline q_i=q_X(x_{i-1}).
\]
Then for \(i<j\),
\[
q_X(U_i)-q_X(U_j)
\ge\underline q_i-\overline q_j>0.
\]
The independent-copy variance identity gives
\[
\operatorname{Var}_{\pi^0}(q_X)
\ge\sum_{i<j}p_ip_j(\underline q_i-\overline q_j)^2.
\tag{1}
\]

The double sum need not be evaluated in \(O(n^2)\). Define suffix moments
\[
P_i=\sum_{j>i}p_j,\quad
S_i=\sum_{j>i}p_j\overline q_j,\quad
T_i=\sum_{j>i}p_j\overline q_j^2.
\]
Then
\[
\boxed{
V_{\rm bin}
=\sum_{i=1}^{n-1}p_i
\left(\underline q_i^2P_i-2\underline q_iS_i+T_i\right).
}
\tag{2}
\]
All suffix moments are computed by one reverse pass, so the lower bound is \(O(n)\). This is the exact algebraic expression that should be interval-evaluated; interval summation of the nonnegative pair terms avoids dependency loss from the expanded suffix expression if needed.

## 2. Interval version

For each bin, compute outward enclosures
\[
p_i\in[\underline p_i,\overline p_i],\quad
\underline q_i\in[\underline a_i,\overline a_i],\quad
\overline q_i\in[\underline b_i,\overline b_i].
\]
The endpoint score gap has the lower enclosure
\[
d_{ij}^{\rm lo}=\underline a_i-\overline b_j.
\]
Whenever \(d_{ij}^{\rm lo}>0\), a rigorous variance lower bound is
\[
\boxed{
V_{\rm bin}^{\rm lo}
=\sum_{i<j}\underline p_i\underline p_j
(d_{ij}^{\rm lo})^2.
}
\tag{3}
\]
This can be accumulated using suffix interval moments or in blocks. Every summand is nonnegative and the lower endpoint is rounded down.

The bin masses are not obtained from pointwise quadrature estimates. They must be enclosed by an interval quadrature rule with a certified remainder, or by a Taylor-model/interval Gauss rule. The same interval density
\[
w_t(u)=\frac{f_X(u)f_Z(t-u)}{f_T(t)}
\]
is used for all \(p_i\) and the curvature integral.

## 3. Shared partition and error budget

Use a compact partition
\[
[\varepsilon,t-\varepsilon]
=\bigcup_{i=1}^n I_i
\]
and separate endpoint intervals \((0,\varepsilon)\) and \((t-\varepsilon,t)\).

On each compact bin, enclose simultaneously:
\[
p_i=\int_{I_i}w_t(u)\,du,
\]
\[
J_i=\int_{I_i}w_t(u)C_X(u)\,du,
\]
\[
q_X(x_i),\quad q_X(x_{i-1}).
\]
Then
\[
I_X^{\rm up}
=\sum_i J_i^{\rm up}
+J_{\rm left}^{\rm up}
+J_{\rm right}^{\rm up}.
\]
The variance lower bound uses only the compact-bin masses. All omitted cross-bin pairs, including pairs involving endpoint intervals, are nonnegative and may be dropped. Thus endpoint intervals need an upper bound for \(I_X\), but no probability-mass lower bound for the variance estimate.

The final margin is evaluated directly as
\[
\boxed{
\mathfrak M^{\rm lo}
=V_{\rm bin}^{\rm lo}
-I_X^{\rm up}
+\Gamma_{\rho_2,1}^{\rm lo}.
}
\tag{4}
\]
This single expression should be accumulated with outward rounding, rather than subtracting separately rounded decimal summaries.

## 4. First-edge root enclosure on the same time box

Let
\[
I_{\rho_2}(t)=\int_0^t f_X(u)K_{\rho_2}(t-u)\,du,
\qquad R_{\rho_2}=I_{\rho_2}/F_T.
\]
The root function is
\[
Q(t)=[(\rho_2+h_T)^2+A_T]R_{\rho_2}
-[h_T(\rho_2+h_T)+A_T].
\]
For a candidate time interval \(T=[t_-,t_+]\), evaluate \(Q(T)\) by interval convolution. A strict sign at both endpoints isolates at least one root. To prove uniqueness within \(T\), use interval Newton:
\[
N(T)=m-\frac{Q(m)}{Q'(T)}.
\]
If \(0\notin Q'(T)\) and \(N(T)\subset\operatorname{int}(T)\), the root is unique. The derivative \(Q'\) can be obtained by differentiating the exact first-order equation
\[
R'=h_T-(\rho_2+h_T)R
\]
and the interval convolution formulas for \(h_T,A_T\).

The global uniqueness of the first-edge root is a separate step: it requires a sign exclusion outside \(T\), or a previously proved one-crossing theorem. A local interval-Newton box alone does not establish global uniqueness.

## 5. Endpoint kernels

The direct convolution formulas avoid the T-residue product but still require stable X and Z evaluations. The short-time reflection certificate supplies
\[
f_Z(t)=f_0(t)[1+\varepsilon(t)]
\]
with explicit derivative bounds for \(\varepsilon\) on \(0<t\le0.0015\). Use this representation for \(t-u\le0.0015\), and the interval spectral expansion for the compact interior. The analogous X short-time reflection formula handles \(u\le\varepsilon\).

For \(K_{\rho_2}\), do not sum the individual spectral modes in absolute value near zero. Either convolve the reflection representation directly or use
\[
K_\rho(w)=e^{-\rho w}\int_0^w e^{\rho v}f_Z(v)\,dv
\]
with interval integration of the positive density. This preserves the cancellation at \(w=0\).

## 6. Fixed acceptance checks

The theta=1 stage passes only if all of the following hold:

1. The interval-Newton enclosure contains exactly one zero of \(Q\) in the selected time box.
2. Every compact-bin probability mass has a positive outward lower bound.
3. Every monotone score gap used in (3) has a positive outward lower bound.
4. Both optical endpoint contributions to \(I_X\) have outward upper bounds.
5. The final interval in (4) has strictly positive lower endpoint.

The finite-mode margin is a guide for box selection only. No numerical value is promoted to a certificate until these five checks pass.


For interval Newton, the derivative is available without differentiating the quotient formula numerically. From
\[
R'=h-(\rho+h)R,\qquad h'=-A,
\]
one obtains
\[
\boxed{
Q'=R'''=h''(1-R)+2A R'-(\rho+h)Q.
}
\]
Here \(h''\) is enclosed from \(f_T,f_T',f_T'',f_T'''\) and \(F_T\); the third convolution derivative is
\[
f_T'''(t)=\int_0^t f_X'''(u)f_Z(t-u)\,du
+f_X''(0+)f_Z(t)+f_X'(0+)f_Z'(t)+f_X(0+)f_Z''(t).
\]
The reflection asymptotics give the vanishing boundary terms for this benchmark. This specifies the derivative data needed by the interval-Newton step.

# Corrected derivative budget for interval Newton at the first spectral edge

The first-edge ratio obeys
\[
R' = h-(\rho+h)R,\qquad h'=-A.
\]
Its second derivative is
\[
Q:=R''=[(\rho+h)^2+A]R-[h(\rho+h)+A].
\]
Differentiating this exact identity gives
\[
\boxed{
Q'=R'''=h''(1-R)+2AR'-(\rho+h)Q.
}
\tag{1}
\]
The factor \(2AR'\) is important: it comes from differentiating both \(-A(1-R)\) and \(-(\rho+h)R'\), using \((\rho+h)'=-A\).

Now
\[
h=\frac fF,\qquad F'=f,
\]
so
\[
h'=\frac{f'}F-\frac{f^2}{F^2},
\]
and
\[
\boxed{
h''=\frac{f''}F-\frac{3ff'}{F^2}+\frac{2f^3}{F^3}.
}
\tag{2}
\]
Therefore \(Q'\) requires only \(f_T,f_T',f_T'',F_T\), not \(f_T'''\).

Combined with the direct convolution formulas,
\[
f_T^{(k)}(t)=\int_0^t f_X^{(k)}(u)f_Z(t-u)\,du,
\quad k=0,1,2,
\]
the interval-Newton step needs only the same X-Z convolution derivative order already used to evaluate \(Q\). There is no need to construct a third derivative spectral tail.

For a time interval \(T\), if \(0\notin Q'(T)\), interval Newton gives
\[
N(T)=m-\frac{Q(m)}{Q'(T)}.
\]
If \(N(T)\subset\operatorname{int}(T)\), the root in \(T\) is unique.

The exact identities above pass an independent SymPy check. This corrects the derivative-budget statement in the earlier interval scheme: \(h''\) is enclosed from \(f_T,f_T',f_T'',F_T\), not from \(f_T'''\).
