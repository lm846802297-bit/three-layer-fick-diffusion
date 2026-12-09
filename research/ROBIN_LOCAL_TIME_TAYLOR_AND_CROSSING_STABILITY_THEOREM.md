# Local-time Taylor bounds and quantitative stability of capture-crossing times

## 1. Boundary-local-time representation

Fix the layered reflected diffusion, its initial point, and the left Robin reactivity \(\kappa_L>0\). Let \(L_t^L,L_t^R\) be the boundary local times, normalized so that independent unit exponential thresholds \(E_L,E_R\) produce Robin killing at
\[
\kappa_LL_t^L=E_L,\qquad \kappa_RL_t^R=E_R.
\]
Let \(T_L\) be the left killing time in the absence of right killing. It depends on the reflected path and \(E_L\), and is independent of \(\kappa_R\). For fixed \(t>0\), set
\[
Y_t=L^R_{t\wedge T_L},\qquad
Z=L^R_{T_L}.
\]
Conditioning on the reflected path and the left threshold gives
\[
\boxed{
A_R(t;\kappa_R)=\mathbb E[1-e^{-\kappa_RY_t}],
\qquad
A_L(t;\kappa_R)=
\mathbb E[\mathbf1_{\{T_L\le t\}}e^{-\kappa_RZ}].
}
\tag{1.1}
\]
Hence
\[
\Delta(t;\kappa_R)
=\mathbb E[\mathbf1_{\{T_L\le t\}}e^{-\kappa_RZ}]
-\mathbb E[1-e^{-\kappa_RY_t}].
\tag{1.2}
\]

### 1.1 Exact normalization of the boundary local time

Let \(X_t\) be the conservative reflected diffusion associated with the Neumann Dirichlet form
\[
\mathcal E_0(u,v)=\int_0^1D(x)u'(x)v'(x)\,dx
\]
on \(L^2(0,1)\). Normalize its boundary local times \(L^L,L^R\) to have Revuz measures \(\delta_0,\delta_1\), respectively, relative to Lebesgue measure. The Robin Feynman--Kac multiplicative functional
\[
\exp[-\kappa_LL_t^L-\kappa_RL_t^R]
\]
then has associated quadratic form
\[
\mathcal E_{\boldsymbol\kappa}(u,v)
=\mathcal E_0(u,v)
+\kappa_Lu(0)v(0)+\kappa_Ru(1)v(1).
\]
Integration by parts identifies its operator with \(H=-(Du')'\), continuity of \(u\) and \(Du'\) at the internal interfaces, and the exterior conditions
\[
D(0)u'(0)=\kappa_Lu(0),\qquad
D(1)u'(1)=-\kappa_Ru(1).
\]
Thus the threshold convention in (1.1) uses exactly the Robin coefficients in the Fick--Robin boundary flux law, with no additional diffusivity factor. Independent unit exponential thresholds \(E_L,E_R\) are the standard exponential-clock representation of the same multiplicative functional.

## 2. All-order derivative theorem

**Theorem 1 (all-order Robin response and derivative bound).** For every integer \(n\ge1\), every \(t>0\), and every \(\kappa_R>0\),
\[
\boxed{
\partial_{\kappa_R}^{\,n}\Delta(t;\kappa_R)
=(-1)^n\left\{
\mathbb E[\mathbf1_{\{T_L\le t\}}Z^ne^{-\kappa_RZ}]
+\mathbb E[Y_t^ne^{-\kappa_RY_t}]
\right\}.
}
\tag{2.1}
\]
In particular,
\[
\boxed{
(-1)^n\partial_{\kappa_R}^{\,n}\Delta(t;\kappa_R)>0.
}
\tag{2.2}
\]
Moreover,
\[
\boxed{
\left|\partial_{\kappa_R}^{\,n}\Delta(t;\kappa_R)\right|
\le
2\left(\frac{n}{e\kappa_R}\right)^n.
}
\tag{2.3}
\]

### Proof

Differentiate (1.2) under the expectation. For every fixed \(n\), the map \(x\mapsto x^ne^{-\kappa_Rx}\) is bounded on \([0,\infty)\), so dominated differentiation is valid. This gives (2.1). The second expectation is strictly positive because the reflected diffusion has positive probability of accumulating positive right local time before \(t\wedge T_L\). Thus (2.2) follows.

Finally,
\[
\sup_{x\ge0}x^ne^{-\kappa_Rx}
=\left(\frac{n}{e\kappa_R}\right)^n.
\]
Each expectation in (2.1) is bounded by this supremum, proving (2.3). \(\square\)

The sign pattern means that \(\Delta(t;\cdot)\) is strictly decreasing and strictly convex in the right reactivity, with alternating derivatives at every order. The corresponding left-reactivity statement has the opposite sign pattern.

## 3. Explicit Taylor remainder

Let \(\kappa,\kappa+\delta>0\), and put
\[
\kappa_{\min}=\min(\kappa,\kappa+\delta).
\]
Taylor's formula with integral remainder gives
\[
\Delta(t;\kappa+\delta)
=\sum_{j=0}^{N-1}
\frac{\delta^j}{j!}\partial_\kappa^j\Delta(t;\kappa)
+R_N,
\]
where
\[
R_N=\frac{\delta^N}{(N-1)!}
\int_0^1(1-s)^{N-1}
\partial_\kappa^N\Delta(t;\kappa+s\delta)\,ds.
\]
Using (2.3) and
\[
\int_0^1(1-s)^{N-1}\,ds=\frac1N,
\]
we obtain the uniform bound
\[
\boxed{
|R_N|
\le
\frac{2|\delta|^N}{N!}
\left(\frac{N}{e\kappa_{\min}}\right)^N.
}
\tag{3.1}
\]
Its sign is also known:
\[
\boxed{
\operatorname{sgn}R_N
=\operatorname{sgn}\bigl[(-1)^N\delta^N\bigr].
}
\tag{3.2}
\]
For example, the second-order remainder is strictly positive for either sign of \(\delta\):
\[
0<R_2\le
\frac{4\delta^2}{e^2\kappa_{\min}^2}.
\tag{3.3}
\]
Equations (3.1)--(3.3) provide an all-order, signed, uniform Taylor enclosure without evaluating the response independently at each parameter node.

## 4. Root-sensitivity bound

Let \(\tau(\kappa_R)\) be a simple zero:
\[
\Delta(\tau(\kappa_R);\kappa_R)=0,\qquad
\partial_t\Delta(\tau(\kappa_R);\kappa_R)\ne0.
\]
Implicit differentiation gives
\[
\tau'(\kappa_R)
=-\frac{\partial_{\kappa_R}\Delta(\tau(\kappa_R);\kappa_R)}
{\partial_t\Delta(\tau(\kappa_R);\kappa_R)}.
\]
The first derivative case of (2.3) gives
\[
|\partial_{\kappa_R}\Delta(t;\kappa_R)|
\le\frac{2}{e\kappa_R}.
\]
Therefore, if a parameter interval \(I=[\kappa_0-\varepsilon,\kappa_0+\varepsilon]\) has a uniform crossing-slope bound
\[
|\partial_t\Delta(\tau(\kappa_R);\kappa_R)|\ge m>0
\qquad(\kappa_R\in I),
\]
then
\[
\boxed{
|\tau'(\kappa_R)|
\le\frac{2}{e(\kappa_0-\varepsilon)m}
=:L_I.
}
\tag{4.1}
\]
Consequently,
\[
\boxed{
|\tau(\kappa_R)-\tau(\kappa_0)|
\le L_I|\kappa_R-\kappa_0|.
}
\tag{4.2}
\]
This is a direct quantitative stability theorem for a simple capture crossing. The only model-specific input is a certified lower bound on the crossing slope.

## 5. Application to the certified \(10^{-12}\) right-wall interval

For the benchmark
\[
(D_1,D_2,D_3)=\left(25,\frac14,1\right),\quad
(w_1,w_2,w_3)=\left(\frac{25}{66},\frac4{33},\frac12\right),\quad
\kappa_L=4,
\]
the archived explicit certificate proves the one-/two-crossing classification on
\[
I=[4-10^{-12},4+10^{-12}].
\]
It also proves the uniform slope enclosure
\[
-0.802618<
\partial_t\Delta(t;\kappa_R)
<-0.802333
\]
for every \(t\in[0.064,0.0642]\) and every \(\kappa_R\in I\). The first crossing lies in this time window.

Thus we may take
\[
m=0.802333,\qquad \kappa_{\min}=4-10^{-12}.
\]
Direct outward scalar arithmetic gives
\[
\boxed{
L_I=\frac{2}{e(4-10^{-12})(0.802333)}
<0.229257.
}
\tag{5.1}
\]
The exact benchmark crossing has the independent certified bracket
\[
0.06411105444155
<\tau(4)<
0.06411105444156.
\]
Using (4.2) and (5.1), every parameter value in the full certified interval satisfies
\[
\boxed{
0.064111054441320
<
\tau(\kappa_R)
<
0.064111054441790.
}
\tag{5.2}
\]
The endpoints in (5.2) are rounded outward. This improves the previously archived uniform first-crossing bracket \((0.06410,0.06415)\) by more than eight orders of magnitude in width, using only the existing slope certificate, the existing benchmark root bracket, and the analytic local-time derivative bound. No spectral roots, residues, contour panels, or parameter grid were recomputed.

## 6. Extension to other roots and other parameters

The same estimate applies to any simple crossing branch on a parameter interval where a uniform slope lower bound is known. In particular, it applies to the late crossing on a compact subinterval strictly inside the two-crossing side. Near the static-tie surface, the late crossing slope tends to zero, so the bound correctly degenerates; the logarithmic escape theorem describes that singular regime.

The local-time argument is symmetric under exchanging the two walls. It therefore supplies an analogous derivative and Taylor hierarchy in \(\kappa_L\).

For diffusivities and interface position, the same simple-root formula remains valid, but the local-time threshold representation does not give the same one-sided derivative sign. Their quantitative sensitivities are instead supplied by the spectral-response derivative formulas.

## 7. Reproducibility and dependencies

This is an analytic consequence of two already archived certificates and the local-time coupling theorem. No new interval spectral computation is claimed.

Dependencies:
- ROBIN_KAPPA_R_EXPLICIT_LOCAL_STABILITY_CERTIFICATE.md: explicit \(10^{-12}\) parameter interval and uniform first-crossing slope.
- ROBIN_EXACT_ONE_CROSSING_REFINEMENT.md: baseline crossing bracket.
- ROBIN_REACTIVITY_MONOTONICITY_AND_ROOT_MOTION_THEOREM.md: local-time threshold representation and response derivatives.

The scalar evaluation of (5.1)--(5.2) was performed locally with Python 3.13.5 on Linux 6.18.64 x86_64, AMD EPYC 9V74, 5 logical CPUs, and 6,090,644 kB reported memory. No external service or GitHub Actions computation was used.


## 8. Two-wall Lipschitz stability

The symmetric left-wall representation gives
\[
\boxed{
0<\partial_{\kappa_L}\Delta(t;\kappa_L,\kappa_R)
\le\frac{2}{e\kappa_L},
\qquad
-\frac{2}{e\kappa_R}
\le\partial_{\kappa_R}\Delta(t;\kappa_L,\kappa_R)<0.
}
\tag{8.1}
\]
Let
\[
\boldsymbol\kappa(s)
=(\kappa_{L,0}+s\delta_L,\kappa_{R,0}+s\delta_R),
\qquad 0\le s\le1,
\]
and define
\[
\kappa_{L,\min}=\min(\kappa_{L,0},\kappa_{L,0}+\delta_L),
\quad
\kappa_{R,\min}=\min(\kappa_{R,0},\kappa_{R,0}+\delta_R).
\]
Suppose a simple crossing branch \(\tau(s)\) exists along this segment and has the uniform slope bound
\[
|\partial_t\Delta(\tau(s);\boldsymbol\kappa(s))|\ge m>0.
\]
Differentiating the root equation along the segment and applying (8.1) gives
\[
\boxed{
\left|\frac{d\tau}{ds}\right|
\le\frac{2}{em}
\left(
\frac{|\delta_L|}{\kappa_{L,\min}}
+\frac{|\delta_R|}{\kappa_{R,\min}}
\right).
}
\tag{8.2}
\]
Integration yields the two-wall root-stability estimate
\[
\boxed{
|\tau(\boldsymbol\kappa_0+\boldsymbol\delta)
-\tau(\boldsymbol\kappa_0)|
\le
\frac{2}{em}
\left(
\frac{|\delta_L|}{\kappa_{L,\min}}
+\frac{|\delta_R|}{\kappa_{R,\min}}
\right).
}
\tag{8.3}
\]
The root-motion signs remain directional:
\[
\partial_{\kappa_L}\tau_1>0,\quad
\partial_{\kappa_R}\tau_1<0,\qquad
\partial_{\kappa_L}\tau_2<0,\quad
\partial_{\kappa_R}\tau_2>0,
\]
where the two-root branch exists. Thus (8.3) bounds the magnitude, while the local-time coupling determines the orientation of each coordinate contribution.

This result is the two-dimensional Robin-reactivity version of (4.2). A rectangular parameter certificate can therefore be converted into a root-location enclosure once a common crossing-slope lower bound is available on that rectangle.
