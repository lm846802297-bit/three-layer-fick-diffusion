# Robin score-cut covariance: U-shaped split and early-tail dominance criterion

## 1. Exact pairwise covariance

Fix \(t>z_*\), and let
\[
p_t(u)=\frac{F_X(u)f_Z(t-u)}{F_T(t)},\qquad
P_t(a)=\int_0^a p_t(u)\,du.
\]
Put
\[
g_t(u)=\ell_Z(t-u),\qquad \ell_Z=(\log f_Z)'.
\]
For an interior cut \(a\), the score-cut covariance is
\[
H_t(a)=P_t(a)[1-P_t(a)]
\left(\mathbb E[g_t(U)\mid U>a]-\mathbb E[g_t(U)\mid U<a]\right).
\]
Equivalently,
\[
\boxed{
H_t(a)=
\int_a^t\int_0^a
p_t(u)p_t(v)[g_t(u)-g_t(v)]\,dv\,du.
}
\tag{1.1}
\]
This identity makes the source of a possible negative contribution explicit: pairs \(v<a<u\) for which the U-shaped score is larger on the left than on the right.

The Robin curvature theorem says
\[
g_t'(u)=C_Z(t-u)
\begin{cases}
<0,&u<t-z_*,\\
>0,&u>t-z_*.
\end{cases}
\]
Thus \(g_t\) is strictly U-shaped with its unique minimum at
\[
b=t-z_*.
\]

## 2. A two-region decomposition when the cut is on the increasing branch

Assume
\[
b=t-z_*<a<t.
\tag{2.1}
\]
Then \(g_t\) is increasing on \([a,t]\), so
\[
R_a:=\int_a^t p_t(u)[g_t(u)-g_t(a)]\,du>0.
\]
On the left, define \(v_0\in[0,b)\) as follows:
- if \(g_t(0)\le g_t(a)\), set \(v_0=0\);
- if \(g_t(0)>g_t(a)\), let \(v_0\) be the unique solution of \(g_t(v_0)=g_t(a)\) on the decreasing branch \([0,b]\).

Then
\[
g_t(v)>g_t(a)\quad(0<v<v_0),
\]
and
\[
g_t(v)\le g_t(a)\quad(v_0\le v\le a).
\]
Define
\[
L_+=\int_{v_0}^a p_t(v)[g_t(a)-g_t(v)]\,dv\ge0,
\]
\[
L_-=\int_0^{v_0}p_t(v)[g_t(v)-g_t(a)]\,dv\ge0,
\]
and \(P_L=P_t(a)\), \(P_R=1-P_t(a)\). Adding and subtracting \(g_t(a)\) in (1.1) gives the exact decomposition
\[
\boxed{
H_t(a)=P_LR_a+P_R(L_+-L_-).
}
\tag{2.2}
\]
Therefore the cut covariance is positive if and only if
\[
\boxed{
P_LR_a+P_RL_+>P_RL_-.
}
\tag{2.3}
\]
All terms except \(L_-\) are nonnegative. The entire obstruction is the early-\(U\) tail \(0<U<v_0\), where the decreasing branch of the U-shaped score can exceed its value at the cut.

## 3. One-dimensional curvature-integral representations

Since \(g_t'(s)=C_Z(t-s)\), Fubini gives
\[
\boxed{
R_a=\int_a^t[1-P_t(s)]C_Z(t-s)\,ds>0.
}
\tag{3.1}
\]
Likewise,
\[
\boxed{
L_-=\int_0^{v_0}P_t(s)[-C_Z(t-s)]\,ds.
}
\tag{3.2}
\]
For the remaining positive term,
\[
\boxed{
L_+=\int_{v_0}^a
[P_t(s)-P_t(v_0)]C_Z(t-s)\,ds\ge0.
}
\tag{3.3}
\]
The integrand in (3.3) changes sign at \(s=b\), but the full integral is nonnegative by its original representation as \(L_+\).

Thus the desired zero-location sign has been reduced to a competition between:
- a right-side positive curvature integral (3.1);
- a nonnegative left-side recovery integral (3.3);
- an early-tail negative curvature integral (3.2).

This is a one-dimensional formulation with explicit positive probability weights.

## 4. A simple upper bound on the obstruction

For \(0<s\le v_0\), the conditional CDF satisfies
\[
P_t(s)
=\frac1{F_T(t)}
\int_0^sF_X(u)f_Z(t-u)\,du.
\]
Since \(F_X\) is increasing,
\[
\boxed{
P_t(s)\le
\frac{sF_X(v_0)}{F_T(t)}
\sup_{r\in[t-v_0,t]}f_Z(r).
}
\tag{4.1}
\]
Let
\[
C_{\rm early}(t,v_0)
=\sup_{0\le s\le v_0}[-C_Z(t-s)].
\]
Then (3.2) and (4.1) imply
\[
\boxed{
L_-\le
\frac{v_0^2}{2}\,
C_{\rm early}(t,v_0)\,
\frac{F_X(v_0)}{F_T(t)}
\sup_{r\in[t-v_0,t]}f_Z(r).
}
\tag{4.2}
\]
This bound exposes the Robin optical suppression through \(F_X(v_0)\). In the short-time regime,
\[
F_X(v_0)\asymp v_0^{-1/2}
\exp\!\left[-\frac{d_X^2}{4v_0}\right],
\]
so the adverse early-\(U\) contribution has an explicit exponentially small factor as \(v_0\downarrow0\).

A sufficient condition for \(H_t(a)>0\) is therefore
\[
\boxed{
P_LR_a+P_RL_+
>
P_R\frac{v_0^2}{2}\,
C_{\rm early}(t,v_0)
\frac{F_X(v_0)}{F_T(t)}
\sup_{r\in[t-v_0,t]}f_Z(r).
}
\tag{4.3}
\]
The right-hand side can be bounded using the existing Robin optical estimates and spectral residue bounds. The left-hand side can be bounded from below using certified lower envelopes for \(C_Z\), \(1-P_t\), and the conditional mass on \([v_0,a]\) and \([a,t]\).

## 5. Why U-shape alone is insufficient

A U-shaped score does not by itself determine the sign of the cut covariance. For example, let \(g(u)=(u-1)^2\), which has a unique minimum at \(1\), and take a two-point distribution with mass \(1/2\) at \(u=0.1\) and \(1/2\) at \(u=1.2\). At the cut \(a=1.1>1\),
\[
\mathbb E[g(U)\mid U>a]=0.04
<
0.81=\mathbb E[g(U)\mid U<a].
\]
Thus the cut covariance is negative despite the cut lying on the increasing branch.

The Robin proof must use the special conditional weight
\[
p_t(u)\propto F_X(u)f_Z(t-u),
\]
especially the optical suppression of its small-\(u\) tail. No general U-shape argument can replace this model-specific estimate.

## 6. Application to the score turning point

For the base score turning point \(a=u_\psi\), condition (2.1) becomes
\[
t-z_*<u_\psi<t,
\qquad\text{equivalently}\qquad
u_\psi<t<u_\psi+z_*.
\]
The existing exploratory location \(u_\psi\simeq0.01445\) and certified \(z_*\in(0.01102,0.01103)\) identify the relevant interval approximately as
\[
0.01445<t<0.02548.
\]
The endpoints here are only a guide until \(u_\psi\) itself is enclosed by a dedicated interval certificate.

Within this interval, (4.3) is the fixed acceptance criterion for the sign of \(w(P_t(u_\psi))\). Once this sign is established, the Green-transform zero is located relative to the base-score zero. The remaining positive-versus-negative area comparison in the Green pairing must still be completed.

## 7. Current status and next step

Established exactly:
- pairwise representation (1.1);
- U-shaped split (2.2);
- curvature-integral forms (3.1)--(3.3);
- early-tail upper bound (4.2);
- the fact that U-shape alone is insufficient.

Not established:
- a numerical or analytic bound on \(v_0(t)\);
- a uniform lower bound on \(P_LR_a+P_RL_+\);
- a verified comparison (4.3) over the relevant \(t,\theta\) range;
- the final Green pairing sign.

The next calculation should target the early-tail factor \(F_X(v_0)\) and the right-side positive curvature integral \(R_a\), using existing spectral enclosures rather than recomputing the spectrum. No new numerical certificate or sign claim is made in this note.


## 8. An exact first subinterval where the cut covariance is positive

Take a fixed cut \(a>0\) and restrict to
\[
a<t<a+z_*.
\]
Then \(b=t-z_*<a\), so \(g_t(u)=\ell_Z(t-u)\) decreases on \([0,b]\) and increases on \([b,t]\). Define the endpoint score difference
\[
D_0(t)=g_t(0)-g_t(a)
=\ell_Z(t)-\ell_Z(t-a).
\]
Its derivative is
\[
\boxed{
D_0'(t)=\ell_Z'(t)-\ell_Z'(t-a)
=C_Z(t-a)-C_Z(t)>0,
}
\tag{8.1}
\]
because \(0<t-a<z_*<t\), so \(C_Z(t-a)>0\) and \(C_Z(t)<0\).

The optical small-time asymptotic gives
\[
\ell_Z(s)=\frac{d_Z^2}{4s^2}-\frac{3}{2s}+O(s^{-1})
\longrightarrow+\infty,\qquad s\downarrow0.
\]
Hence
\[
D_0(t)\longrightarrow-\infty
\qquad(t\downarrow a).
\]
At the other endpoint,
\[
D_0(t)\longrightarrow
\ell_Z(a+z_*)-\ell_Z(z_*)>0
\qquad(t\uparrow a+z_*),
\]
because \(z_*\) is the unique strict minimum of \(\ell_Z\).

Therefore there is a unique
\[
\boxed{t_0(a)\in(a,a+z_*)}
\]
such that
\[
\ell_Z(t_0)=\ell_Z(t_0-a).
\tag{8.2}
\]
For \(a<t\le t_0(a)\),
\[
g_t(0)\le g_t(a).
\]
Since \(g_t\) decreases and then increases with its only minimum at \(b\), its maximum on \([0,a]\) is attained at one of the endpoints. Thus
\[
g_t(v)\le g_t(a)\quad(0\le v\le a).
\]
On the right, \(g_t\) is strictly increasing, so
\[
g_t(u)>g_t(a)\quad(a<u<t).
\]
Every pair in (1.1) is therefore strictly positive, and we obtain the rigorous result
\[
\boxed{
H_t(a)=w(P_t(a))>0,
\qquad a<t\le t_0(a).
}
\tag{8.3}
\]

This proves the sign of the Green transform at the cut without estimating any conditional means or spectral residues.

### Application to the certified base-score zero

The existing interval certificate gives a unique zero
\[
a=u_\psi\in(0.0144,0.0145)
\]
of \(\psi_X'\) in that interval. Taking this \(a\), equation (8.3) proves
\[
w_{t,\theta=1}(P_{t,1}(u_\psi))>0,
\qquad
u_\psi<t\le t_0(u_\psi),
\]
where \(t_0(u_\psi)\) is the unique solution of
\[
\ell_Z(t_0)=\ell_Z(t_0-u_\psi).
\]
The interval is nonempty and lies strictly below \(u_\psi+z_*\). A numerical enclosure of \(t_0\) is not yet computed.

If the Green transform has its TP2-certified negative-to-positive zero, (8.3) places that zero to the left of \(P_t(u_\psi)\). This determines the ordering of the two sign changes on this first subinterval. The positive-versus-negative area comparison in (4.1) is still required to determine the sign of \(\psi_\theta'\).

For \(t>t_0(a)\), the early endpoint satisfies \(g_t(0)>g_t(a)\); the negative early-\(U\) contribution \(L_-\) is then nonzero and must be controlled by (4.2)--(4.3).


## 9. The adverse-tail endpoint is an involution of the Robin score

The root \(t_0(a)\) from (8.2) has an implicit derivative. Define
\[
D_0(t,a)=\ell_Z(t)-\ell_Z(t-a).
\]
At its unique zero, \(a<t_0(a)<a+z_*\), and
\[
\partial_tD_0=C_Z(t-a)-C_Z(t)>0,\qquad
\partial_aD_0=-C_Z(t-a)<0.
\]
Implicit differentiation therefore gives
\[
\boxed{
t_0'(a)
=\frac{C_Z(t_0-a)}
{C_Z(t_0-a)-C_Z(t_0)}
\in(0,1).
}
\tag{9.1}
\]
Thus \(t_0(a)\) is strictly increasing and 1-Lipschitz. For the certified interval
\[
a=u_\psi\in(0.0144,0.0145),
\]
this yields the rigorous enclosure
\[
t_0(0.0144)<t_0(u_\psi)<t_0(0.0145),
\]
without needing to know the exact value of \(u_\psi\). The two endpoint values still require a scalar root enclosure if a numerical time bracket is desired.

A second useful object is the score-reflection map. The late-time spectral asymptotic gives
\[
\ell_Z(s)\longrightarrow-\rho_2
\quad(s\to\infty),
\]
with approach from below, while \(\ell_Z(s)\to+\infty\) as \(s\downarrow0\). Since \(\ell_Z\) has a strict minimum at \(z_*\) and \(\ell_Z(z_*)<-\rho_2\), there is a unique \(s_-\in(0,z_*)\) such that
\[
\ell_Z(s_-)=-\rho_2.
\]
For \(s\in(s_-,z_*)\), let \(\mathcal R(s)>z_*\) be the unique solution of
\[
\boxed{\ell_Z(\mathcal R(s))=\ell_Z(s).}
\tag{9.2}
\]
Existence and uniqueness follow from strict monotonicity of \(\ell_Z\) on either side of its minimum, with the right branch taking values in \((\ell_Z(z_*),-\rho_2)\). Differentiating (9.2) gives
\[
\boxed{
\mathcal R'(s)
=\frac{\ell_Z'(s)}{\ell_Z'(\mathcal R(s))}
=\frac{C_Z(s)}{C_Z(\mathcal R(s))}<0.
}
\tag{9.3}
\]
Hence the score-reflection map is strictly decreasing.

For \(a<t<a+z_*\), put \(s=t-a\). The adverse-tail endpoint \(v_0\), when positive, is exactly
\[
\boxed{
v_0(t,a)=t-\mathcal R(t-a).
}
\tag{9.4}
\]
Indeed, \(g_t(v_0)=g_t(a)\) is equivalent to
\(\ell_Z(t-v_0)=\ell_Z(t-a)\), and the nontrivial solution lies on the opposite side of the score minimum.

The root \(t_0(a)\) is characterized by
\[
\mathcal R(t_0-a)=t_0.
\]
Consequently:
- \(v_0=0\) for \(a<t\le t_0(a)\);
- \(v_0>0\) for \(t_0(a)<t<a+z_*\);
- \(v_0(t,a)\) is strictly increasing, since
  \[
  \boxed{
  \partial_t v_0(t,a)=1-\mathcal R'(t-a)>1;
  }
  \tag{9.5}
  \]
- \(v_0(t,a)\to a\) as \(t\uparrow a+z_*\).

This gives an exact description of how the adverse early-\(U\) interval is born and grows. It is controlled entirely by the two branches of the Robin score \(\ell_Z\), before any probability weight \(p_t\) is introduced.

### Consequence for the remaining tail estimate

The upper bound (4.2) can now be written with no additional implicit root:
\[
L_-(t,a)\le
\frac{[t-\mathcal R(t-a)]^2}{2}
C_{\rm early}(t,a)
\frac{F_X(t-\mathcal R(t-a))}{F_T(t)}
\sup_{r\in[\mathcal R(t-a),t]}f_Z(r),
\]
whenever \(t_0(a)<t<a+z_*\).

The optical factor is evaluated at the explicit score-reflection point \(v_0=t-\mathcal R(t-a)\). A useful next estimate is a lower bound on \(\mathcal R(s)-z_*\) as \(s\uparrow z_*\), obtained from the local quadratic expansion of \(\ell_Z\) at its strict minimum. This would quantify the rate at which \(v_0\) approaches \(a\) near the end of the first subinterval.

No numerical root solve or interval certificate for \(t_0\), \(\mathcal R\), or \(v_0\) is claimed in this section.


## 10. Local expansion of the score-reflection map near the curvature minimum

The unique zero of \(C_Z\) is simple in the existing certificate, so
\[
\kappa_*:=\ell_Z''(z_*)>0.
\]
Write \(\lambda_*=\ell_Z'''(z_*)\). For \(\delta\downarrow0\), Taylor expansion on the two sides of the minimum gives
\[
\ell_Z(z_*-\delta)
=\ell_Z(z_*)+\frac{\kappa_*}{2}\delta^2
-\frac{\lambda_*}{6}\delta^3+O(\delta^4),
\]
whereas
\[
\ell_Z(z_*+\varepsilon)
=\ell_Z(z_*)+\frac{\kappa_*}{2}\varepsilon^2
+\frac{\lambda_*}{6}\varepsilon^3+O(\varepsilon^4).
\]
Solving equality with \(\varepsilon=\delta+c\delta^2+O(\delta^3)\) yields
\[
\boxed{
\mathcal R(z_*-\delta)
=z_*+\delta-\frac{\lambda_*}{3\kappa_*}\delta^2
+O(\delta^3).
}
\tag{10.1}
\]
Consequently, for fixed \(a\) and \(t=a+z_*-\delta\),
\[
\boxed{
v_0(t,a)
=a-2\delta+\frac{\lambda_*}{3\kappa_*}\delta^2
+O(\delta^3).
}
\tag{10.2}
\]
In particular, the adverse interval approaches its maximal length \(a\) linearly as \(t\uparrow a+z_*\), with leading slope
\[
\frac{\partial v_0}{\partial t}\longrightarrow2.
\]
This sharpens the general inequality \(\partial_t v_0>1\) from (9.5).

The expansion is local and symbolic. To turn it into a quantitative bound on \(L_-\), one would need interval enclosures for \(\kappa_*\), \(\lambda_*\), and a third/fourth-order remainder on a certified neighborhood of \(z_*\). Those derivative enclosures are not part of the current unique-zero certificate.


## 11. A second exact positivity regime: all sufficiently late cuts

Recall
\[
H_t(a)=w(P_t(a)),\qquad
\partial_aH_t(a)=p_t(a)[h_T(t)-\ell_Z(t-a)],
\qquad H_t(0)=0.
\]
The global curvature theorem gives \(C_Z(s)<0\) for \(s>z_*\), hence \(\ell_Z'(s)>0\) there. The first-pole asymptotic gives
\[
\ell_Z(s)\longrightarrow-\rho_2<0.
\]
Since \(\ell_Z\) is strictly increasing to this negative limit,
\[
\boxed{\ell_Z(s)<-\rho_2<0,\qquad s>z_*.}
\tag{11.1}
\]
For any \(t\ge a+z_*\) and every \(u\in[0,a]\),
\[
t-u\ge t-a\ge z_*,
\]
so
\[
\ell_Z(t-u)<0<h_T(t).
\]
Consequently
\[
\partial_uH_t(u)>0\quad(0<u<a),
\]
and \(H_t(0)=0\) yields the exact late-time cut-positivity theorem
\[
\boxed{
H_t(a)=w(P_t(a))>0,\qquad t\ge a+z_*.
}
\tag{11.2}
\]
This result uses only the certified one-zero curvature structure and the first-pole score limit; it requires no numerical estimate of the early-tail contribution.

### 11.1 A more general endpoint-score criterion

For \(t>z_*\), the function
\[
u\longmapsto g_t(u)=\ell_Z(t-u)
\]
is U-shaped on \([0,t]\), with its unique minimum at \(b=t-z_*\). Therefore, on any interval \([0,a]\), its maximum is attained at an endpoint:
\[
\max_{0\le u\le a}g_t(u)
=\max\{\ell_Z(t),\ell_Z(t-a)\}.
\]
It follows that the simple condition
\[
\boxed{
\max\{\ell_Z(t),\ell_Z(t-a)\}<h_T(t)
}
\tag{11.3}
\]
implies
\[
\partial_uH_t(u)>0\quad(0<u<a)
\]
and hence \(H_t(a)>0\).

Equation (11.3) can cover part of the intermediate interval \(t_0(a)<t<a+z_*\), if the endpoint scores can be bounded against \(h_T(t)\). It is a sufficient condition; no claim that it holds throughout that gap is made.

## 12. Combined time coverage for the base-score cut

For the fixed cut \(a=u_\psi\), the earlier endpoint-comparison theorem proves
\[
H_t(u_\psi)>0,\qquad
u_\psi<t\le t_0(u_\psi),
\]
where \(t_0(a)\) is the unique root of
\[
\ell_Z(t_0)=\ell_Z(t_0-a).
\]
The new late-time theorem proves
\[
H_t(u_\psi)>0,\qquad
t\ge u_\psi+z_*.
\]
Thus the only remaining time interval for the sign of the Green transform at the base-score turning point is
\[
\boxed{
t_0(u_\psi)<t<u_\psi+z_*.
}
\tag{12.1}
\]
Its length is strictly less than \(z_*\), and its left endpoint is uniquely defined. The remaining task is to prove the early-tail/positive-side comparison (2.3) only on this finite interval, or to use the endpoint-score criterion (11.3) on a subinterval of it.

This closes the first and late time regimes for the cut-location problem. It does not by itself close the full Green pairing
\[
\psi_\theta'(t)=\int_0^1\Psi'(x)w(x)\,dx;
\]
the positive-versus-negative area comparison remains separate.


## 13. Boundary-density minus size-bias CDF gap

There is a second exact representation of the same cut covariance. Define the two conditional laws
\[
\pi^-_t(du)=\frac{F_X(u)f_Z(t-u)}{F_T(t)}\,du,
\qquad
\pi^0_t(du)=\frac{f_X(u)f_Z(t-u)}{f_T(t)}\,du,
\]
with CDFs \(P^-(a)\) and \(P^0(a)\). Their density ratio is
\[
\boxed{
\frac{d\pi^0_t}{d\pi^-_t}(u)
=\frac{h_X(u)}{h_T(t)}.
}
\tag{13.1}
\]
Also
\[
\mathbb E_{\pi^-_t}[h_X(U)]=h_T(t).
\]
Integration by parts in the score-cut identity gives
\[
\boxed{
H_t(a)
=p_t(a)-h_T(t)[P^0(a)-P^-(a)],
}
\tag{13.2}
\]
where
\[
p_t(a)=\frac{F_X(a)f_Z(t-a)}{F_T(t)}.
\]
Equivalently,
\[
\boxed{
H_t(a)
=p_t(a)
-\operatorname{Cov}_{\pi^-_t}
\left(h_X(U),\mathbf1_{\{U<a\}}\right).
}
\tag{13.3}
\]
Since \(h_X\) is decreasing, the covariance in (13.3) is nonnegative. Thus positivity is exactly the competition between a local boundary density and the CDF gap generated by size-biasing the conditional law toward smaller \(U\).

This representation is equivalent to the Green identity
\[
H_t(a)=\int_0^tK_t(a,u)C_Z(t-u)\,du,
\]
but has a different use: it gives a direct probability bound
\[
\boxed{
P^0(a)-P^-(a)<\frac{p_t(a)}{h_T(t)}
}
\tag{13.4}
\]
as a sufficient and necessary condition for \(H_t(a)>0\).

The two terms in (13.2) are both positive-scale quantities and can be bounded independently by:
- a local lower bound on \(F_X(a)f_Z(t-a)/F_T(t)\);
- an upper bound on the size-bias CDF gap, using the monotone likelihood ratio (13.1).

The late-time theorem (11.2) is a direct analytic way to prove this comparison without separately estimating either term. In the remaining finite gap (12.1), (13.2) is an alternative acceptance criterion to the early-tail decomposition (2.3).
