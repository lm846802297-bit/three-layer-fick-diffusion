> **Q1 status update (2026-12-11).** The explicit persistence radius for the certified six-dimensional Q1 box has now been evaluated using the 46-mode response jet, differentiated spectral tail, and the short-time and moving-threshold certificates. The Q1-specific central persistence radius exceeds \(1.3178\times10^{-6}\), while the physical Q1 relative radius is below \(1.7395\times10^{-9}\). The general preliminary-ball theorem in this note remains a broader result: its endpoint constants and radius for arbitrary compact parameter balls are not claimed here.

# Quantitative persistence of the filtered-response log-concavity

## 1. Purpose

The fixed benchmark has a fully certified strict log-concavity theorem for the filtered derivative-response ratio
\[
r_\theta(t)=\frac{G_R'(t;\theta)}{G_L'(t;\theta)}.
\]
The six-parameter local classification requires this shape property to persist under perturbation. This note reduces that task to parameter-derivative bounds on a compact time interval plus uniform optical endpoint estimates. It gives an explicit radius formula once those analytic bounds are supplied.

## 2. Moving-endpoint normalization

Let \(\theta_0\) be the equal-resistance benchmark, and let
\[
g_\theta(t)=\log r_\theta(t)
\]
on the positive component of \(r_\theta\). Suppose its right endpoint \(t_*(\theta)\) is defined by a scalar threshold equation
\[
q_\theta(t_*(\theta))=0,\qquad
q_\theta(t)=h_{T,\theta}(t)-\alpha(\theta),
\]
with
\[
q_{\theta_0}'(t_*(\theta_0))<0.
\]
The implicit-function theorem gives a smooth endpoint \(t_*(\theta)\) near \(\theta_0\).

Map the moving interval \((0,t_*(\theta))\) to the fixed interval \((0,1)\) by
\[
t=s\,t_*(\theta),
\]
and define the rescaled curvature
\[
\boxed{
\Psi(s,\theta)
=t_*(\theta)^2
g_\theta''(s\,t_*(\theta)).
}
\tag{2.1}
\]
Since \(t_*(\theta)^2>0\), strict negativity of \(\Psi\) is equivalent to strict log-concavity of \(r_\theta\) on its positive component.

## 3. Endpoint asymptotics

For the three-layer benchmark, the optical endpoint factorization gives
\[
r_{\theta_0}(t)
=C_0\exp\left(-\frac{\delta_{\rm opt}}t\right)(1+o(1)),
\qquad
\delta_{\rm opt}=\beta_T-\beta_X=\frac9{242}>0,
\]
up to a positive factor with a regular asymptotic expansion. Consequently,
\[
\boxed{
g_{\theta_0}''(t)
=-\frac{2\delta_{\rm opt}}{t^3}
+O(t^{-2})
\qquad(t\downarrow0).
}
\tag{3.1}
\]

At the right endpoint, the threshold is simple:
\[
q_\theta(t)
=-q_\theta'(t_*(\theta))(t_*(\theta)-t)
+O((t_*(\theta)-t)^2),
\]
with \(-q_\theta'(t_*)>0\). All other factors in the exact factorization of \(r_\theta\) remain positive and smooth at \(t_*\). Thus
\[
r_\theta(t)
=C_*(\theta)(t_*(\theta)-t)
\left[1+O(t_*(\theta)-t)\right],
\qquad C_*(\theta)>0,
\]
and
\[
\boxed{
g_\theta''(t)
=-\frac1{(t_*(\theta)-t)^2}+O(1)
\qquad(t\uparrow t_*(\theta)).
}
\tag{3.2}
\]
The leading coefficients in (3.1)--(3.2) are strictly negative and persist uniformly on a sufficiently small parameter neighborhood, provided the optical gap and the simple threshold condition persist.

## 4. Quantitative persistence lemma

Fix \(0<\eta<1/2\) and let
\[
K_\eta=[\eta,1-\eta].
\]
The baseline theorem gives
\[
\Psi(s,\theta_0)<0\qquad(0<s<1).
\]
By compactness, define the positive curvature margin
\[
\boxed{
m_\eta
=-\max_{s\in K_\eta}\Psi(s,\theta_0)>0.
}
\tag{4.1}
\]
Choose a preliminary admissible closed ball \(B_{\bar\rho}(\theta_0)\) on which the threshold remains simple, the optical gap remains positive, and all denominators in \(\Psi\) stay nonzero. Define
\[
M_\eta=
\sup_{(s,\theta)\in K_\eta\times B_{\bar\rho}(\theta_0)}
\|\nabla_\theta\Psi(s,\theta)\|<\infty.
\tag{4.2}
\]
Then the mean-value theorem gives
\[
\Psi(s,\theta)
\le -m_\eta+M_\eta\|\theta-\theta_0\|.
\]
Therefore
\[
\boxed{
\|\theta-\theta_0\|
\le\frac{m_\eta}{2M_\eta}
\quad\Longrightarrow\quad
\Psi(s,\theta)\le-\frac{m_\eta}{2}
\quad(s\in K_\eta).
}
\tag{4.3}
\]
If \(M_\eta=0\), the compact-region curvature is unchanged and this restriction is unnecessary.

Assume in addition that the optical and threshold expansions are uniform on \(B_{\bar\rho}(\theta_0)\), with their leading coefficients bounded away from zero and their remainders bounded by common constants. Then there exist endpoint cutoffs \(\eta_0,\eta_1>0\) and radii \(\rho_0,\rho_1>0\) such that
\[
\Psi(s,\theta)<0
\]
for \(0<s\le\eta_0\) whenever \(\|\theta-\theta_0\|\le\rho_0\), and for \(1-\eta_1\le s<1\) whenever \(\|\theta-\theta_0\|\le\rho_1\).

Combining the three regions gives the explicit persistence radius
\[
\boxed{
\rho_*=
\min\left\{
\rho_0,\rho_1,\bar\rho,
\frac{m_\eta}{2M_\eta}
\right\}>0,
}
\tag{4.4}
\]
where the preliminary ball \(B_{\bar\rho}(\theta_0)\) is chosen to keep all diffusivities, widths, reactivities, the optical gap, and the simple threshold inside their admissible domains.

For every \(\theta\) with \(\|\theta-\theta_0\|\le\rho_*\),
\[
\boxed{
(\log r_\theta)''(t)<0
\qquad(0<t<t_*(\theta)).
}
\tag{4.5}
\]

### Proof

The endpoint neighborhoods are controlled by the uniform asymptotic expansions (3.1)--(3.2). On the remaining compact interval, (4.2) and the mean-value theorem give (4.3). The minimum radius (4.4) makes all three estimates hold simultaneously. This proves (4.5). \(\square\)

## 5. Consequences for the crossing theorem

The endpoint asymptotics give
\[
r_\theta(0+)=r_\theta(t_*(\theta))=0.
\]
If, in addition, the reverse-hazard threshold remains globally monotone, so that \(h_{T,\theta}'<0\) and \(h_{T,\theta}(t)\to0\) as \(t\to\infty\), then \(r_\theta(t)<0\) for every \(t>t_*(\theta)\). Strict log-concavity on the positive component therefore implies a unique nondegenerate maximum. For every \(\gamma>0\), the level equation
\[
r_\theta(t)=\gamma
\]
has at most two positive-time roots. With the exact first-mode/Rolle identities, this gives the at-most-two-zero theorem for the physical cumulative-capture difference.

Combining the short-time optical ordering, the simple finite crossing, and uniform late-time ground-mode dominance then gives the one-/two-crossing classification by the sign of \(d_\infty(\theta)\).

## 6. How to obtain the derivative bound \(M_\eta\)

The new spectral sensitivity theorem supplies the required first parameter derivatives of \(A_L,A_R\), their modal coefficients, and the eigenvalues. Since
\[
G_i'=F_i'+\frac{F_i''}{\lambda_1},
\]
one has
\[
\partial_\alpha G_i'
=\partial_\alpha F_i'
+\frac{\partial_\alpha F_i''}{\lambda_1}
-\frac{F_i''\,\partial_\alpha\lambda_1}{\lambda_1^2}.
\]
Hence
\[
\partial_\alpha\log r_\theta
=\frac{\partial_\alpha G_R'}{G_R'}
-\frac{\partial_\alpha G_L'}{G_L'}.
\]
Differentiating twice in time gives \(\partial_\alpha\Psi\). On \(K_\eta\), all denominators are bounded away from zero, and the modal series for these derivatives converge uniformly. This yields a finite analytic bound \(M_\eta\).

The remaining quantitative inputs are an explicit bound on these parameter derivatives over the preliminary compact parameter ball, uniform constants in the two endpoint expansions, and persistence of the global reverse-hazard monotonicity that fixes the sign of the ratio after its threshold. The proof does not require a new parameter grid or a repeated time scan.

## 7. Status

- Baseline strict log-concavity: already proved and archived.
- Smooth motion of the simple threshold endpoint: follows from the implicit-function theorem.
- Compact-region persistence: reduced to the explicit bound \(M_\eta\) and the baseline margin \(m_\eta\).
- Short- and threshold-end persistence: reduced to uniform optical and simple-zero asymptotics.
- Explicit six-dimensional radius: not yet evaluated.

This note is a theorem-level reduction of the remaining six-parameter problem. It introduces no new numerical certification claim.


### 6.1 Explicit formula for the parameter derivative of the rescaled curvature

Put
\[
P_i(t;\theta)=G_i'(t;\theta),\qquad
g(t,\theta)=\log r_\theta(t)
=\log P_R(t;\theta)-\log P_L(t;\theta).
\]
The right endpoint of the positive component is the simple zero
\[
P_R(t_*(\theta);\theta)=0,\qquad
\partial_tP_R(t_*(\theta);\theta)<0.
\]
Thus its parameter derivative is
\[
\boxed{
\partial_\alpha t_*(\theta)
=-\frac{\partial_\alpha P_R(t_*;\theta)}
{\partial_tP_R(t_*;\theta)}.
}
\tag{6.1}
\]
For \(t=s\,t_*(\theta)\), define
\[
g_{tt}=\partial_t^2g,\qquad
g_{ttt}=\partial_t^3g.
\]
At fixed \(t\),
\[
\boxed{
\partial_\alpha g_{tt}
=
\partial_t^2\left(
\frac{\partial_\alpha P_R}{P_R}
-\frac{\partial_\alpha P_L}{P_L}
\right).
}
\tag{6.2}
\]
Differentiating (2.1) at fixed \(s\) gives the exact formula
\[
\boxed{
\begin{aligned}
\partial_\alpha\Psi(s,\theta)
={}&2t_*\partial_\alpha t_*\,g_{tt}(s t_*,\theta)\\
&+t_*^2\left[
\partial_\alpha g_{tt}(s t_*,\theta)
+s\,\partial_\alpha t_*\,g_{ttt}(s t_*,\theta)
\right].
\end{aligned}}
\tag{6.3}
\]
All terms in (6.1)--(6.3) are expressible through the individual normalized capture spectra (8.2)--(8.5) of the companion spectral-sensitivity theorem. In particular, the compact-region constant \(M_\eta\) can be obtained from uniform bounds on:
- \(P_L,P_R\) and their first three time derivatives;
- \(\partial_\alpha P_L,\partial_\alpha P_R\) and their first two time derivatives;
- \(\partial_\alpha t_*\), using the nonzero endpoint slope in (6.1).

The modal series for these quantities converge uniformly on \(K_\eta\) because \(t=s t_*(\theta)\) stays bounded away from zero and from the moving endpoint. This gives an explicit analytic recipe for \(M_\eta\), with no finite-difference approximation to \(\Psi\).
