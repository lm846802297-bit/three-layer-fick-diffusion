# Concavity and sensitivities of the principal Robin eigenvalue

## 1. Operator family

Fix the three layer intervals
\[
I_1=(0,z),\qquad I_2=(z,1/2),\qquad I_3=(1/2,1),
\]
with \(0<z<1/2\). Let \(D_i>0\) be constant on \(I_i\), and impose positive Robin reactivities \(\kappa_L,\kappa_R\) at the exterior walls. The positive self-adjoint operator is
\[
H_\theta u=-(D_\theta u')',
\]
with continuity of \(u\) and \(D_\theta u'\) at the interfaces and boundary conditions
\[
D_\theta(0)u'(0)=\kappa_Lu(0),\qquad
D_\theta(1)u'(1)=-\kappa_Ru(1).
\]
For fixed \(z\), its quadratic form on the parameter-independent domain \(H^1(0,1)\) is
\[
q_\theta[u,v]
=\sum_{i=1}^3D_i\int_{I_i}u'v'\,dx
+\kappa_Lu(0)v(0)+\kappa_Ru(1)v(1).
\]
Let
\[
0<\lambda_1(\theta)<\lambda_2(\theta)<\cdots
\]
be the simple eigenvalues, with real \(L^2\)-normalized eigenfunctions \(\phi_n\).

## 2. Theorem: joint concavity in diffusivities and wall reactivities

**Theorem 1.** For fixed interface position \(z\), the principal eigenvalue
\[
\lambda_1=\lambda_1(D_1,D_2,D_3,\kappa_L,\kappa_R)
\]
is strictly increasing in each of its five arguments and jointly concave in the five-dimensional parameter vector.

Its first derivatives are
\[
\boxed{
\begin{aligned}
\partial_{D_i}\lambda_1
&=\int_{I_i}|\phi_1'(x)|^2\,dx>0,\qquad i=1,2,3,\\
\partial_{\kappa_L}\lambda_1&=\phi_1(0)^2>0,\\
\partial_{\kappa_R}\lambda_1&=\phi_1(1)^2>0.
\end{aligned}}
\tag{2.1}
\]
For any direction
\[
v=(v_1,v_2,v_3,v_L,v_R)
\]
in this parameter space, define the symmetric form
\[
V_v[u,w]
=\sum_{i=1}^3v_i\int_{I_i}u'w'\,dx
+v_Lu(0)w(0)+v_Ru(1)w(1).
\]
Then the directional second derivative is
\[
\boxed{
D^2\lambda_1[v,v]
=2\sum_{m\ge2}
\frac{|V_v[\phi_m,\phi_1]|^2}{\lambda_1-\lambda_m}
\le0.
}
\tag{2.2}
\]
Thus the Hessian of \(\lambda_1\) in the five affine form parameters is negative semidefinite. It is strictly negative in any direction \(v\) for which at least one off-diagonal matrix element \(V_v[\phi_m,\phi_1]\) is nonzero.

### Proof

The form is affine in the five parameters and has a common form domain. The principal eigenvalue is the Rayleigh infimum
\[
\lambda_1(\theta)
=\inf_{\|u\|_2=1}q_\theta[u,u].
\]
An infimum of affine functions is concave, proving joint concavity.

The Hellmann--Feynman formula for a simple eigenvalue gives
\[
D\lambda_1[v]=V_v[\phi_1,\phi_1],
\]
which yields (2.1). The boundary traces of the positive ground state are strictly positive. Also \(\phi_1'\) cannot vanish identically on any layer: otherwise the eigenvalue equation on that layer would give \(\lambda_1\phi_1=0\), contradicting positivity. Hence all five first derivatives are strictly positive.

For the second derivative, differentiate the eigenvalue equation in the direction \(v\), choose the phase by
\[
\langle\phi_1,D_v\phi_1\rangle=0,
\]
and expand
\[
D_v\phi_1
=\sum_{m\ge2}
\frac{V_v[\phi_m,\phi_1]}{\lambda_1-\lambda_m}\phi_m.
\]
A second differentiation gives (2.2). Every denominator is negative because \(\lambda_m>\lambda_1\). The series converges for this regular one-dimensional Sturm--Liouville form family. \(\square\)

## 3. Explicit sensitivity formulas

For a single parameter, (2.2) gives
\[
\boxed{
\begin{aligned}
\partial_{\kappa_R}^2\lambda_1
&=2\phi_1(1)^2
\sum_{m\ge2}\frac{\phi_m(1)^2}{\lambda_1-\lambda_m}<0,\\
\partial_{\kappa_L}^2\lambda_1
&=2\phi_1(0)^2
\sum_{m\ge2}\frac{\phi_m(0)^2}{\lambda_1-\lambda_m}<0.
\end{aligned}}
\tag{3.1}
\]
For the diffusivity \(D_i\), set
\[
V^{(i)}_{mn}=\int_{I_i}\phi_m'(x)\phi_n'(x)\,dx.
\]
Then
\[
\boxed{
\partial_{D_i}^2\lambda_1
=2\sum_{m\ge2}
\frac{|V^{(i)}_{m1}|^2}{\lambda_1-\lambda_m}\le0.
}
\tag{3.2}
\]
Mixed derivatives are
\[
\boxed{
\partial_{\alpha}\partial_{\beta}\lambda_1
=2\sum_{m\ge2}
\frac{V^{(\alpha)}_{m1}V^{(\beta)}_{m1}}
{\lambda_1-\lambda_m},
}
\tag{3.3}
\]
where \(\alpha,\beta\) range over the five affine form parameters.

The first eigenfunction sensitivity is
\[
\boxed{
\partial_\alpha\phi_1(x)
=\sum_{m\ge2}
\frac{V^{(\alpha)}_{m1}}{\lambda_1-\lambda_m}\phi_m(x),
}
\tag{3.4}
\]
under the same phase convention. In particular, the Robin-wall formula is
\[
\partial_{\kappa_R}\phi_1(x)
=\phi_1(1)\sum_{m\ge2}
\frac{\phi_m(1)\phi_m(x)}{\lambda_1-\lambda_m}.
\]

## 4. Consequences for late-time capture asymptotics

Suppose the physical capture difference has a uniform ground-mode expansion near a static-tie point:
\[
\Delta(t;\theta)
=d_\infty(\theta)-a_1(\theta)e^{-\lambda_1(\theta)t}
+O(e^{-\lambda_2(\theta)t}),
\qquad a_1>0.
\]
The late crossing is controlled by \(\lambda_1\) and \(a_1\). Theorem 1 supplies the exact first and second derivatives of \(\lambda_1\) with respect to all diffusivities and both Robin reactivities, without finite differences or parameter-grid scans.

For example, with geometry fixed,
\[
\partial_{\kappa_R}\lambda_1=\phi_1(1)^2>0,\qquad
\partial_{\kappa_R}^2\lambda_1<0.
\]
Thus increasing the right reactivity raises the leading decay rate, while the rate of increase decreases. This spectral concavity enters the first correction to the logarithmic escape law of the late crossing.

## 5. Interface-position sensitivity

The interface coordinate \(z\) changes the coefficient partition and is not an affine form parameter. The transfer matrix nevertheless depends analytically on \(z\). Let
\[
\mathcal F(\lambda;D_1,D_2,D_3,z,\kappa_L,\kappa_R)=0
\]
be the characteristic determinant obtained by propagating the state \((u,Du')^{\mathsf T}\) through the three layers and imposing the two Robin conditions. Simplicity of each eigenvalue gives
\[
\boxed{
\partial_z\lambda_n
=-\frac{\partial_z\mathcal F(\lambda_n;\theta)}
{\partial_\lambda\mathcal F(\lambda_n;\theta)}.
}
\tag{5.1}
\]
This is an exact analytic sensitivity formula. Unlike the five affine form parameters, no concavity in \(z\) is asserted here.

## 6. Research consequence

The five-parameter spectral sensitivity problem has an analytic solution:

- strict monotonicity of the principal decay rate in all three diffusivities and both wall reactivities;
- joint concavity in those five parameters;
- convergent spectral formulas for first and second derivatives;
- an analytic characteristic-determinant formula for the remaining interface coordinate.

This provides the spectral part of a reusable six-parameter perturbation theory. The capture-crossing count still requires the filtered-response shape theorem and the uniform short-/late-time endpoint conditions; the present theorem supplies their eigenvalue-sensitivity input.
