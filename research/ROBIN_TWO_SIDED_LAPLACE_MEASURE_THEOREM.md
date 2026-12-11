# Two-sided Laplace-measure representation of the Robin capture imbalance

## 1. Setup

Fix the conservative reflected diffusion in the layered interval, started at \(x_0=1/2\). Let \(L_t^L,L_t^R\) be its boundary local times, normalized so that independent unit exponential thresholds \(E_L,E_R\) produce the Robin killing clocks
\[
\kappa_LL_t^L=E_L,\qquad \kappa_RL_t^R=E_R.
\]
Write
\[
\Delta(t;\kappa_L,\kappa_R)=A_L(t;\kappa_L,\kappa_R)-A_R(t;\kappa_L,\kappa_R).
\]

Let \(T_L\) be the left killing time with the right boundary made reflecting, and let \(T_R\) be the right killing time with the left boundary made reflecting. Define
\[
Y_R(t)=L^R_{t\wedge T_L},\qquad Z_R=L^R_{T_L},
\]
\[
Y_L(t)=L^L_{t\wedge T_R},\qquad Z_L=L^L_{T_R}.
\]

## 2. Theorem: dual positive Laplace representations

**Theorem 1.** For every \(t>0\), \(\kappa_L,\kappa_R>0\),
\[
\boxed{
1+\Delta(t;\kappa_L,\kappa_R)
=\mathbb E[e^{-\kappa_RY_R(t)}]
+\mathbb E[\mathbf1_{\{T_L\le t\}}e^{-\kappa_RZ_R}].
}
\tag{2.1}
\]
Likewise,
\[
\boxed{
1-\Delta(t;\kappa_L,\kappa_R)
=\mathbb E[e^{-\kappa_LY_L(t)}]
+\mathbb E[\mathbf1_{\{T_R\le t\}}e^{-\kappa_LZ_L}].
}
\tag{2.2}
\]

Consequently, for each fixed value of the opposite-wall reactivity:
- \(1+\Delta\) is the Laplace transform of a finite positive measure in \(\kappa_R\);
- \(1-\Delta\) is the Laplace transform of a finite positive measure in \(\kappa_L\).

### Proof

Condition on the reflected path and the left exponential threshold. The right capture probability by time \(t\) is \(1-e^{-\kappa_RY_R(t)}\), while left capture by time \(t\) has conditional probability
\[
\mathbf1_{\{T_L\le t\}}e^{-\kappa_RZ_R}.
\]
Thus
\[
A_R=\mathbb E[1-e^{-\kappa_RY_R(t)}],\qquad
A_L=\mathbb E[\mathbf1_{\{T_L\le t\}}e^{-\kappa_RZ_R}],
\]
which proves (2.1). Interchanging left and right gives
\[
A_L=\mathbb E[1-e^{-\kappa_LY_L(t)}],\qquad
A_R=\mathbb E[\mathbf1_{\{T_R\le t\}}e^{-\kappa_LZ_L}],
\]
and hence (2.2). \(\square\)

The associated finite measures are
\[
\mu_t^R(B)=\mathbb P(Y_R(t)\in B)
+\mathbb P(T_L\le t,\ Z_R\in B),
\]
\[
\mu_t^L(B)=\mathbb P(Y_L(t)\in B)
+\mathbb P(T_R\le t,\ Z_L\in B).
\]
Their total masses are
\[
\mu_t^R([0,\infty))=1+\mathbb P(T_L\le t)\le2,
\]
\[
\mu_t^L([0,\infty))=1+\mathbb P(T_R\le t)\le2.
\]

## 3. Strict log-convexity on both parameter axes

**Theorem 2.** For every \(t>0\),
\[
\boxed{
\partial_{\kappa_R}^2\log(1+\Delta)>0,
\qquad
\partial_{\kappa_L}^2\log(1-\Delta)>0.
}
\tag{3.1}
\]
More precisely, if \(\mathbb P^R_{t,\kappa_R}\) and \(\mathbb P^L_{t,\kappa_L}\) are the exponentially tilted probability measures associated with \(\mu_t^R,\mu_t^L\), then
\[
\boxed{
\begin{aligned}
-\partial_{\kappa_R}\log(1+\Delta)
&=\mathbb E^R_{t,\kappa_R}[X_R],\\
\partial_{\kappa_R}^2\log(1+\Delta)
&=\operatorname{Var}^R_{t,\kappa_R}(X_R)>0,
\end{aligned}}
\tag{3.2}
\]
and
\[
\boxed{
\begin{aligned}
-\partial_{\kappa_L}\log(1-\Delta)
&=\mathbb E^L_{t,\kappa_L}[X_L],\\
\partial_{\kappa_L}^2\log(1-\Delta)
&=\operatorname{Var}^L_{t,\kappa_L}(X_L)>0.
\end{aligned}}
\tag{3.3}
\]

### Proof

Each expression in (2.1)--(2.2) is the Laplace transform of a finite positive measure. The Cauchy--Schwarz identity
\[
FF''-(F')^2
=\frac12\iint(x-y)^2e^{-\kappa(x+y)}\,d\mu(x)d\mu(y)
\]
gives log-convexity. The corresponding local-time measure is nondegenerate: it has positive mass at zero from paths that do not visit the relevant boundary before the competing killing time, and positive mass on \((0,\infty)\) from paths that visit that boundary first. Thus the variance is strictly positive. \(\square\)

## 4. Complete monotonicity and signed Taylor bounds

For every integer \(n\ge1\),
\[
\boxed{
(-1)^n\partial_{\kappa_R}^{\,n}(1+\Delta)>0,\qquad
(-1)^n\partial_{\kappa_L}^{\,n}(1-\Delta)>0.
}
\tag{4.1}
\]
Equivalently,
\[
(-1)^n\partial_{\kappa_R}^{\,n}\Delta>0,\qquad
(-1)^{n+1}\partial_{\kappa_L}^{\,n}\Delta>0.
\tag{4.2}
\]
The uniform derivative bounds are
\[
\boxed{
\begin{aligned}
|\partial_{\kappa_R}^{\,n}\Delta|
&\le2\left(\frac{n}{e\kappa_R}\right)^n,\\
|\partial_{\kappa_L}^{\,n}\Delta|
&\le2\left(\frac{n}{e\kappa_L}\right)^n.
\end{aligned}}
\tag{4.3}
\]
The corresponding Taylor remainders have the signs and bounds given by the integral remainder formula. In particular, both reactivity axes admit rigorous one-sided Taylor enclosures.

## 5. Root-motion interpretation

At a simple crossing \(\tau\),
\[
\partial_{\kappa_R}\tau
=-\frac{\partial_{\kappa_R}\Delta}{\partial_t\Delta},
\qquad
\partial_{\kappa_L}\tau
=-\frac{\partial_{\kappa_L}\Delta}{\partial_t\Delta}.
\]
The positive tilted means in (3.2)--(3.3) give
\[
-\partial_{\kappa_R}\Delta
=(1+\Delta)\mathbb E^R[X_R]>0,
\]
\[
\partial_{\kappa_L}\Delta
=(1-\Delta)\mathbb E^L[X_L]>0.
\]
At a crossing \(\Delta=0\), the prefactors equal one. Therefore the exact root sensitivities are
\[
\boxed{
\begin{aligned}
\partial_{\kappa_R}\tau
&=\frac{\mathbb E^R[X_R]}{\partial_t\Delta(\tau)},\\
\partial_{\kappa_L}\tau
&=-\frac{\mathbb E^L[X_L]}{\partial_t\Delta(\tau)}.
\end{aligned}}
\tag{5.1}
\]
For the early downward crossing, \(\partial_t\Delta<0\), so
\[
\boxed{\partial_{\kappa_R}\tau_1<0,\qquad
\partial_{\kappa_L}\tau_1>0.}
\]
For the late upward crossing, \(\partial_t\Delta>0\), so
\[
\boxed{\partial_{\kappa_R}\tau_2>0,\qquad
\partial_{\kappa_L}\tau_2<0.}
\]
These directions agree with the pathwise monotonicity theorem for \(\Delta=A_L-A_R\).

## 6. Scope

The theorem is exact for each fixed positive time and for either Robin reactivity with the opposite reactivity held fixed. It does not assert joint log-convexity in \((\kappa_L,\kappa_R)\), because the representing measure for one coordinate depends on the other coordinate. The result gives two compatible one-dimensional Laplace structures and their cumulant identities.


## 7. Differential inequalities and global tangent bounds

The variance identities imply the strict differential inequalities
\[
\boxed{
(1+\Delta)\,\partial_{\kappa_R}^2\Delta
>(\partial_{\kappa_R}\Delta)^2,
}
\tag{7.1}
\]
and
\[
\boxed{
-(1-\Delta)\,\partial_{\kappa_L}^2\Delta
>(\partial_{\kappa_L}\Delta)^2.
}
\tag{7.2}
\]
Equivalently, the relative sensitivities
\[
M_R=-\partial_{\kappa_R}\log(1+\Delta),\qquad
M_L=-\partial_{\kappa_L}\log(1-\Delta)
\]
are positive and strictly decreasing in their respective reactivities:
\[
\partial_{\kappa_R}M_R
=-\operatorname{Var}^R(X_R)<0,\qquad
\partial_{\kappa_L}M_L
=-\operatorname{Var}^L(X_L)<0.
\tag{7.3}
\]

Convexity of the logarithms gives global tangent inequalities. For every \(\delta\) with \(\kappa_R+\delta>0\),
\[
\boxed{
1+\Delta(t;\kappa_R+\delta)
\ge
[1+\Delta(t;\kappa_R)]
\exp[-M_R(t,\kappa_R)\delta].
}
\tag{7.4}
\]
Similarly, for every \(\eta\) with \(\kappa_L+\eta>0\),
\[
\boxed{
1-\Delta(t;\kappa_L+\eta)
\ge
[1-\Delta(t;\kappa_L)]
\exp[-M_L(t,\kappa_L)\eta].
}
\tag{7.5}
\]
These bounds hold on the entire positive reactivity axis, not only in a local Taylor neighborhood.

At a physical crossing, \(\Delta(t;\kappa_L,\kappa_R)=0\), so (7.1)--(7.2) simplify to
\[
\boxed{
\partial_{\kappa_R}^2\Delta
>(\partial_{\kappa_R}\Delta)^2,\qquad
-\partial_{\kappa_L}^2\Delta
>(\partial_{\kappa_L}\Delta)^2.
}
\tag{7.6}
\]
Thus the second-order response at a crossing is bounded below by the square of the first-order response. This is an exact local-time moment inequality and can be inserted directly into the second implicit derivative formula for the crossing branch.
