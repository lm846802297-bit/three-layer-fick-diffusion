# Laplace-measure representation and strict log-convexity of the Robin capture imbalance

## 1. Local-time variables

Fix the layered reflected diffusion, its initial point, and the left Robin reactivity \(\kappa_L>0\). Let \(L_t^L,L_t^R\) be the boundary local times normalized by the Robin quadratic form, and let \(T_L\) be the left killing time in the absence of right killing. For a fixed \(t>0\), define
\[
Y_t=L^R_{t\wedge T_L},\qquad Z=L^R_{T_L}.
\]
The exponential-threshold representation gives
\[
A_R(t;\kappa_R)=\mathbb E[1-e^{-\kappa_RY_t}],
\]
\[
A_L(t;\kappa_R)
=\mathbb E[\mathbf1_{\{T_L\le t\}}e^{-\kappa_RZ}].
\]
Thus, for \(\Delta=A_L-A_R\),
\[
\boxed{
1+\Delta(t;\kappa_R)
=\mathbb E[e^{-\kappa_RY_t}]
+\mathbb E[\mathbf1_{\{T_L\le t\}}e^{-\kappa_RZ}].
}
\tag{1.1}
\]

## 2. The positive Laplace measure

Define a finite positive Borel measure on \([0,\infty)\) by
\[
\boxed{
\mu_t(B)
=\mathbb P(Y_t\in B)
+\mathbb P(T_L\le t,\ Z\in B).
}
\tag{2.1}
\]
Its total mass is
\[
\mu_t([0,\infty))=1+\mathbb P(T_L\le t)\in[1,2].
\tag{2.2}
\]
Equation (1.1) becomes
\[
\boxed{
F_t(\kappa_R):=1+\Delta(t;\kappa_R)
=\int_{[0,\infty)}e^{-\kappa_Rx}\,d\mu_t(x).
}
\tag{2.3}
\]
In particular, \(F_t(\kappa_R)>0\) for every \(t>0\) and \(\kappa_R>0\).

## 3. Theorem: strict log-convexity

**Theorem 1 (strict log-convexity of the shifted capture imbalance).** For every \(t>0\),
\[
\boxed{
\partial_{\kappa_R}^2
\log[1+\Delta(t;\kappa_R)]>0,
\qquad \kappa_R>0.
}
\tag{3.1}
\]

### Proof

For \(n\ge0\), differentiation under the integral in (2.3) gives
\[
F_t^{(n)}(\kappa_R)
=(-1)^n\int x^ne^{-\kappa_Rx}\,d\mu_t(x).
\tag{3.2}
\]
The differentiation is justified because \(x^ne^{-\kappa_Rx}\) is bounded on \([0,\infty)\) for every fixed \(n\) and \(\kappa_R>0\).

Consequently,
\[
\begin{aligned}
F_tF_t''-(F_t')^2
&=\left(\int e^{-\kappa_Rx}\,d\mu_t(x)\right)
  \left(\int y^2e^{-\kappa_Ry}\,d\mu_t(y)\right)\\
&\quad-\left(\int xe^{-\kappa_Rx}\,d\mu_t(x)\right)^2\\
&=\frac12\int\!\!\int
(x-y)^2e^{-\kappa_R(x+y)}
\,d\mu_t(x)d\mu_t(y).
\end{aligned}
\tag{3.3}
\]
The measure \(\mu_t\) is nondegenerate. Indeed, the reflected diffusion has positive probability of accumulating no right-boundary local time before \(t\wedge T_L\), so \(\mathbb P(Y_t=0)>0\). It also has positive probability of reaching the right wall and accumulating positive right local time before the left threshold is reached, so \(\mathbb P(Y_t>0)>0\). Hence the double integral in (3.3) is strictly positive.

Since
\[
(\log F_t)''
=\frac{F_tF_t''-(F_t')^2}{F_t^2},
\]
equation (3.1) follows. \(\square\)

## 4. Exponentially tilted local-time law and cumulants

Define the probability measure
\[
\boxed{
d\mathbb P_{t,\kappa_R}(x)
=\frac{e^{-\kappa_Rx}}{F_t(\kappa_R)}\,d\mu_t(x).
}
\tag{4.1}
\]
Let \(X\) denote the identity random variable under this tilted law. Then
\[
\boxed{
-\partial_{\kappa_R}\log F_t
=\mathbb E_{t,\kappa_R}[X]>0,
}
\tag{4.2}
\]
and
\[
\boxed{
\partial_{\kappa_R}^2\log F_t
=\operatorname{Var}_{t,\kappa_R}(X)>0.
}
\tag{4.3}
\]
More generally, if \(\operatorname{Cum}_n^{(t,\kappa_R)}(X)\) denotes the \(n\)-th cumulant under (4.1), then
\[
\boxed{
\partial_{\kappa_R}^{\,n}\log F_t
=(-1)^n\operatorname{Cum}_n^{(t,\kappa_R)}(X).
}
\tag{4.4}
\]
This follows by writing the tilted moment-generating function as
\[
\mathbb E_{t,\kappa_R}[e^{sX}]
=\frac{F_t(\kappa_R-s)}{F_t(\kappa_R)}
\]
for \(s\) in a neighborhood of zero, and differentiating its logarithm.

In particular, the relative sensitivity
\[
M_t(\kappa_R)
=-\partial_{\kappa_R}\log[1+\Delta(t;\kappa_R)]
\]
is strictly positive and strictly decreasing:
\[
M_t'(\kappa_R)
=-\operatorname{Var}_{t,\kappa_R}(X)<0.
\tag{4.5}
\]
Thus the relative response of the shifted capture imbalance to increasing right-wall reactivity decreases monotonically.

## 5. Moment bounds and the all-order derivative estimate

Equations (2.2) and (3.2) give the refined estimate
\[
\boxed{
|\partial_{\kappa_R}^{\,n}\Delta(t;\kappa_R)|
\le
\left[1+\mathbb P(T_L\le t)\right]
\left(\frac{n}{e\kappa_R}\right)^n
\le
2\left(\frac{n}{e\kappa_R}\right)^n.
}
\tag{5.1}
\]
The first bound retains the exact total mass of the representing measure. It can be sharper than the universal factor-two estimate whenever the left-only killing probability by time \(t\) is bounded away from one.

The tilted moments satisfy
\[
\mathbb E_{t,\kappa_R}[X^n]
=\frac{(-1)^nF_t^{(n)}(\kappa_R)}{F_t(\kappa_R)}
\le
\frac{1+\mathbb P(T_L\le t)}{F_t(\kappa_R)}
\left(\frac{n}{e\kappa_R}\right)^n.
\tag{5.2}
\]

## 6. Relation to the capture-crossing stability theorem

The representation (2.3) supplies a probability-measure interpretation of the all-order response signs and Taylor remainders. It also identifies the second logarithmic derivative as a variance, which is a stronger structural statement than ordinary convexity of \(\Delta\).

For a simple crossing \(\tau(\kappa_R)\), the root derivative remains
\[
\tau'(\kappa_R)
=-\frac{\partial_{\kappa_R}\Delta(\tau;\kappa_R)}
{\partial_t\Delta(\tau;\kappa_R)}.
\]
The Laplace-measure representation gives the numerator as
\[
-\partial_{\kappa_R}\Delta(\tau;\kappa_R)
=F_\tau(\kappa_R)\,
\mathbb E_{\tau,\kappa_R}[X].
\]
Consequently,
\[
\boxed{
\tau'(\kappa_R)
=
\frac{
F_\tau(\kappa_R)\mathbb E_{\tau,\kappa_R}[X]
}{
\partial_t\Delta(\tau;\kappa_R)
}.
}
\tag{6.1}
\]
This recovers the opposite root-motion directions from a single positive tilted local-time mean: the early downward crossing has \(\tau_1'<0\), while the late upward crossing has \(\tau_2'>0\).

The theorem is exact for every fixed positive time and does not introduce a new numerical parameter interval. It complements the local-time Taylor and crossing-time stability theorem.


## 7. Monotone likelihood-ratio order of the tilted local-time laws

For \(\kappa_2>\kappa_1>0\), the two tilted laws in (4.1) satisfy
\[
\frac{d\mathbb P_{t,\kappa_2}}
{d\mathbb P_{t,\kappa_1}}(x)
=
\frac{F_t(\kappa_1)}{F_t(\kappa_2)}
e^{-(\kappa_2-\kappa_1)x}.
\]
This Radon--Nikodym derivative is strictly decreasing in \(x\). Hence the family is ordered by monotone likelihood ratio, and therefore by first-order stochastic dominance:
\[
\boxed{
\mathbb P_{t,\kappa_2}(X\ge a)
\le
\mathbb P_{t,\kappa_1}(X\ge a)
\qquad(a\ge0).
}
\tag{7.1}
\]
The inequality is strict for thresholds \(a\) that split the support of the nondegenerate local-time measure.

Equivalently, for every bounded increasing measurable function \(\varphi\),
\[
\boxed{
\mathbb E_{t,\kappa_2}[\varphi(X)]
\le
\mathbb E_{t,\kappa_1}[\varphi(X)].
}
\tag{7.2}
\]
When \(\varphi\) is differentiable and the relevant expectations are finite, differentiation gives the covariance identity
\[
\boxed{
\frac{d}{d\kappa_R}
\mathbb E_{t,\kappa_R}[\varphi(X)]
=
-\operatorname{Cov}_{t,\kappa_R}(\varphi(X),X).
}
\tag{7.3}
\]
For increasing \(\varphi\), the covariance is nonnegative; it is strictly positive when \(\varphi\) is strictly increasing on a nontrivial part of the support. In particular,
\[
\frac{d}{d\kappa_R}\mathbb E_{t,\kappa_R}[X^p]
=-\operatorname{Cov}_{t,\kappa_R}(X^p,X)<0
\qquad(p>0).
\tag{7.4}
\]
Thus every positive tilted local-time moment decreases as the right Robin reactivity increases.

This is stronger than monotonicity of the mean alone: increasing the Robin reactivity shifts the entire exponentially tilted local-time distribution toward smaller local times.

## 8. Root sensitivity is the tilted mean local time

At a crossing time \(t=\tau(\kappa_R)\), the root equation gives
\[
\Delta(\tau;\kappa_R)=0,
\qquad F_\tau(\kappa_R)=1.
\]
Therefore the tilted measure (4.1) coincides at the crossing with the unnormalized local-time measure weighted by \(e^{-\kappa_Rx}\), whose total mass is exactly one. Formula (6.1) simplifies to
\[
\boxed{
\tau'(\kappa_R)
=
\frac{\mathbb E_{\tau,\kappa_R}[X]}
{\partial_t\Delta(\tau;\kappa_R)}.
}
\tag{8.1}
\]
The numerator is the mean boundary local time under the probability law selected by the crossing condition itself.

Consequently,
\[
\boxed{
\begin{aligned}
\tau_1'(\kappa_R)
&=-\frac{\mathbb E_{\tau_1,\kappa_R}[X]}
{|\partial_t\Delta(\tau_1;\kappa_R)|}<0,\\
\tau_2'(\kappa_R)
&=\frac{\mathbb E_{\tau_2,\kappa_R}[X]}
{\partial_t\Delta(\tau_2;\kappa_R)}>0.
\end{aligned}}
\tag{8.2}
\]
This identifies the magnitude of crossing-time susceptibility as a ratio of a positive mean local time to the physical crossing slope.

The uniform first-crossing slope certificate therefore converts a bound on the tilted local-time mean directly into a root-sensitivity bound. The universal estimate
\[
\mathbb E_{t,\kappa_R}[X]
=-\partial_{\kappa_R}\log F_t
\le\frac{2}{e\kappa_RF_t}
\]
recovers the existing Lipschitz estimate; sharper local-time moment information can improve it.
