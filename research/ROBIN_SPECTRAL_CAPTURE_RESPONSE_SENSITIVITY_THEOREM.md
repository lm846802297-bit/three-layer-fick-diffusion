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
