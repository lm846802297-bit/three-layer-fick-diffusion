# Local parameter stability of the capture-order reversal count

## 1. Parameter family and baseline

Keep the release point at \(x_0=1/2\), which remains the interface between layers 2 and 3. Let the interface inside the left half move to \(x=z\), so that
\[
w_1=z,\qquad w_2=\frac12-z,\qquad w_3=\frac12.
\]
Allow the three diffusivities and the two Robin rates to vary independently:
\[
\theta=(D_1,D_2,D_3,z,\kappa_L,\kappa_R).
\]
The reference point is
\[
\theta_0=\left(25,\frac14,1,\frac{25}{66},4,4\right).
\]
All six coordinates are positive and \(0<z<1/2\).

Write
\[
\Delta_\theta(t)=A_L(t;\theta)-A_R(t;\theta).
\]
The two branch resistances, including the Robin wall resistance, are
\[
\mathcal R_L(\theta)
=\frac1{\kappa_L}+\frac{z}{D_1}
+\frac{1/2-z}{D_2},
\qquad
\mathcal R_R(\theta)
=\frac1{\kappa_R}+\frac{1}{2D_3}.
\]
The zero-frequency splitting probabilities are
\[
A_L(\infty;\theta)
=\frac{\mathcal R_R}{\mathcal R_L+\mathcal R_R},
\qquad
A_R(\infty;\theta)
=\frac{\mathcal R_L}{\mathcal R_L+\mathcal R_R}.
\]
Thus the static capture imbalance is
\[
\boxed{
d_\infty(\theta):=\Delta_\theta(\infty)
=\frac{\mathcal R_R(\theta)-\mathcal R_L(\theta)}
{\mathcal R_L(\theta)+\mathcal R_R(\theta)}.
}
\]
At the reference point, both resistances equal \(3/4\), and \(d_\infty(\theta_0)=0\). Moreover,
\[
\partial_{\kappa_R}d_\infty(\theta_0)=-\frac1{24}\ne0,
\]
so the static-tie set \(d_\infty=0\) is a smooth codimension-one hypersurface near \(\theta_0\).

The optical lengths from the source to the two walls are
\[
d_L(\theta)=\frac{z}{\sqrt{D_1}}
+\frac{1/2-z}{\sqrt{D_2}},
\qquad
d_R(\theta)=\frac{1}{2\sqrt{D_3}}.
\]
At \(\theta_0\),
\[
d_L=\frac7{22}<\frac12=d_R.
\]
This strict optical gap is the short-time ordering condition used below.

## 2. Local classification theorem

**Theorem (local one-/two-reversal classification).** There exists an open neighborhood \(U\) of \(\theta_0\) in the six-dimensional parameter space such that, for every \(\theta\in U\), the following statements hold.

1. Set \(P_L=A_L\), \(P_R=A_R\), and define the physical first-mode filters
   \[
   G_L=P_L+\frac{P_L'}{\lambda_1(\theta)},\qquad
   G_R=P_R+\frac{P_R'}{\lambda_1(\theta)},\qquad
   r_\theta(t)=\frac{G_R'(t;\theta)}{G_L'(t;\theta)}.
   \]
   The ratio \(r_\theta\) has exactly one positive component. Its right endpoint \(t_\star(\theta)\) is a simple zero, and \(r_\theta\) has a unique nondegenerate maximum \(t_m(\theta)\) on that component. Both \(t_\star\) and \(t_m\) depend smoothly on \(\theta\).

2. The physical capture difference \(\Delta_\theta=A_L-A_R\) has one finite-time simple zero \(\tau_1(\theta)\), smoothly continued from the reference crossing. Its total number of positive-time zeros is
   \[
   \boxed{
   N_{\rm cross}(\theta)=
   \begin{cases}
   1,&d_\infty(\theta)\le0,\\[2mm]
   2,&d_\infty(\theta)>0.
   \end{cases}}
   \]
   Every zero counted here is simple.

3. When \(d_\infty(\theta)>0\), the second zero \(\tau_2(\theta)\) is a late-time crossing and
   \[
   \tau_2(\theta)\longrightarrow\infty
   \quad\text{as}\quad d_\infty(\theta)\downarrow0.
   \]
   The first finite crossing remains in a compact time interval and converges to the reference crossing.

Consequently, the exactly-one-crossing result is stable on the equal-resistance hypersurface \(d_\infty=0\) and throughout its one-crossing side \(d_\infty<0\). On the opposite side \(d_\infty>0\), one additional crossing appears at a time that diverges as the static tie is approached.

The theorem is local: \(U\) is existential and no explicit six-dimensional radius is asserted.

## 3. Why the parameter dependence is smooth

For each layer, the transfer matrix for the state \((u,Du')^{\mathsf T}\) depends analytically on the spectral parameter, the layer width, and the positive diffusivity. The internal interface conditions are continuity of \(u\) and \(Du'\), so the full characteristic determinant
\[
\mathcal F(\lambda,\theta)
\]
is obtained by multiplying the three layer transfer matrices and imposing the two Robin boundary conditions.

The separated self-adjoint Sturm--Liouville eigenvalues are simple. Hence
\[
\partial_\lambda\mathcal F(\lambda_n(\theta_0),\theta_0)\ne0.
\]
The implicit-function theorem gives smooth (indeed analytic locally) eigenvalue branches:
\[
\partial_{\theta_j}\lambda_n
=-\frac{\partial_{\theta_j}\mathcal F}
{\partial_\lambda\mathcal F}
\bigg|_{\lambda=\lambda_n(\theta)}.
\]
The corresponding normalized eigenfunctions, wall traces, source traces, and modal coefficients also vary smoothly after fixing their signs. The same theorem gives the crossing sensitivities
\[
\partial_{\theta_j}\tau_1
=-\frac{\partial_{\theta_j}\Delta_\theta(\tau_1)}
{\partial_t\Delta_\theta(\tau_1)},
\qquad
\partial_{\theta_j}t_m
=-\frac{\partial_{\theta_j}\partial_t r_\theta(t_m)}
{\partial_t^2r_\theta(t_m)}.
\]

On a sufficiently small closed parameter box, \(D_{\min}>0\) uniformly. The Robin quadratic form and comparison with the Neumann Laplacian give a uniform lower bound
\[
\lambda_n(\theta)\ge c_0(n-1)^2
\]
with \(c_0>0\). The one-dimensional trace estimate bounds normalized eigenfunction values at the walls and source by a fixed polynomial in \(\lambda_n\). Therefore the heat-kernel and boundary-flux spectral series, together with the time derivatives needed below, converge locally uniformly on every compact interval \(t\ge\varepsilon>0\). This supplies the required joint continuity in \((t,\theta)\).

These are the standard parameter-dependence mechanisms for regular Sturm--Liouville problems with moving interfaces; the transfer-matrix formulation makes them explicit for the present piecewise-constant model.

## 4. Uniform short-time control

The optical gap \(d_R(\theta)>d_L(\theta)\) persists after shrinking \(U\). The directed half-solutions and the Green-function denominator are finite sums of exponentials in \(q=\sqrt{s}\) with parameter-dependent coefficients. The coefficient of the direct, all-forward propagation path is strictly positive at \(\theta_0\), and remains bounded away from zero on a sufficiently small closed parameter box.

After factoring the direct optical exponential, the reflected paths are bounded by
\[
O(e^{-\delta\operatorname{Re}q})
\]
for a common \(\delta>0\), while the Robin factors differ from their high-frequency limits by \(O(|q|^{-1})\). Cauchy estimates on a disk of radius proportional to \(\operatorname{Re}q\), followed by inversion on
\[
q=\frac{d_i(\theta)}{2t}+\frac{iv}{\sqrt t},
\]
give uniform saddle expansions. In particular, the physical boundary fluxes satisfy
\[
A_i'(t;\theta)
=C_i(\theta)t^{-1/2}
\exp\!\left[-\frac{d_i(\theta)^2}{4t}\right]
\bigl(1+O(t)\bigr),
\qquad C_i(\theta)>0,
\]
with the error and the derivatives needed below uniform on \(U\).

The first-mode-filtered derivatives have the corresponding form
\[
G_i'(t;\theta)
=\widetilde C_i(\theta)t^{-5/2}
\exp\!\left[-\frac{d_i(\theta)^2}{4t}\right]
\bigl(1+O(\sqrt t)\bigr),
\qquad \widetilde C_i(\theta)>0.
\]
Consequently,
\[
(\log r_\theta)'(t)
=\frac{d_R(\theta)^2-d_L(\theta)^2}{4t^2}
+O(t^{-1/2})>0
\]
for all sufficiently small \(t>0\), uniformly in \(\theta\in U\). Also
\[
\frac{A_R'(t;\theta)}{A_L'(t;\theta)}\to0
\]
uniformly, so
\[
\Delta_\theta(t)>0
\]
for all sufficiently small positive times. Thus no additional crossing can enter from \(t=0\).

## 5. Uniform late-time control

Let \(\phi_n(\cdot;\theta)\) be real \(L^2(0,1)\)-normalized eigenfunctions. The modal expansion of the physical capture difference is
\[
\Delta_\theta(t)
=d_\infty(\theta)
-\sum_{n\ge1}a_n(\theta)e^{-\lambda_n(\theta)t},
\]
where
\[
a_n(\theta)
=\frac{\phi_n(1/2;\theta)}
{\lambda_n(\theta)}
\left[
\kappa_L\phi_n(0;\theta)
-\kappa_R\phi_n(1;\theta)
\right].
\]
At the reference point,
\[
a_1(\theta_0)=c_1,\qquad
0.08360<c_1<0.08361.
\]
Thus \(a_1\) remains strictly positive on a sufficiently small neighborhood \(U\). The spectral gap between \(\lambda_1\) and \(\lambda_2\), together with the uniform eigenfunction trace bounds, gives
\[
\Delta_\theta'(t)
=\lambda_1(\theta)a_1(\theta)e^{-\lambda_1(\theta)t}
+O(e^{-\lambda_2(\theta)t})>0
\]
for all \(t\ge T\), with one common \(T<\infty\) and all \(\theta\in U\).

The same modal expansion shows that the ground mode cancels in each \(G_i'\). The second-mode amplitudes have opposite nonzero signs at the reference point: \(G_L'>0\) and \(G_R'<0\) on the late tail. These signs and the gap to the next mode persist locally. Hence \(G_L'>0\), \(G_R'<0\), and \(r_\theta<0\) for all \(t\ge T\), uniformly after shrinking \(U\).

## 6. Continuation on the finite-time interval

At \(\theta_0\), the current main theorem establishes:

- \(r_{\theta_0}>0\) on \((0,t_\star)\), with \(r_{\theta_0}(0+)=r_{\theta_0}(t_\star)=0\);
- \((\log r_{\theta_0})''<0\) on its positive component;
- the zero at \(t_\star\) is simple, since the threshold function has strictly negative derivative there;
- the unique maximum is nondegenerate;
- \(\Delta_{\theta_0}\) has exactly one simple positive-time zero \(\tau_0\), with \(\Delta_{\theta_0}'(\tau_0)<0\).

Choose the common short and late cutoffs from Sections 4 and 5. On the remaining compact time interval, the spectral series gives joint \(C^2\) continuity of \(r_\theta\) and \(C^1\) continuity of \(\Delta_\theta\).

Away from small disjoint neighborhoods of the reference maximum, the reference sign of \(r'\) is strict and has a positive compact minimum in absolute value. Near the maximum, \(r_{\theta_0}''<0\), so this strict concavity persists locally and gives exactly one critical point. Similarly, the simple zero of \(r_{\theta_0}\) persists by the implicit-function theorem, with its crossing direction unchanged. The short- and late-time estimates exclude additional positive components. This proves the unique positive lobe and its nondegenerate maximum throughout a sufficiently small \(U\).

For the physical difference, the short-time estimate gives a uniform positive sign. On the compact interval away from \(\tau_0\), the baseline sign is strict and persists. Near \(\tau_0\), the implicit-function theorem and \(\Delta_{\theta_0}'(\tau_0)<0\) give exactly one simple finite-time zero \(\tau_1(\theta)\). By construction, \(\Delta_\theta(T)<0\) for a common late cutoff \(T\).

The first-mode identity
\[
\frac{d}{dt}\!\left(e^{\lambda_1t}\Delta_\theta(t)\right)
=\lambda_1e^{\lambda_1t}(G_L-G_R)
\]
and \(G_L'>0\) give
\[
(G_L-G_R)'=G_L'(1-r_\theta).
\]
A single-peaked positive component of \(r_\theta\) makes the level equation \(r_\theta=1\) have at most two positive solutions. Since \(G_L(0)=G_R(0)=0\), two applications of Rolle's theorem imply that \(\Delta_\theta\) has at most two positive-time zeros.

Section 5 shows that \(\Delta_\theta\) is strictly increasing on \([T,\infty)\). It increases from a negative value to its limit \(d_\infty(\theta)\). Therefore:
- if \(d_\infty(\theta)\le0\), it has no further finite zero;
- if \(d_\infty(\theta)>0\), it has exactly one further zero, and that zero is simple.

This proves the stated one-/two-crossing classification. The proof uses the fixed-case theorem as the seed, but the parameter extension itself is by analytic endpoint control, spectral continuity, and the implicit-function theorem.

## 7. The late crossing escapes logarithmically

For \(d_\infty(\theta)>0\), write the late expansion as
\[
\Delta_\theta(t)
=d_\infty-a_1e^{-\lambda_1t}
-a_2e^{-\lambda_2t}
+O(e^{-\lambda_3t}),
\]
where all coefficients and eigenvalues are evaluated at the perturbed parameter. Shrink \(U\) so that
\[
1<p:=\frac{\lambda_2}{\lambda_1}
<\rho:=\frac{\lambda_3}{\lambda_1},
\qquad \rho-p\ge\eta>0,
\]
and \(a_1\) has a positive lower bound. The spectral tail and its first two derivatives are then locally uniform.

Set
\[
x=e^{-\lambda_1t},\qquad
x_0=\frac{d_\infty}{a_1}.
\]
At the late root,
\[
-d_\infty+a_1x+a_2x^p+O(x^\rho)=0.
\]
The uniform remainder first gives \(x/x_0\to1\), and a second expansion gives
\[
x=x_0-\frac{a_2}{a_1}x_0^p
+O\!\left(x_0^{\min(2p-1,\rho)}\right).
\]
Consequently,
\[
\boxed{
t_2
=\frac1{\lambda_1}\log\frac{a_1}{d_\infty}
+\frac{a_2}{\lambda_1a_1}
\left(\frac{d_\infty}{a_1}\right)^{p-1}
+O\!\left[
\left(\frac{d_\infty}{a_1}\right)^{\min(2p-2,\rho-1)}
\right].
}
\]
All spectral quantities in this formula belong to the perturbed system. This form is locally uniform and remains valid for parameter paths approaching the static-tie surface tangentially.

For the transverse path that fixes all baseline parameters except \(\kappa_R\),
\[
d_\infty(\kappa_R)
=\frac{4-\kappa_R}{4+5\kappa_R}
=\frac{4-\kappa_R}{24}
+O((4-\kappa_R)^2).
\]
Thus, as \(\kappa_R\uparrow4\) from below,
\[
\boxed{
t_2(\kappa_R)
=\frac1{\lambda_{1,0}}
\log\!\left(\frac{24a_{1,0}}{4-\kappa_R}\right)+o(1).
}
\]
The extra crossing is lost at infinite time, not through a finite-time tangency.

## 8. Literature and reusable methods

The parameter extension uses standard tools that have already been developed for Sturm--Liouville families with moving interfaces:

- Zhang and Wang, “Dependence of eigenvalues of Sturm--Liouville problems with interface conditions,” *Applied Mathematics and Computation* **265** (2015), 31–39, DOI: [10.1016/j.amc.2015.05.002](https://doi.org/10.1016/j.amc.2015.05.002). They establish continuous and smooth dependence of eigenvalues and normalized eigenfunctions on coefficients, boundary data, and interface parameters.
- Elbert and Muldoon, “On the Derivative with Respect to a Parameter of a Zero of a Sturm--Liouville Function,” *SIAM Journal on Mathematical Analysis* **25** (1994), 354–364, DOI: [10.1137/S0036141092228878](https://doi.org/10.1137/S0036141092228878). Their zero-sensitivity formula is a reusable route to parameter derivatives of simple characteristic roots.
- NIST DLMF, §1.13(ii), [Equations with a Parameter](https://dlmf.nist.gov/1.13.ii), records the analytic dependence of ODE solutions on parameters.

These results supply the spectral and transfer-function regularity. The new model-specific content is the combination of the optical endpoint ordering, the nonzero first-mode contrast, and the finite-time simple crossing from the current main theorem.

## 9. What is proved and what remains quantitative

Established at the qualitative local level:
- an open six-parameter neighborhood with the one-/two-crossing classification;
- persistence of the unique positive component and nondegenerate maximum of \(r_\theta\);
- persistence of the finite capture crossing;
- the late crossing's logarithmic escape law.

The neighborhood radius is not explicit. The existing interval certificate for independent wall rates on \([3.99999,4.00001]^2\) certifies the auxiliary reversed-hazard inequality for the fixed geometry; it does not by itself certify the full filtered-ratio peak over that wall box, nor a six-dimensional parameter box. An explicit parameter box would require a new interval enclosure of the filtered-ratio derivative and its endpoint controls. No such calculation is needed for the qualitative theorem above.

No new spectral roots, residues, interval panels, or parameter grids are computed in this note. The fixed-case input is the current main theorem and its already archived exact-one certificate.
