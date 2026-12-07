# Spectral sensitivity of the physical capture response and its crossing times

## 1. Spectral representation

Fix the release point \(x_0=1/2\) and the three-layer Fick--Robin geometry. Let
\[
\theta=(D_1,D_2,D_3,z,\kappa_L,\kappa_R)
\]
vary in a compact subset of the positive parameter domain. The physical cumulative-capture difference has the spectral representation
\[
\boxed{
\Delta(t;\theta)
=d_\infty(\theta)-\sum_{n\ge1}
a_n(\theta)e^{-\lambda_n(\theta)t},
}
\tag{1.1}
\]
where
\[
d_\infty(\theta)=
\frac{\mathcal R_R(\theta)-\mathcal R_L(\theta)}
{\mathcal R_R(\theta)+\mathcal R_L(\theta)}
\]
and
\[
\boxed{
a_n(\theta)=
\frac{\phi_n(x_0;\theta)}{\lambda_n(\theta)}
\left[
\kappa_L\phi_n(0;\theta)
-\kappa_R\phi_n(1;\theta)
\right].
}
\tag{1.2}
\]
The eigenfunctions are real and \(L^2\)-normalized, with a locally fixed sign convention.

## 2. Eigenvalue and eigenfunction derivatives

For fixed interface position \(z\), define the perturbation forms
\[
\begin{aligned}
V^{(D_i)}[u,v]&=\int_{I_i}u'v'\,dx,\\
V^{(\kappa_L)}[u,v]&=u(0)v(0),\\
V^{(\kappa_R)}[u,v]&=u(1)v(1).
\end{aligned}
\]
For any one of the five affine form parameters \(\alpha\in\{D_1,D_2,D_3,\kappa_L,\kappa_R\}\), the Hellmann--Feynman and eigenfunction perturbation formulas are
\[
\boxed{
\partial_\alpha\lambda_n
=V^{(\alpha)}[\phi_n,\phi_n],
}
\tag{2.1}
\]
\[
\boxed{
\partial_\alpha\phi_n(x)
=\sum_{m\ne n}
\frac{V^{(\alpha)}[\phi_m,\phi_n]}
{\lambda_n-\lambda_m}\phi_m(x),
}
\tag{2.2}
\]
under the phase convention
\(\langle\phi_n,\partial_\alpha\phi_n\rangle=0\).

For the moving interface coordinate \(z\), let
\[
\mathcal F(\lambda;\theta)=0
\]
be the characteristic determinant obtained from the three transfer matrices and the two Robin conditions. Then
\[
\boxed{
\partial_z\lambda_n
=-\frac{\partial_z\mathcal F(\lambda_n;\theta)}
{\partial_\lambda\mathcal F(\lambda_n;\theta)}.
}
\tag{2.3}
\]
The corresponding eigenfunction derivative is obtained by differentiating the transfer-matrix solution and its normalization. Equations (2.1)--(2.3) provide analytic sensitivities for all six coordinates.

## 3. Derivative of every modal amplitude

Put
\[
B_n(\theta)=
\kappa_L\phi_n(0;\theta)
-\kappa_R\phi_n(1;\theta).
\]
For any parameter coordinate \(\alpha\),
\[
\partial_\alpha B_n
=(\partial_\alpha\kappa_L)\phi_n(0)
+\kappa_L\partial_\alpha\phi_n(0)
-(\partial_\alpha\kappa_R)\phi_n(1)
-\kappa_R\partial_\alpha\phi_n(1).
\]
Differentiating (1.2) gives
\[
\boxed{
\partial_\alpha a_n
=
\frac{
(\partial_\alpha\phi_n(x_0))B_n
+\phi_n(x_0)\partial_\alpha B_n
}{\lambda_n}
-\frac{\partial_\alpha\lambda_n}{\lambda_n}a_n.
}
\tag{3.1}
\]
All quantities on the right are determined by the eigenpair sensitivity formulas.

## 4. Exact spectral formula for the capture-response sensitivity

Termwise differentiation of (1.1) gives
\[
\boxed{
\partial_\alpha\Delta(t;\theta)
=
\partial_\alpha d_\infty
-\sum_{n\ge1}
\left[
\partial_\alpha a_n
-t a_n\partial_\alpha\lambda_n
\right]e^{-\lambda_nt}.
}
\tag{4.1}
\]
The static term is explicit. With
\[
S=\mathcal R_L+\mathcal R_R,
\]
its derivatives are
\[
\boxed{
\begin{aligned}
\partial_{D_1}d_\infty
&=\frac{2\mathcal R_Rz}{D_1^2S^2},&
\partial_{D_2}d_\infty
&=\frac{2\mathcal R_R(1/2-z)}{D_2^2S^2},\\
\partial_{D_3}d_\infty
&=-\frac{\mathcal R_L}{D_3^2S^2},&
\partial_zd_\infty
&=\frac{2\mathcal R_R(1/D_2-1/D_1)}{S^2},\\
\partial_{\kappa_L}d_\infty
&=\frac{2\mathcal R_R}{\kappa_L^2S^2},&
\partial_{\kappa_R}d_\infty
&=-\frac{2\mathcal R_L}{\kappa_R^2S^2}.
\end{aligned}}
\tag{4.2}
\]

For every compact time interval \(0<t_-\le t\le t_+<\infty\), the spectral series in (1.1) and (4.1) converge locally uniformly in \((t,\theta)\), together with the derivatives needed below. This follows from the uniform eigenvalue growth, polynomial eigenfunction trace bounds, smooth parameter dependence of the transfer matrices, and exponential damping \(e^{-\lambda_nt_-}\).

## 5. Crossing-time sensitivity theorem

**Theorem.** Suppose \(\tau(\theta)>0\) is a simple zero of the physical capture difference:
\[
\Delta(\tau(\theta);\theta)=0,\qquad
\partial_t\Delta(\tau(\theta);\theta)\ne0.
\]
Then \(\tau\) is differentiable and
\[
\boxed{
\partial_\alpha\tau(\theta)
=-\frac{
\partial_\alpha d_\infty
-\sum_{n\ge1}
[\partial_\alpha a_n-\tau a_n\partial_\alpha\lambda_n]
e^{-\lambda_n\tau}
}{
\partial_t\Delta(\tau;\theta)
}.
}
\tag{5.1}
\]
The numerator is the exact parameter response of the physical capture difference; it includes the static splitting, modal-amplitude variation, and eigenvalue variation.

For a parameter direction \(v\), the second derivative is
\[
\boxed{
D_v^2\tau
=-\frac{
D_v^2\Delta
+2D_v\partial_t\Delta\,D_v\tau
+\partial_t^2\Delta\,(D_v\tau)^2
}{
\partial_t\Delta
}\bigg|_{t=\tau}.
}
\tag{5.2}
\]
Thus the curvature of a crossing branch is reduced to derivatives of the spectral response, with no finite-difference approximation to the crossing time.

### Proof

The parameter-dependent Sturm--Liouville eigenvalues are simple and the transfer matrices are analytic in all positive parameters. The spectral series and its first parameter derivatives converge locally uniformly for \(t\ge t_->0\). Hence \(\Delta\) is continuously differentiable near a simple positive-time zero. The implicit-function theorem gives
\[
\partial_\alpha\tau
=-\frac{\partial_\alpha\Delta}{\partial_t\Delta}.
\]
Substitution of (4.1) gives (5.1). Differentiating the identity
\(\Delta(\tau(\theta);\theta)=0\) twice along a parameter direction gives (5.2). \(\square\)

## 6. Specialization to Robin reactivities

The pathwise local-time theorem gives the strict signs
\[
\partial_{\kappa_L}\Delta(t;\theta)>0,\qquad
\partial_{\kappa_R}\Delta(t;\theta)<0
\quad(t>0).
\]
Therefore, at simple crossings,
\[
\boxed{
\begin{array}{c|cc}
&\kappa_L&\kappa_R\\ \hline
\partial\tau_1&>0&<0\\
\partial\tau_2&<0&>0
\end{array}}
\]
on the one-/two-crossing parameter region. Formula (5.1) provides the independent spectral expression for these same derivatives; agreement of the local-time and spectral representations is an analytic cross-check.

## 7. Role in a reusable parameter-stability theorem

The six-parameter stability problem is now separated into three analytic modules:

1. **Static module:** exact resistance imbalance and its gradient, equations (4.2).
2. **Spectral module:** eigenvalue and modal-amplitude derivatives, equations (2.1)--(3.1).
3. **Geometric module:** simple-root continuation and sensitivity, equations (5.1)--(5.2).

The remaining global ingredient is the filtered-response shape theorem on the desired parameter neighborhood. Once that shape condition and the uniform short-/late-time endpoint estimates are available, the crossing count and the motion of each root follow from the static module and the sensitivity formulas above.


## 8. Individual normalized capture spectra and filtered derivatives

Let \(x_L=0\), \(x_R=1\), and let \(\kappa_i\) denote the corresponding wall reactivity. The boundary flux identity and the heat-kernel expansion give
\[
A_i'(t;\theta)
=\kappa_i\sum_{n\ge1}
\phi_n(x_i;\theta)\phi_n(x_0;\theta)e^{-\lambda_n(\theta)t}.
\]
After integration,
\[
\boxed{
A_i(t;\theta)
=A_i(\infty;\theta)
-\sum_{n\ge1}c_{in}(\theta)e^{-\lambda_n(\theta)t},
\qquad
c_{in}=
\frac{\kappa_i\phi_n(x_i)\phi_n(x_0)}{\lambda_n}.
}
\tag{8.1}
\]
The static amplitudes are
\[
A_L(\infty)=\frac{\mathcal R_R}{\mathcal R_L+\mathcal R_R},
\qquad
A_R(\infty)=\frac{\mathcal R_L}{\mathcal R_L+\mathcal R_R}.
\]
Define normalized modal coefficients
\[
\bar c_{in}=\frac{c_{in}}{A_i(\infty)}.
\]
Then the normalized cumulative responses satisfy
\[
\boxed{
F_i(t;\theta)=1-\sum_{n\ge1}\bar c_{in}(\theta)e^{-\lambda_n(\theta)t}.
}
\tag{8.2}
\]
For any parameter coordinate \(\alpha\),
\[
\boxed{
\partial_\alpha F_i(t;\theta)
=-\sum_{n\ge1}
\left[
\partial_\alpha\bar c_{in}
-t\bar c_{in}\partial_\alpha\lambda_n
\right]e^{-\lambda_nt}.
}
\tag{8.3}
\]
Here
\[
\partial_\alpha\bar c_{in}
=\frac{\partial_\alpha c_{in}}{A_i(\infty)}
-\frac{c_{in}\partial_\alpha A_i(\infty)}
{A_i(\infty)^2},
\]
and \(\partial_\alpha c_{in}\) follows by differentiating (8.1) with the eigenpair formulas in Sections 2--3.

For the physical first-mode filter
\[
G_i=F_i+\frac{F_i'}{\lambda_1},
\]
its derivative is
\[
\boxed{
P_i(t;\theta):=G_i'(t;\theta)
=\sum_{n\ge2}b_{in}(\theta)e^{-\lambda_n(\theta)t},
\qquad
b_{in}=\bar c_{in}\lambda_n
\left(1-\frac{\lambda_n}{\lambda_1}\right).
}
\tag{8.4}
\]
The ground mode cancels exactly. Differentiating gives
\[
\boxed{
\partial_\alpha P_i
=\sum_{n\ge2}
\left[
\partial_\alpha b_{in}
-tb_{in}\partial_\alpha\lambda_n
\right]e^{-\lambda_nt}.
}
\tag{8.5}
\]
All these series and the time derivatives required for the filtered-curvature calculation converge locally uniformly on compact positive-time intervals. Equations (8.1)--(8.5) provide the individual-response inputs needed to evaluate the parameter derivative of the filtered ratio, rather than only the derivative of the difference \(A_L-A_R\).


## 9. Duhamel representation of diffusivity and interface sensitivities

The diffusivity and interface coordinates admit a direct semigroup representation, which complements the Robin local-time representation.

Let \(H_\theta\) be the positive self-adjoint operator associated with
\[
q_\theta[u,v]
=\sum_{i=1}^3D_i\int_{I_i}u'v'\,dx
+\kappa_Lu(0)v(0)+\kappa_Ru(1)v(1),
\]
and let \(K_\theta(t;x,y)\) be the heat kernel of \(e^{-tH_\theta}\). The capture flux is
\[
A_i'(t;\theta)=\kappa_iK_\theta(t;x_0,x_i),
\qquad x_L=0,\quad x_R=1.
\]
For a differentiable form perturbation \(V_\alpha=\partial_\alpha q_\theta\), the Duhamel formula gives
\[
\boxed{
\partial_\alpha K_\theta(t;x,y)
=-\int_0^t
V_\alpha\!\left[
K_\theta(t-s;x,\cdot),
K_\theta(s;\cdot,y)
\right]ds.
}
\tag{9.1}
\]
The pairing is the bilinear form \(V_\alpha\) evaluated on the two indicated heat-kernel sections. For \(s\in(0,t)\), both sections belong to the form domain; the endpoint integral is understood as its convergent improper limit.

For a layer diffusivity,
\[
V_{D_j}[u,v]=\int_{I_j}u'(x)v'(x)\,dx.
\]
Hence
\[
\boxed{
\partial_{D_j}K_\theta(t;x,y)
=-\int_0^t\!\int_{I_j}
\partial_\xi K_\theta(t-s;x,\xi)
\partial_\xi K_\theta(s;\xi,y)\,d\xi\,ds.
}
\tag{9.2}
\]
The moving interface \(z\) is a transmission-shape parameter. The derivative trace \(u'(z)\) is generally discontinuous, so the shape derivative must be expressed using the continuous flux
\[
J_u(z)=D_1u'(z-)=D_2u'(z+).
\]
For transmission solutions, differentiating the continuity and flux conditions at the moving interface and applying the Green identity gives
\[
\boxed{
V_z^{\rm shape}[u,v]
=\left(\frac1{D_1}-\frac1{D_2}\right)J_u(z)J_v(z).
}
\tag{9.3a}
\]
This is the Hadamard derivative of the transmission form, evaluated on heat-kernel sections for positive time. The corresponding kernel sensitivity is
\[
\boxed{
\partial_zK_\theta(t;x,y)
=-\left(\frac1{D_1}-\frac1{D_2}\right)
\int_0^t
J_{K_\theta(t-s;x,\cdot)}(z)
J_{K_\theta(s;\cdot,y)}(z)\,ds.
}
\tag{9.3}
\]
Equivalently, the interface shape derivative of a simple eigenvalue is
\[
\boxed{
\partial_z\lambda_n
=\left(\frac1{D_1}-\frac1{D_2}\right)
J_{\phi_n}(z)^2.
}
\tag{9.3b}
\]
The flux formulation is essential: replacing the two one-sided derivative traces by a single \(u'(z)\) is incorrect when \(D_1\ne D_2\).

Integrating the boundary flux gives the exact capture-response sensitivities:
\[
\boxed{
\partial_\alpha A_i(t;\theta)
=-\kappa_i\int_0^t da\int_0^{t-a}db\,
V_\alpha[
K_\theta(a;x_0,\cdot),
K_\theta(b;\cdot,x_i)
],
}
\tag{9.4}
\]
for \(\alpha\in\{D_1,D_2,D_3,z\}\). Equivalently, after reversing the order of integration,
\[
\boxed{
\partial_\alpha A_i(t;\theta)
=-\kappa_i\int_0^t da\int_0^{t-a}db\,
V_\alpha[
K_\theta(a;x_0,\cdot),
K_\theta(b;\cdot,x_i)
].
}
\tag{9.5}
\]
For \(i=L,R\), the boundary evaluation is interpreted through the continuous heat-kernel trace at \(x_i\).

### Proof

The closed forms \(q_\theta\) have the common domain \(H^1(0,1)\) and depend differentiably on \(D_1,D_2,D_3,\kappa_L,\kappa_R\). For the moving interface, the coefficient function is
\[
D_z(x)=D_1\mathbf1_{(0,z)}(x)
+D_2\mathbf1_{(z,1/2)}(x)
+D_3\mathbf1_{(1/2,1)}(x),
\]
so the moving-interface shape derivative on transmission-smooth functions is
\[
\partial_zq_z^{\rm shape}[u,v]
=\left(\frac1{D_1}-\frac1{D_2}\right)J_u(z)J_v(z),
\]
with the common flux \(J_u(z)=D_1u'(z-)=D_2u'(z+)\). The derivative is understood in the transmission-shape sense, not as a bounded derivative of the form on all of \(H^1(0,1)\).
The standard Duhamel identity for a differentiable self-adjoint form family is
\[
\partial_\alpha e^{-tH_\theta}
=-\int_0^t e^{-(t-s)H_\theta}
(\partial_\alpha H_\theta)
e^{-sH_\theta}\,ds
\]
in its form-pairing interpretation. Taking heat-kernel matrix elements yields (9.1), and substituting the explicit forms gives (9.2)--(9.3). Finally,
\[
A_i(t)=\kappa_i\int_0^tK_\theta(s;x_0,x_i)\,ds.
\]
Integrating (9.1) over the triangular time region and applying Fubini gives the triangular convolution region (a,b\ge0), (a+b\le t), yielding (9.4)--(9.5). \(\square\)

## 10. No universal sign for diffusivity or interface response

The integrands in (9.2)--(9.3) are products of two spatial heat-kernel gradients. Their signs depend on the two time arguments and on the source/observation locations. Therefore the Duhamel formulas provide exact sensitivities and rigorous bounds, but do not imply a coordinatewise monotonicity theorem for \(A_L-A_R\) under arbitrary changes of \(D_j\) or \(z\).

The distinction is structural:
- Robin reactivity changes an exponential boundary threshold while leaving the reflected path fixed, giving a positive local-time Laplace measure and a complete monotonicity hierarchy.
- Diffusivity and interface changes alter the generator and the reflected path law. Their exact first variations are the signed Duhamel bilinear forms (9.2)--(9.5).

Thus the six-dimensional sensitivity theory naturally splits into a probabilistic Laplace-transform module for the two Robin coordinates and a semigroup perturbation module for the three diffusivities and the interface coordinate.

## 11. Second-order form perturbations

For fixed \(z\), the form is affine in each \(D_j\). Along a direction \(v=(v_1,v_2,v_3,v_L,v_R)\), the second derivative of the semigroup contains the time-ordered double Duhamel integral
\[
\boxed{
\begin{aligned}
D_v^2 e^{-tH_\theta}
=2\int_{0<s_1<s_2<t}
&e^{-(t-s_2)H_\theta}V_v
e^{-(s_2-s_1)H_\theta}\\
&\qquad\qquad\cdot V_v e^{-s_1H_\theta}
\,ds_1\,ds_2,
\end{aligned}
}
\tag{11.1}
\]
where the products are interpreted as compositions of the form perturbation with the semigroup, or equivalently through the associated weak bilinear pairings. The positive sign follows from differentiating the negative first-order Duhamel formula a second time.

For a single affine form coordinate \(D_j\), the same formula gives \(\partial_{D_j}^2K_\theta\) and hence \(\partial_{D_j}^2A_i\). Mixed derivatives are obtained by replacing \(2V_v(\cdot)V_v(\cdot)\) with the two orderings \(V_\alpha V_\beta+V_\beta V_\alpha\).

The moving-interface coordinate is different: its second derivative is a transmission-shape derivative, not the second derivative of an affine form on the common domain. It must be obtained by differentiating the transfer matrix or the flux-based Hadamard formula (9.3a), including derivatives of one-sided traces and the continuous flux. Mixed derivatives with respect to the interface position and diffusivities also differentiate the factor $D_1^{-1}-D_2^{-1}$. 

These identities provide the analytic starting point for bounding \(\partial_\alpha\partial_\beta A_i\) on compact positive-time intervals. No coordinatewise sign is asserted for these second derivatives.
