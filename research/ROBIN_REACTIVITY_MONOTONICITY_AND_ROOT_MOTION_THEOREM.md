# Monotonicity in Robin reactivity and motion of capture-order crossings

## 1. Main result

This theorem gives an analytic parameter-sensitivity result for the physical cumulative-capture probabilities. It uses the encounter-based representation of Robin reactivity, rather than differentiating a numerically evaluated contour integral.

Fix the layered diffusivity, interface positions, release point, and left reactivity \(\kappa_L>0\). Vary only the right reactivity \(\kappa_R>0\). Write
\[
\Delta(t;\kappa_R)=A_L(t;\kappa_R)-A_R(t;\kappa_R).
\]

**Theorem 1 (strict monotonicity of the capture imbalance).** For every \(t>0\) and every \(0<\kappa_1<\kappa_2\),
\[
\boxed{\Delta(t;\kappa_2)<\Delta(t;\kappa_1).}
\tag{1.1}
\]
Equivalently, increasing the right Robin reactivity strictly decreases the left-minus-right cumulative-capture difference at every positive time.

Suppose, in addition, that on a reactivity interval \(I\) the capture-order classification theorem applies: every \(\Delta(\cdot;\kappa_R)\) has one simple early downward crossing \(\tau_1(\kappa_R)\); for \(\kappa_R<\kappa_*\) it has one additional simple late upward crossing \(\tau_2(\kappa_R)\); and for \(\kappa_R\ge\kappa_*\) it has no late crossing. Then
\[
\boxed{
\kappa_2>\kappa_1
\quad\Longrightarrow\quad
\tau_1(\kappa_2)<\tau_1(\kappa_1),
}
\tag{1.2}
\]
and, whenever \(\kappa_1<\kappa_2<\kappa_*\),
\[
\boxed{
\tau_2(\kappa_2)>\tau_2(\kappa_1).
}
\tag{1.3}
\]
Thus the two crossings move in opposite directions as the right boundary becomes more reactive: the early crossing moves earlier, while the late crossing moves later.

If the response is differentiable in \((t,\kappa_R)\), the simple-root sensitivities are
\[
\boxed{
\tau_j'(\kappa_R)=
-\frac{\partial_{\kappa_R}\Delta(\tau_j(\kappa_R);\kappa_R)}
{\partial_t\Delta(\tau_j(\kappa_R);\kappa_R)}.
}
\tag{1.4}
\]
Since (1.1) implies \(\partial_{\kappa_R}\Delta\le0\) wherever the derivative exists, it follows that
\[
\tau_1'(\kappa_R)<0,\qquad
\tau_2'(\kappa_R)>0.
\tag{1.5}
\]
The finite-difference inequalities (1.2)--(1.3) are strict even at parameter values where a derivative in (1.5) may vanish.

## 2. Proof by a common-path coupling

Let \(X_t\) be the underlying reflected diffusion in the layered interval, before reaction. Denote its left and right boundary local times by \(L_t^L,L_t^R\). Choose the local-time normalization for which Robin reactivity \(\kappa_i\) is represented by an independent exponential threshold \(E_i/\kappa_i\), where \(E_L,E_R\) are unit-rate exponential random variables independent of the reflected path.

Define
\[
T_L=\inf\{t\ge0:\kappa_L L_t^L\ge E_L\},\qquad
T_R(\kappa)=\inf\{t\ge0:\kappa L_t^R\ge E_R\}.
\]
The particle is captured at the first of \(T_L,T_R\). Consequently,
\[
A_L(t;\kappa)=
\mathbb P(T_L\le t,\ T_L<T_R(\kappa)),
\]
\[
A_R(t;\kappa)=
\mathbb P(T_R(\kappa)\le t,\ T_R(\kappa)<T_L).
\]

For \(\kappa_2>\kappa_1\), the same reflected path and the same exponential thresholds give
\[
T_R(\kappa_2)\le T_R(\kappa_1)
\]
pathwise. Therefore the right-capture event under \(\kappa_1\) is contained in the right-capture event under \(\kappa_2\), while the left-capture event under \(\kappa_2\) is contained in the left-capture event under \(\kappa_1\). Hence
\[
A_R(t;\kappa_2)\ge A_R(t;\kappa_1),\qquad
A_L(t;\kappa_2)\le A_L(t;\kappa_1).
\]

The first inequality is strict for every \(t>0\). Indeed, the reflected diffusion has positive probability of accumulating positive right local time by any positive time:
\[
\mathbb P(L_t^R>0)>0.
\]
On a path with \(L_t^R>0\), the conditional event
\[
E_L>\kappa_L L_t^L,\qquad
\kappa_1L_t^R<E_R\le\kappa_2L_t^R
\]
has probability
\[
e^{-\kappa_LL_t^L}
\left(e^{-\kappa_1L_t^R}-e^{-\kappa_2L_t^R}\right)>0.
\]
On this event the left threshold has not been reached by time \(t\), the right threshold is reached by time \(t\) at reactivity \(\kappa_2\), and the right threshold has not been reached by time \(t\) at reactivity \(\kappa_1\). Thus
\[
A_R(t;\kappa_2)>A_R(t;\kappa_1).
\]
Combining this with the nonincrease of \(A_L\) proves (1.1). \(\square\)

## 3. Opposite motion of the two roots

Assume the one-/two-crossing classification and its sign pattern hold throughout \(I\).

Let \(\kappa_2>\kappa_1\). At the first root for \(\kappa_1\),
\[
\Delta(\tau_1(\kappa_1);\kappa_1)=0.
\]
By (1.1),
\[
\Delta(\tau_1(\kappa_1);\kappa_2)<0.
\]
Since \(\Delta(t;\kappa_2)>0\) for sufficiently small \(t>0\), its first downward crossing must occur strictly before \(\tau_1(\kappa_1)\). This proves (1.2).

Now suppose \(\kappa_1<\kappa_2<\kappa_*\). At the late root for \(\kappa_1\),
\[
\Delta(\tau_2(\kappa_1);\kappa_2)<0.
\]
The late branch for \(\kappa_2\) is strictly increasing and has exactly one zero. It must therefore cross zero strictly after \(\tau_2(\kappa_1)\), proving (1.3).

At a simple root, the implicit-function theorem gives (1.4). Differentiating (1.1) with respect to \(\kappa_R\) gives \(\partial_{\kappa_R}\Delta\le0\) wherever this derivative exists. The first root is a downward crossing, so \(\partial_t\Delta(\tau_1)<0\); the late root is an upward crossing, so \(\partial_t\Delta(\tau_2)>0\). Formula (1.5) follows.

## 4. Exact static-imbalance derivative

For the three-layer Fick--Robin model with source at \(x_0=1/2\), let
\[
\mathcal R_L=\frac1{\kappa_L}+\frac{z}{D_1}
+\frac{1/2-z}{D_2},\qquad
\mathcal R_R(\kappa_R)=\frac1{\kappa_R}+\frac1{2D_3}.
\]
The zero-frequency splitting probabilities give
\[
d_\infty(\kappa_R)
=\lim_{t\to\infty}\Delta(t;\kappa_R)
=\frac{\mathcal R_R-\mathcal R_L}
{\mathcal R_R+\mathcal R_L}.
\]
Differentiation yields the exact sign and magnitude
\[
\boxed{
\frac{d d_\infty}{d\kappa_R}
=-\frac{2\mathcal R_L}
{\kappa_R^2(\mathcal R_L+\mathcal R_R)^2}<0.
}
\tag{4.1}
\]
The static imbalance and the finite-time imbalance therefore move in the same direction under an increase of right reactivity.

For the benchmark
\[
(D_1,D_2,D_3)=\left(25,\frac14,1\right),\quad
(w_1,w_2,w_3)=\left(\frac{25}{66},\frac4{33},\frac12\right),\quad
\kappa_L=4,
\]
one has \(\mathcal R_L=3/4\), and
\[
\boxed{
d_\infty(\kappa_R)=\frac{4-\kappa_R}{4+5\kappa_R},\qquad
d_\infty'(\kappa_R)=-\frac{24}{(4+5\kappa_R)^2}<0.
}
\tag{4.2}
\]
The static-tie value is \(\kappa_*=4\), with
\[
d_\infty'(4)=-\frac1{24}.
\]
Combining (4.2) with the static-imbalance crossing theorem gives one positive-time crossing for \(\kappa_R\ge4\), and two for \(\kappa_R<4\), throughout any interval where the shape and endpoint hypotheses of that theorem hold.

## 5. Spectral sensitivity from the Robin quadratic form

There is also an exact analytic sensitivity formula for every eigenvalue. Let \(H_{\kappa_R}\) be the positive self-adjoint operator
\[
H_{\kappa_R}u=-(D u')'
\]
with the fixed left Robin condition and right boundary condition
\[
D(1)u'(1)=-\kappa_Ru(1).
\]
Its quadratic form on the parameter-independent domain \(H^1(0,1)\) is
\[
q_{\kappa_R}[u,v]
=\int_0^1D(x)u'(x)v'(x)\,dx
+\kappa_Lu(0)v(0)+\kappa_Ru(1)v(1).
\]
Let \(\lambda_n(\kappa_R)\) be its simple ordered eigenvalues and let \(\phi_n(\cdot;\kappa_R)\) be real \(L^2\)-normalized eigenfunctions. Analytic perturbation theory for this form family gives
\[
\boxed{
\lambda_n'(\kappa_R)=\phi_n(1;\kappa_R)^2>0.
}
\tag{5.1}
\]
With the eigenfunction phase fixed locally by
\(\langle\phi_n,\partial_{\kappa_R}\phi_n\rangle=0\), one has
\[
\boxed{
\partial_{\kappa_R}\phi_n(x)
=\phi_n(1)\sum_{m\ne n}
\frac{\phi_m(1)\phi_m(x)}
{\lambda_n-\lambda_m}.
}
\tag{5.2}
\]
Consequently,
\[
\boxed{
\lambda_n''(\kappa_R)
=2\phi_n(1)^2
\sum_{m\ne n}
\frac{\phi_m(1)^2}{\lambda_n-\lambda_m}.
}
\tag{5.3}
\]
For the ground state, every denominator in (5.3) is negative. Therefore
\[
\boxed{\lambda_1'(\kappa_R)>0,\qquad
\lambda_1''(\kappa_R)<0.}
\tag{5.4}
\]
The lowest decay rate is strictly increasing and strictly concave as the right Robin reactivity increases.

The series in (5.2)--(5.3) converge for the regular one-dimensional Sturm--Liouville operator: the boundary traces have at most polynomial growth in the mode index, while the eigenvalue denominators grow quadratically.

## 6. First-mode coefficient sensitivity

For the physical spectral expansion
\[
\Delta(t;\kappa_R)
=d_\infty(\kappa_R)
-\sum_{n\ge1}a_n(\kappa_R)e^{-\lambda_n(\kappa_R)t},
\]
the first coefficient is
\[
a_1(\kappa_R)
=\frac{\phi_1(x_0;\kappa_R)}{\lambda_1(\kappa_R)}
\left[\kappa_L\phi_1(0;\kappa_R)
-\kappa_R\phi_1(1;\kappa_R)\right].
\]
Put \(u_1=\partial_{\kappa_R}\phi_1\) and
\(B_1=\kappa_L\phi_1(0)-\kappa_R\phi_1(1)\). Then
\[
\boxed{
\begin{aligned}
a_1'={}&
\frac{
u_1(x_0)B_1+
\phi_1(x_0)\bigl[
\kappa_Lu_1(0)-\phi_1(1)-\kappa_Ru_1(1)
\bigr]}
{\lambda_1}\\
&-\frac{\lambda_1'}{\lambda_1}a_1.
\end{aligned}}
\tag{6.1}
\]
Equation (5.2) gives \(u_1\) as an explicit spectral series. Thus the leading late-time amplitude has an analytic parameter derivative, independent of finite-difference fitting.

## 7. Consequence: the late root escapes while the early root remains regular

On the two-crossing side, assume the locally uniform spectral expansion
\[
\Delta(t;\kappa_R)
=d_\infty(\kappa_R)
-a_1(\kappa_R)e^{-\lambda_1(\kappa_R)t}
+O(e^{-\lambda_2(\kappa_R)t}),
\]
with \(a_1>0\) and a uniform spectral gap
\(\lambda_2-\lambda_1>0\). The late root then satisfies
\[
t_2(\kappa_R)
=\frac1{\lambda_1(\kappa_R)}
\log\frac{a_1(\kappa_R)}{d_\infty(\kappa_R)}
+o(1)
\]
as \(d_\infty\downarrow0\).

For the benchmark right-wall slice,
\[
d_\infty(\kappa_R)
=\frac{4-\kappa_R}{4+5\kappa_R}.
\]
Smoothness of \(\lambda_1,a_1\) at \(\kappa_R=4\) therefore gives
\[
\boxed{
t_2(\kappa_R)
=\frac1{\lambda_{1,0}}
\log\frac{24a_{1,0}}{4-\kappa_R}
+o(1)
\qquad(\kappa_R\uparrow4).
}
\tag{7.1}
\]
The second crossing moves monotonically to later times and diverges logarithmically. The first crossing instead remains in the finite-time region and moves monotonically earlier. The bifurcation at \(\kappa_R=4\) is consequently an escape of the late zero to infinity.

## 8. Research implication

The parameter response now has three analytic layers:

1. **Pathwise order:** the Robin local-time threshold coupling proves strict pointwise monotonicity of \(\Delta(t;\kappa_R)\).
2. **Spectral order:** the quadratic-form perturbation proves \(\lambda_n'>0\), and in particular strict concavity of the ground-state eigenvalue.
3. **Root order:** the static imbalance determines whether the late root exists, while the coupling determines the opposite monotone motions of the early and late roots.

These results give parameter sensitivity statements without recomputing the time-dependent capture curves. The remaining model-specific task is to prove the filtered-ratio shape and uniform late-time hypotheses on a parameter set; the monotonicity and spectral derivative theorems above are analytic inputs to that proof.


## 9. Two-term asymptotic expansion of the late root

The logarithmic law can be sharpened because the benchmark has
\[
\lambda_{2,0}>2\lambda_{1,0}.
\]
This strict inequality persists on a sufficiently small reactivity interval. Write
\[
\varepsilon=4-\kappa_R\downarrow0,\qquad
\lambda_0=\lambda_1(4),\qquad a_0=a_1(4),
\]
and use primes for derivatives with respect to \(\kappa_R\), evaluated at \(4\).

The static imbalance is exactly
\[
d_\infty(4-\varepsilon)
=\frac{\varepsilon}{24-5\varepsilon}.
\]
The uniform spectral expansion and \(\lambda_2/\lambda_1>2\) imply
\[
t_2(\kappa_R)
=\frac1{\lambda_1(\kappa_R)}
\log\frac{a_1(\kappa_R)}{d_\infty(\kappa_R)}
+o(\varepsilon).
\tag{9.1}
\]
Indeed, the relative contribution of the second and higher modes at the late root is
\(O(d_\infty^{p-1})=o(\varepsilon)\), where \(p=\lambda_2/\lambda_1>2\).

Smoothness of the ground eigenvalue and first modal coefficient gives
\[
\lambda_1(4-\varepsilon)
=\lambda_0-\lambda_0'\varepsilon+O(\varepsilon^2),
\]
\[
a_1(4-\varepsilon)
=a_0-a_0'\varepsilon+O(\varepsilon^2),
\]
and
\[
\log\frac{a_1(4-\varepsilon)}{d_\infty(4-\varepsilon)}
=
\log\frac{24a_0}{\varepsilon}
-\left(\frac{a_0'}{a_0}+\frac5{24}\right)\varepsilon
+O(\varepsilon^2).
\]
Combining these expansions yields the two-term theorem
\[
\boxed{
\begin{aligned}
t_2(4-\varepsilon)
={}&\frac1{\lambda_0}\log\frac{24a_0}{\varepsilon}\\
&+\frac{\lambda_0'}{\lambda_0^2}
\varepsilon\log\frac{24a_0}{\varepsilon}
-\frac1{\lambda_0}
\left(\frac{a_0'}{a_0}+\frac5{24}\right)\varepsilon
+o(\varepsilon).
\end{aligned}}
\tag{9.2}
\]
The coefficient of the \(\varepsilon\log(1/\varepsilon)\) correction is strictly positive because
\[
\lambda_0'=\phi_1(1;4)^2>0.
\]
The coefficient \(a_0'\) is given by the convergent spectral formula (5.2) substituted into (6.1). Thus every coefficient in (9.2) is determined by the baseline Sturm--Liouville eigenfunctions and eigenvalues.

If the spectral remainder and its \(\kappa_R\)-derivative satisfy the corresponding uniform bounds, differentiating (9.2) gives
\[
\boxed{
\begin{aligned}
\frac{dt_2}{d\kappa_R}
={}&\frac1{\lambda_0\varepsilon}
-\frac{\lambda_0'}{\lambda_0^2}
\left(\log\frac{24a_0}{\varepsilon}-1\right)\\
&+\frac1{\lambda_0}
\left(\frac{a_0'}{a_0}+\frac5{24}\right)
+o(1).
\end{aligned}}
\tag{9.3}
\]
In particular,
\[
\boxed{
\frac{dt_2}{d\kappa_R}
\sim\frac1{\lambda_0(4-\kappa_R)}.
}
\tag{9.4}
\]
The late crossing therefore has a divergent positive susceptibility at the static-tie boundary, while the first crossing remains a regular finite-time root.

The condition \(\lambda_{2,0}>2\lambda_{1,0}\) is used only to make the second-mode correction \(o(\varepsilon)\). Without it, the leading logarithmic law (7.1) remains valid, but the first correction may be controlled by the second spectral mode instead.


## 10. Two-wall reactivity order

The coupling is symmetric in the two walls. If \(\kappa_{L,2}>\kappa_{L,1}\) while \(\kappa_R\) is fixed, the left threshold is reached earlier on the common reflected path. The left-capture event increases and the right-capture event decreases. The same positive-probability threshold-strip argument used in Section 2 gives
\[
\boxed{
\Delta(t;\kappa_{L,2},\kappa_R)>
\Delta(t;\kappa_{L,1},\kappa_R),
\qquad t>0.
}
\tag{10.1}
\]
Together with (1.1), this gives the two-parameter order
\[
\boxed{
\partial_{\kappa_L}\Delta>0,\qquad
\partial_{\kappa_R}\Delta<0
}
\tag{10.2}
\]
where the derivatives exist. The corresponding finite-difference inequalities are strict.

For simple roots with the sign pattern of Theorem 1, the implicit-function formula gives the complete wall-reactivity sensitivity table:
\[
\boxed{
\begin{array}{c|cc}
&\kappa_L&\kappa_R\\ \hline
\tau_1&>0&<0\\
\tau_2&<0&>0
\end{array}}
\tag{10.3}
\]
The early crossing moves later when the left wall is made more reactive and earlier when the right wall is made more reactive. The late crossing moves in the opposite directions.

The static imbalance has the matching exact derivatives
\[
\boxed{
\partial_{\kappa_L}d_\infty
=\frac{2\mathcal R_R}
{\kappa_L^2(\mathcal R_L+\mathcal R_R)^2}>0,
\qquad
\partial_{\kappa_R}d_\infty
=-\frac{2\mathcal R_L}
{\kappa_R^2(\mathcal R_L+\mathcal R_R)^2}<0.
}
\tag{10.4}
\]
Thus both the finite-time capture imbalance and its static limit have the same coordinatewise monotonicity in the two Robin reactivities.

The eigenvalue sensitivity is symmetric as well:
\[
\boxed{
\partial_{\kappa_L}\lambda_n=\phi_n(0)^2>0,\qquad
\partial_{\kappa_R}\lambda_n=\phi_n(1)^2>0.
}
\tag{10.5}
\]
For either single-wall variation, the ground-state eigenvalue is strictly concave in that wall's reactivity, by the corresponding second-derivative formula obtained from the Robin quadratic form.


## 11. Exact derivative formulas from exponential-threshold conditioning

The pathwise order can be sharpened to strict derivative inequalities. Fix the reflected path and the left exponential threshold, and let \(T_L\) be the left capture time in the absence of right capture. It is independent of \(\kappa_R\). Conditional on this path and \(T_L\), right capture occurs by time \(t\) precisely when
\[
E_R\le\kappa_R L^R_{t\wedge T_L}.
\]
Since \(E_R\) is unit exponential,
\[
\boxed{
A_R(t;\kappa_R)
=\mathbb E\left[1-e^{-\kappa_R L^R_{t\wedge T_L}}\right].
}
\tag{11.1}
\]
Similarly, left capture occurs by time \(t\) precisely when \(T_L\le t\) and the right threshold exceeds the accumulated right local time at \(T_L\), so
\[
\boxed{
A_L(t;\kappa_R)
=\mathbb E\left[
\mathbf1_{\{T_L\le t\}}e^{-\kappa_R L^R_{T_L}}
\right].
}
\tag{11.2}
\]
Differentiation under the expectation is justified on finite time intervals by the finite moments of reflected local time. It gives
\[
\boxed{
\begin{aligned}
\partial_{\kappa_R}A_R(t;\kappa_R)
&=\mathbb E\left[
L^R_{t\wedge T_L}e^{-\kappa_R L^R_{t\wedge T_L}}
\right]>0,\\
\partial_{\kappa_R}A_L(t;\kappa_R)
&=-\mathbb E\left[
\mathbf1_{\{T_L\le t\}}
L^R_{T_L}e^{-\kappa_R L^R_{T_L}}
\right]\le0.
\end{aligned}}
\tag{11.3}
\]
The first inequality is strict because the reflected diffusion has positive probability to accumulate positive right local time before \(t\) while the independent left threshold remains unreached. Therefore
\[
\boxed{
\partial_{\kappa_R}\Delta(t;\kappa_R)<0
\qquad(t>0).
}
\tag{11.4}
\]

Interchanging left and right gives the symmetric formulas. If \(T_R\) is the right capture time in the absence of left capture, then
\[
\boxed{
\begin{aligned}
A_L(t;\kappa_L)
&=\mathbb E\left[1-e^{-\kappa_L L^L_{t\wedge T_R}}\right],\\
A_R(t;\kappa_L)
&=\mathbb E\left[
\mathbf1_{\{T_R\le t\}}e^{-\kappa_L L^L_{T_R}}
\right],
\end{aligned}}
\tag{11.5}
\]
and
\[
\boxed{
\partial_{\kappa_L}A_L>0,\qquad
\partial_{\kappa_L}A_R\le0,\qquad
\partial_{\kappa_L}\Delta>0
\quad(t>0).
}
\tag{11.6}
\]

Consequently, at every simple crossing,
\[
\boxed{
\begin{array}{c|cc}
&\kappa_L&\kappa_R\\ \hline
\tau_1'&>0&<0\\
\tau_2'&<0&>0
\end{array}}
\tag{11.7}
\]
whenever the two-root branch exists. These are strict differential sensitivities, not merely finite-difference ordering statements.


## 12. Exact second-order response and convexity in wall reactivity

Differentiating (11.1)--(11.2) a second time gives
\[
\boxed{
\begin{aligned}
\partial_{\kappa_R}^2A_R(t;\kappa_R)
&=-\mathbb E\left[
(L^R_{t\wedge T_L})^2e^{-\kappa_RL^R_{t\wedge T_L}}
\right]<0,\\
\partial_{\kappa_R}^2A_L(t;\kappa_R)
&=\mathbb E\left[
\mathbf1_{\{T_L\le t\}}
(L^R_{T_L})^2e^{-\kappa_RL^R_{T_L}}
\right]\ge0.
\end{aligned}}
\tag{12.1}
\]
Therefore
\[
\boxed{
\partial_{\kappa_R}^2\Delta(t;\kappa_R)
=
\mathbb E\left[
\mathbf1_{\{T_L\le t\}}
(L^R_{T_L})^2e^{-\kappa_RL^R_{T_L}}
\right]
+
\mathbb E\left[
(L^R_{t\wedge T_L})^2e^{-\kappa_RL^R_{t\wedge T_L}}
\right]>0.
}
\tag{12.2}
\]
The second expectation is strictly positive by the same positive-probability event used in (11.3). Thus, for every fixed \(t>0\), the physical capture difference is strictly convex as a function of the right Robin reactivity.

By symmetry,
\[
\boxed{
\partial_{\kappa_L}^2\Delta(t;\kappa_L,\kappa_R)<0,
\qquad t>0.
}
\tag{12.3}
\]
Hence \(\Delta\) is strictly concave in the left reactivity and strictly convex in the right reactivity, with all other parameters fixed.

### 12.1 Exact Taylor formula

For any \(\kappa_R,\kappa_R+\delta>0\),
\[
\boxed{
\begin{aligned}
\Delta(t;\kappa_R+\delta)
={}&\Delta(t;\kappa_R)
+\delta\,\partial_{\kappa_R}\Delta(t;\kappa_R)\\
&+\delta^2\int_0^1(1-s)
\partial_{\kappa_R}^2
\Delta(t;\kappa_R+s\delta)\,ds.
\end{aligned}}
\tag{12.4}
\]
The second-order remainder is positive for \(\delta\ne0\). Formula (12.4) is an exact probabilistic Taylor representation. It gives a natural analytic starting point for a parameter interval enclosure: the first- and second-order responses are expectations of explicit local-time functionals, rather than derivatives of a contour integral evaluated independently at every parameter node.

For the left reactivity, the corresponding integral remainder is negative:
\[
\Delta(t;\kappa_L+\delta)
=\Delta(t;\kappa_L)
+\delta\,\partial_{\kappa_L}\Delta(t;\kappa_L)
+\delta^2\int_0^1(1-s)
\partial_{\kappa_L}^2\Delta(t;\kappa_L+s\delta)\,ds.
\tag{12.5}
\]
This provides a signed second-order enclosure on either wall-reactivity coordinate.


## 13. Root susceptibility as a local-time expectation

At a simple physical crossing \(t=\tau(\kappa_R)\), implicit differentiation gives
\[
\tau'(\kappa_R)
=-\frac{\partial_{\kappa_R}\Delta(\tau;\kappa_R)}
{\partial_t\Delta(\tau;\kappa_R)}.
\]
Substituting (11.3) yields the exact formula
\[
\boxed{
\tau'(\kappa_R)=
\frac{
\mathbb E[
\mathbf1_{\{T_L\le\tau\}}L^R_{T_L}e^{-\kappa_RL^R_{T_L}}
]
+
\mathbb E[
L^R_{\tau\wedge T_L}e^{-\kappa_RL^R_{\tau\wedge T_L}}
]
}
{\partial_t\Delta(\tau;\kappa_R)}.
}
\tag{13.1}
\]
Thus the magnitude of the root susceptibility is the sum of two positive local-time response terms divided by the physical crossing slope. The sign is determined entirely by the crossing orientation:
\[
\tau_1'<0\quad\text{at the early downward crossing},\qquad
\tau_2'>0\quad\text{at the late upward crossing}.
\]

A second differentiation of the root equation gives
\[
\boxed{
\tau''(\kappa_R)=-
\frac{
\Delta_{\kappa_R\kappa_R}
+2\Delta_{t\kappa_R}\tau'
+\Delta_{tt}(\tau')^2
}{\Delta_t}
\bigg|_{t=\tau(\kappa_R)}.
}
\tag{13.2}
\]
The pure parameter term \(\Delta_{\kappa_R\kappa_R}\) is the strictly positive local-time expectation in (12.2). The remaining two terms encode the time variation of the response and its mixed time-reactivity sensitivity. Equation (13.2) is the exact curvature formula for the crossing branch; its sign is not fixed by convexity in \(\kappa_R\) alone.


## 14. Complete monotonicity in each Robin reactivity

The exponential-threshold formulas permit differentiation to every order. For \(n\ge1\),
\[
\boxed{
\begin{aligned}
\partial_{\kappa_R}^{\,n}\Delta(t;\kappa_R)
={}&(-1)^n\mathbb E\left[
\mathbf1_{\{T_L\le t\}}
(L^R_{T_L})^n e^{-\kappa_RL^R_{T_L}}
\right]\\
&+(-1)^n\mathbb E\left[
(L^R_{t\wedge T_L})^n
e^{-\kappa_RL^R_{t\wedge T_L}}
\right].
\end{aligned}}
\tag{14.1}
\]
Consequently,
\[
\boxed{
(-1)^n\partial_{\kappa_R}^{\,n}\Delta(t;\kappa_R)>0,
\qquad n\ge1,\ t>0.
}
\tag{14.2}
\]
In particular, the right-reactivity response is strictly decreasing, strictly convex, strictly third-order decreasing, and continues with alternating derivative signs. Equivalently,
\[
-\partial_{\kappa_R}\Delta(t;\kappa_R)
\]
is a completely monotone function of \(\kappa_R\).

The symmetric left-wall formula is
\[
\boxed{
\begin{aligned}
\partial_{\kappa_L}^{\,n}\Delta(t;\kappa_L)
={}&(-1)^{n+1}\mathbb E\left[
(L^L_{t\wedge T_R})^n
e^{-\kappa_LL^L_{t\wedge T_R}}
\right]\\
&+(-1)^{n+1}\mathbb E\left[
\mathbf1_{\{T_R\le t\}}
(L^L_{T_R})^n e^{-\kappa_LL^L_{T_R}}
\right],
\end{aligned}}
\tag{14.3}
\]
so
\[
\boxed{
(-1)^{n+1}\partial_{\kappa_L}^{\,n}\Delta(t;\kappa_L)>0,
\qquad n\ge1,\ t>0.
}
\tag{14.4}
\]
Thus \(\partial_{\kappa_L}\Delta\) is completely monotone in \(\kappa_L\).

All derivatives are justified by dominated differentiation: for finite \(t\), reflected local time has finite moments of every order, and \(x^ne^{-\kappa x}\) is bounded on \(x\ge0\) for every fixed \(\kappa>0\).

### 14.1 All-order signed Taylor remainder

For a right-reactivity increment \(\delta\) with \(\kappa_R+\delta>0\), Taylor's theorem with integral remainder gives
\[
\Delta(t;\kappa_R+\delta)
=\sum_{j=0}^{N-1}
\frac{\delta^j}{j!}\partial_{\kappa_R}^{\,j}
\Delta(t;\kappa_R)
+\frac{\delta^N}{(N-1)!}
\int_0^1(1-s)^{N-1}
\partial_{\kappa_R}^{\,N}
\Delta(t;\kappa_R+s\delta)\,ds.
\tag{14.5}
\]
The sign of the remainder is known exactly from (14.2):
\[
\operatorname{sgn}R_N
=\operatorname{sgn}\bigl[(-1)^N\delta^N\bigr].
\]
For \(\delta>0\), this is positive for even \(N\) and negative for odd \(N\). The left-reactivity remainder has the opposite alternating pattern.

This gives a hierarchy of rigorous one-sided Taylor bounds in Robin reactivity. It is an analytic alternative to independently enclosing the full response at a dense set of parameter nodes.
