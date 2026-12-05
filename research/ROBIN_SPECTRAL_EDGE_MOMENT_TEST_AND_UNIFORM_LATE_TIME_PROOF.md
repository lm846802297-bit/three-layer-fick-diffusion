# Robin tail-kernel sign: spectral-edge moment test and uniform late-time positivity

## 1. Setup and exact identities

For \(0\le\theta\le1\), let \(Z_\theta\) be the Lévy interpolation with
\[
\mathbb E e^{-sZ_\theta}=e^{-\theta\phi_Z(s)},\qquad
F_\theta(t)=\Pr(X_c+Z_\theta\le t),\qquad f_\theta=F_\theta'.
\]
Write
\[
h_\theta=\frac{f_\theta}{F_\theta},\qquad
A_\theta=-h_\theta'.
\]
The target is
\[
\Delta(t)=h_X'(t)-h_T'(t)=\int_0^1J_\theta''(t)\,d\theta.
\]

The tail-Lévy representation gives
\[
J_\theta''(t)
=-\int_0^t\Pi_Z(t-x)H_{\theta,t}(x)\,dx,
\tag{1.1}
\]
where
\[
H_{\theta,t}(x)=\frac{F_\theta(x)}{F_\theta(t)}
\left\{[h_\theta(x)-h_\theta(t)]^2
+A_\theta(t)-A_\theta(x)\right\},
\tag{1.2}
\]
and
\[
H_{\theta,t}(0+)=H_{\theta,t}(t-)=0.
\]
The Robin Lévy kernel has the positive spectral representation
\[
\Pi_Z(y)=\int_{\rho_2}^{\infty}e^{-uy}m(u)\,du,
\qquad
m(u)=\sum_{i\ge2}\mathbf1_{[\rho_i,\sigma_i)}(u)\ge0.
\tag{1.3}
\]
The support begins at the first nonempty Robin interval \(\rho_2\).

## 2. Exact exponential-moment identity

Define
\[
R_{u,\theta}(t)
=\mathbb E[e^{-uD_{\theta,t}}],
\qquad
D_{\theta,t}=t-(X_c+Z_\theta)\mid X_c+Z_\theta\le t.
\]
Equivalently,
\[
R_{u,\theta}(t)
=\frac1{F_\theta(t)}
\int_0^t e^{-u(t-x)}f_\theta(x)\,dx.
\tag{2.1}
\]
Differentiating twice in \(t\), using the optical endpoint conditions, gives
\[
R_{u,\theta}''(t)
=\frac{e^{-ut}}{F_\theta(t)}
\int_0^t e^{ux}S_{\theta,t}(x)\,dx,
\]
where \(S_{\theta,t}=F_\theta H_{\theta,t}'\). Integration by parts, with \(H_{\theta,t}(0)=H_{\theta,t}(t)=0\), yields
\[
\boxed{
\mathcal M_{\theta,t}(u)
:=\int_0^t e^{ux}H_{\theta,t}(x)\,dx
=-\frac{e^{ut}}uR_{u,\theta}''(t),
\qquad u>0.
}
\tag{2.2}
\]
Substitution of (1.3) into (1.1) now gives
\[
\boxed{
J_\theta''(t)
=\int_{\rho_2}^{\infty}
\frac{m(u)}uR_{u,\theta}''(t)\,du.
}
\tag{2.3}
\]
This recovers the continuous Lévy interpolation formula directly from the conditional-age primitive.

## 3. A spectral-edge test: one crossing plus one scalar inequality

Assume, for a fixed \((\theta,t)\), that \(H_{\theta,t}\) has exactly one sign change:
\[
H_{\theta,t}(x)\ge0\quad (0<x<c_{\theta,t}),
\qquad
H_{\theta,t}(x)\le0\quad (c_{\theta,t}<x<t),
\tag{3.1}
\]
with both lobes nontrivial.

For any \(u>u_0\), put \(a=e^{(u-u_0)c_{\theta,t}}\). Since
\[
e^{(u-u_0)x}\le a\quad(x<c_{\theta,t}),
\qquad
e^{(u-u_0)x}\ge a\quad(x>c_{\theta,t}),
\]
multiplication by the respective signs of \(H_{\theta,t}\) and integration gives
\[
\boxed{
\mathcal M_{\theta,t}(u)
\le e^{(u-u_0)c_{\theta,t}}
\mathcal M_{\theta,t}(u_0).
}
\tag{3.2}
\]
Consequently, if
\[
R_{\rho_2,\theta}''(t)\ge0,
\tag{3.3}
\]
then \(\mathcal M_{\theta,t}(\rho_2)\le0\), and (3.2) implies
\[
\mathcal M_{\theta,t}(u)\le0
\quad\text{for every }u\ge\rho_2.
\]
Equation (1.3) therefore gives
\[
\boxed{J_\theta''(t)\ge0.}
\tag{3.4}
\]
The inequality is strict if (3.3) is strict, or if equality holds at the spectral edge while the two sign lobes are strict and \(m\) has positive measure above \(\rho_2\).

Thus the entire infinite spectral integral can, conditionally on a one-crossing theorem, be controlled by the single first-edge quantity \(R_{\rho_2,\theta}''(t)\).

### 3.1 The one-crossing condition in terms of the decay rate of \(A_\theta\)

Suppose \(A_\theta=-h_\theta'>0\) is strictly decreasing, and define
\[
\Lambda_\theta(x)
=-\frac{A_\theta'(x)}{A_\theta(x)}
=\frac{h_\theta''(x)}{A_\theta(x)}.
\]
Then
\[
h_\theta(x)-h_\theta(t)=\int_x^tA_\theta(s)\,ds,
\qquad
A_\theta(x)-A_\theta(t)=\int_x^t\Lambda_\theta(s)A_\theta(s)\,ds.
\]
The derivative condition for
\[
\Xi_{\theta,t}(x)
=\frac{[h_\theta(x)-h_\theta(t)]^2}
{A_\theta(x)-A_\theta(t)}
\]
to be negative is exactly
\[
\boxed{
2\int_x^t\Lambda_\theta(s)A_\theta(s)\,ds
>
\Lambda_\theta(x)\int_x^tA_\theta(s)\,ds.
}
\tag{3.5}
\]
Equivalently, the \(A_\theta\)-weighted future average of the logarithmic decay rate \(\Lambda_\theta\) must exceed half its value at the left endpoint.

A simple, stronger sufficient condition is
\[
\Lambda_\theta(s)\ge\frac12\Lambda_\theta(x)
\quad\text{for all }s\in[x,t].
\]
The short-time optical profile \(A_\theta(x)\sim C_\theta x^{-3}\) gives
\[
\Lambda_\theta(x)\sim\frac3x.
\]
For this power-law model the weighted average in (3.5) is
\[
\frac{\int_x^t(3/s)Cs^{-3}\,ds}{\int_x^tCs^{-3}\,ds}
=
2\,\frac{x^{-3}-t^{-3}}{x^{-2}-t^{-2}}
>
\frac{3}{2x}
=\frac12\Lambda_\theta(x).
\]
The late-time one-pole profile \(A_\theta(x)\sim C_\theta e^{-\eta_2x}\) gives \(\Lambda_\theta\sim\eta_2\), for which (3.5) is also strict. The unresolved part of this route is the finite intermediate-time control of the weighted future average.

## 4. A differential test for the first-edge convexity

The function \(R=R_{u,\theta}\) satisfies the exact ODE
\[
R'=h_\theta-(u+h_\theta)R.
\tag{4.1}
\]
Differentiating,
\[
R''=[(u+h_\theta)^2+A_\theta]R
-[h_\theta(u+h_\theta)+A_\theta].
\tag{4.2}
\]
Let \(Q=R''\). A further derivative gives
\[
Q'=h_\theta''(1-R)+2A_\theta R'-(u+h_\theta)Q.
\]
At any zero of \(Q\), (4.2) gives
\[
1-R=\frac{u(u+h_\theta)}{(u+h_\theta)^2+A_\theta},
\qquad
R'=-\frac{uA_\theta}{(u+h_\theta)^2+A_\theta}.
\]
Hence the derivative at every zero is exactly
\[
\boxed{
Q'(t)\big|_{Q(t)=0}
=
\frac{u\{(u+h_\theta(t))h_\theta''(t)-2A_\theta(t)^2\}}
{(u+h_\theta(t))^2+A_\theta(t)}.
}
\tag{4.3}
\]
Therefore, on any interval where
\[
\boxed{
(u+h_\theta)h_\theta''>2A_\theta^2,
}
\tag{4.4}
\]
every zero of \(R_{u,\theta}''\) is an upward crossing. In particular, there can be at most one zero on that interval.

There is a useful sufficient condition for (4.4). If \(h_\theta\) is log-convex, write
\[
a_\theta=-\frac{h_\theta'}{h_\theta}
=\frac{A_\theta}{h_\theta}.
\]
Log-convexity gives \(a_\theta'\le0\), and
\[
h_\theta''=(a_\theta^2-a_\theta')h_\theta
\ge a_\theta^2h_\theta.
\]
Consequently
\[
(u+h_\theta)h_\theta''-2A_\theta^2
\ge a_\theta^2h_\theta(u-h_\theta).
\]
Thus
\[
\boxed{
h_\theta\text{ log-convex and }h_\theta(t)<u
\quad\Longrightarrow\quad
(u+h_\theta)h_\theta''>2A_\theta^2.
}
\tag{4.5}
\]
For the first spectral edge \(u=\rho_2\), this would give an upward-crossing theorem after \(h_\theta\) has fallen below \(\rho_2\), provided log-convexity of \(h_\theta\) is established there. This log-convexity is a sufficient hypothesis, not an established global Robin property.

## 5. Uniform late-time positivity for the whole Lévy interpolation

This section closes the late-time region directly in the continuous interpolation representation.

Let
\[
\eta=\eta_2=\lambda_3-c.
\]
The Robin spectral ordering gives
\[
0<\eta<\rho_2.
\]
The first-pole expansion of the \(X_c\) density is
\[
f_X^{(k)}(t)
=(-\eta)^kB_Xe^{-\eta t}
+O(e^{-(\eta+\delta)t}),
\qquad k=0,1,2,
\tag{5.1}
\]
for some \(B_X>0\) and any sufficiently small
\[
0<\delta<\min\{\eta_3-\eta,\rho_2-\eta\}.
\]
Since
\[
\sup_{0\le\theta\le1}
\mathbb E e^{(\eta+\delta)Z_\theta}<\infty,
\]
convolution with \(Z_\theta\) preserves this expansion uniformly:
\[
\boxed{
f_\theta^{(k)}(t)
=(-\eta)^kB_\theta e^{-\eta t}
+O(e^{-(\eta+\delta)t}),
\qquad
B_\theta=B_X\mathbb E e^{\eta Z_\theta},
}
\tag{5.2}
\]
where the error is uniform in \(\theta\in[0,1]\), and
\[
0<B_X\le B_\theta\le
B_X\mathbb E e^{\eta Z_1}<\infty.
\]
The coefficient is explicit:
\[
\boxed{
B_\theta=B_XM^\theta,\qquad
M=\mathbb E e^{\eta Z_1}
=\widehat f_Z(-\eta)
=\prod_{i\ge2}
\frac{1-\eta/\sigma_i}{1-\eta/\rho_i}>1.
}
\tag{5.2a}
\]
The product converges because \(\eta<\rho_2\) and the Robin spectral gaps have the established high-frequency summability.

In particular,
\[
F_\theta(t)=1+O(e^{-\eta t}),\quad
h_\theta(t)=B_\theta e^{-\eta t}(1+O(e^{-\delta_1t})),
\quad
A_\theta(t)=\eta B_\theta e^{-\eta t}(1+O(e^{-\delta_1t}))
\tag{5.3}
\]
for some \(\delta_1>0\), uniformly in \(\theta\).

Define
\[
I_{u,\theta}(t)
=\int_0^t e^{-u(t-x)}f_\theta(x)\,dx.
\]
The endpoint conditions \(f_\theta(0+)=f_\theta'(0+)=0\) imply
\[
I_{u,\theta}^{(k)}(t)
=\int_0^t e^{-u(t-x)}f_\theta^{(k)}(x)\,dx,
\qquad k=0,1,2.
\]
For \(u\ge\rho_2>\eta+\delta\), (5.2) therefore yields the uniform expansions
\[
\boxed{
I_{u,\theta}^{(k)}(t)
=
\frac{(-\eta)^kB_\theta}{u-\eta}e^{-\eta t}
\left(1+O(e^{-\delta_2t})\right),
\qquad k=0,1,2,
}
\tag{5.4}
\]
where the error is uniform over all \(\theta\in[0,1]\) and \(u\ge\rho_2\). The uniformity follows from
\[
\sup_{u\ge\rho_2}\frac{u-\eta}{u-\eta-\delta}
=\frac{\rho_2-\eta}{\rho_2-\eta-\delta}<\infty.
\]

Since \(R_{u,\theta}=I_{u,\theta}/F_\theta\),
\[
R_{u,\theta}''
=
\frac{I_{u,\theta}''}{F_\theta}
-2h_\theta\frac{I_{u,\theta}'}{F_\theta}
+(h_\theta^2+A_\theta)R_{u,\theta}.
\]
The first term is of order \(e^{-\eta t}/(u-\eta)\), while the last two are of order \(e^{-2\eta t}/(u-\eta)\). Therefore
\[
\boxed{
R_{u,\theta}''(t)
=
\frac{\eta^2B_\theta}{u-\eta}e^{-\eta t}
\left(1+O(e^{-\delta_3t})\right)>0
}
\tag{5.5}
\]
for all \(u\ge\rho_2\), \(\theta\in[0,1]\), and all sufficiently large \(t\). The error is uniform in both \(u\) and \(\theta\).

Substituting into (2.3),
\[
J_\theta''(t)
=
\eta^2B_\theta e^{-\eta t}
\left[
\int_{\rho_2}^\infty
\frac{m(u)}{u(u-\eta)}\,du
\right]
(1+O(e^{-\delta_3t}))>0.
\]
The spectral integral is finite because \(m(u)=O(\sqrt u)\) at infinity, and strictly positive because the first Robin interval \([\rho_2,\sigma_2)\) is nonempty. Integration in \(\theta\) gives
\[
\Delta(t)\sim
\eta^2B_Xe^{-\eta t}
\left(\int_0^1M^\theta\,d\theta\right)
\left(\int_{\rho_2}^\infty\frac{m(u)}{u(u-\eta)}\,du\right).
\]
The two factors simplify exactly:
\[
\int_0^1M^\theta\,d\theta=\frac{M-1}{\log M},
\]
and, by the Lévy representation and Tonelli,
\[
\log M
=\int_0^\infty(e^{\eta x}-1)\Pi_Z(x)\,dx
=\eta\int_{\rho_2}^\infty\frac{m(u)}{u(u-\eta)}\,du.
\]
Consequently
\[
\boxed{
\Delta(t)\sim
\eta B_X(M-1)e^{-\eta t}>0.
}
\tag{5.6}
\]
This exactly reproduces the known first-pole late-time coefficient, now obtained by integrating the uniformly positive \(R_{u,\theta}''\) over the entire continuous spectral family. In particular,
\[
\boxed{\Delta(t)>0\quad\text{for all sufficiently large }t.}
\tag{5.7}
\]

## 6. Research status and next target

Established in this note:

1. The exponential moment of \(H_{\theta,t}\) is exactly \(-e^{ut}R_{u,\theta}''/u\).
2. Under a one-crossing hypothesis for \(H_{\theta,t}\), positivity of the first-edge curvature \(R_{\rho_2,\theta}''\) controls the entire infinite Robin spectral integral.
3. The one-crossing condition is reduced to the weighted future-average inequality (3.5) for the logarithmic decay rate of \(A_\theta\).
4. The zero-crossing derivative of \(R_{u,\theta}''\) is given exactly by (4.3).
5. The late-time region is strictly positive uniformly in the interpolation parameter and in all spectral rates \(u\ge\rho_2\).

Still open:

- Prove (3.5) for the intermediate-time Robin family, or establish a different sign-variation theorem for \(H_{\theta,t}\).
- Prove \(R_{\rho_2,\theta}''(t)\ge0\) on the required intermediate interval. Equation (4.3) gives a possible uniqueness criterion; (4.5) is one sufficient route if its log-convexity hypothesis can be proved on the relevant interval.
- Combine these results with the already established short-time estimate to close the full time axis.

No new spectrum was computed, no time-grid scan was performed, and no unverified numerical threshold is asserted.


## 7. Updated connection to the direct score-shape result

The fixed \(\kappa=4\) base density \(f_X\) now has a certified score shape:
\[
q_X''>0\quad(0<t\le0.0231),\qquad
q_X'>0\quad(t\ge0.0231),\qquad q_X(0.0231)<0.
\]
Hence the base reverse hazard satisfies \(h_X''\ge0\). This supplies the \(\theta=0\) endpoint information for the interpolation problem.

It does not transfer automatically to \(\theta>0\). The conditional score transport still contains
\[
3\operatorname{Cov}_{\pi^0}(q_X,q_X')
+\kappa_{3,\pi^0}(q_X),
\]
and the first-edge crossing still requires a uniform sign for the compensated expression
\[
(\rho_2+h_\theta)\psi_\theta'
+2A_\theta h_\theta(\rho_2+\ell_\theta).
\]
The short-time Brascamp--Lieb route already proves \(\Delta>0\) through \(z_*<0.01103\). The spectral-edge route should now focus on the remaining \(t>z_*\) interval and connect to the uniform late-time positivity result in Section 5.


## 7. New exponential-moment diagnostic for the first edge

The conditional-age exponential moment
\[
M_\theta(u,t)=\int_0^t e^{ux}H_{\theta,t}(x)\,dx
\]
satisfies
\[
M_\theta(u,t)=-\frac{e^{ut}}uR_{u,\theta}''(t).
\]
Therefore the exponential-tilt scalar inequality at \(u=\rho_2\) is exactly the first-edge condition \(R_{\rho_2,\theta}''(t)>0\), already used in Sections 2–4.

For the frozen \(\kappa=4\), \(\theta=1\) benchmark, finite residue calculations give:
\[
t_{\rm edge}^{(400)}=0.0176533967815958445,
\]
\[
t_{\rm edge}^{(800)}=0.01767216928739081871047\ldots.
\]
At \(N=800\), the normalized scalar ratio \(Q_1(t)\) is below one at \(t=0.01103,0.014,0.016,0.017,0.01765\), and above one at \(t=0.018,0.020,0.0231,0.025\). In particular,
\[
Q_1(0.0231)\simeq1.01056804,\qquad
Q_1(0.025)\simeq1.01637280.
\]
The criterion is effective on the upper part of the theorem window but fails for \(\theta=1\) below the finite-mode edge near \(0.01767217\).

Exploratory finite-transfer-product inversions place the corresponding first-edge crossing for \(\theta=1/2\) between \(0.0140\) and \(0.0142\), and for \(\theta=3/4\) between \(0.0150\) and \(0.0160\). This suggests an increasing edge-time curve in \(\theta\); no monotonicity theorem is claimed.

The exact source, inputs, finite-mode outputs and provenance are archived in the robin_first_edge_exponential_tilt_* files. The roots and residues used here are finite-mode exploratory data, not outward interval enclosures.

## 8. Updated remaining target

The first-edge condition can certify \(J_\theta''(t)\ge0\) once \(R_{\rho_2,\theta}''(t)\ge0\), using the theorem-window single-crossing property of \(H_{\theta,t}\). It does not by itself close the whole bridge beginning at \(t=0.01103\), because the \(\theta=1\) first-edge curvature remains negative up to approximately \(0.01767217\) in the 800-mode diagnostic.

The next task is therefore one of:
1. prove a uniform monotonicity or comparison theorem for the first-edge zero curve \(t_{\rm edge}(\theta)\), then isolate the residual high-\(\theta\) wedge; or
2. directly control the \(\theta\)-averaged weighted spectral integral on that wedge, retaining the positive high-rate spectral contribution when \(M_\theta(\rho_2,t)>0\).

The full capture-rate unimodality theorem remains open.


## 9. Two-band reduction of the remaining weighted spectral integral

A stronger route is now available than requiring the first-edge curvature \(Q_{\rho_2,\theta}\) to be positive. The exact band decomposition is
\[
J_\theta''(t)=\sum_{j\ge2}
B_j(\theta,t),\qquad
B_j=\int_{\rho_j}^{\sigma_j}\frac{Q_{u,\theta}(t)}u\,du.
\]
The theorem-window single-crossing property of \(H_{\theta,t}\) implies that \(Q_{u,\theta}\) has at most one negative-to-positive sign change as \(u\) increases. Therefore
\[
Q_{\rho_3,\theta}(t)>0
\Longrightarrow
Q_{u,\theta}(t)>0\quad(u\ge\rho_3),
\]
so every band \(j\ge3\) contributes nonnegatively. It is sufficient to prove only
\[
\boxed{
Q_{\rho_3,\theta}(t)>0,\qquad
B_2(\theta,t)+B_3(\theta,t)>0.
}
\]
This allows the first band to be negative and uses the second band to compensate it; the infinite spectral tail is then controlled by the one-crossing sign propagation.

For the frozen \(\kappa=4,\theta=1\) benchmark, the \(N=800\), 24-point Gauss-Legendre calculation on 201 time points in \([0.01103,0.025]\) gives the minima:
\[
\begin{aligned}
\min B_2&=-368.99334097,\\
\min B_3&=1200.40896184,\\
\min(B_2+B_3)&=1572.14931653,\\
\min Q_{\rho_3,1}&=374.06605322.
\end{aligned}
\]
The minima occur at \(t=0.01103,0.025,0.025,0.01103\), respectively. The \(N=400\) calculation gives \(\min(B_2+B_3)=1570.24960807\) and \(\min Q_{\rho_3,1}=381.02406812\). These are finite-mode grid diagnostics, not continuous interval certificates.

The exact reduction and source/input/output files are archived in ROBIN_TWO_BAND_SPECTRAL_BRIDGE_REDUCTION.md and robin_theta1_two_band_bridge_*.

The remaining continuous target is now finite:
\[
Q_{\rho_3,\theta}(t)>0,\qquad
B_2(\theta,t)+B_3(\theta,t)>0
\]
uniformly for \(\theta\in[0,1]\), \(0.01103\le t\le0.025\). Once certified, the higher infinite spectral bands are automatically nonnegative.


## 10. Scalar lobe comparison for the two-band bridge

The two-band criterion can be reduced further without integrating \(Q_{u,\theta}\) over either band. Let \(x_0\) be the unique zero of \(H_{\theta,t}\), \(\delta=t-x_0\), and
\[
G(u)=e^{-ux_0}M_\theta(u,t).
\]
The one-crossing sign pattern gives \(G'(u)<0\) for every \(u\). Therefore
\[
B_2\ge
-\frac{[-Q_{\rho_2,\theta}(t)]_+}{\rho_2\delta}
\left(1-e^{-(\sigma_2-\rho_2)\delta}\right),
\]
while, for any \(u_0\in[\rho_3,\sigma_3]\) and \(Q_{\rho_3,\theta}>0\),
\[
B_3\ge
\frac{Q_{u_0,\theta}(t)}{u_0\delta}
\left(1-e^{-(\sigma_3-u_0)\delta}\right).
\]
Thus a scalar lower bound for \(J_\theta''\) is obtained from \(Q_{\rho_2}\), \(Q_{u_0}\), and the crossing location \(x_0\).

A fixed cutoff \(\epsilon\) can remove the moving root: if \(H_{\theta,t}(\epsilon)<0\), then \(x_0<\epsilon\) and \(t-\epsilon<\delta<t\). Since \((1-e^{-a\delta})/\delta\) decreases in \(\delta\), it is sufficient to prove
\[
\begin{aligned}
&\frac{Q_{u_0,\theta}(t)}{u_0t}
\left(1-e^{-(\sigma_3-u_0)t}\right)\\
&\quad-
\frac{[-Q_{\rho_2,\theta}(t)]_+}{\rho_2(t-\epsilon)}
\left(1-e^{-(\sigma_2-\rho_2)(t-\epsilon)}\right)>0.
\end{aligned}
\]
The fixed cutoff and this scalar margin are the next preferred continuous-certification targets. They avoid direct quadrature over the two spectral bands and avoid interval Newton tracking of the moving crossing point.
