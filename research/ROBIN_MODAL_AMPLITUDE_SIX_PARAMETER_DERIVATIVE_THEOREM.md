# Six-coordinate derivatives of normalized modal capture amplitudes

## 1. Transfer eigenpair and normalization

Let
\[
T_j(k,\theta)=
\begin{pmatrix}
\cos q_j&\dfrac{\sin q_j}{k\sqrt{D_j}}\\
-k\sqrt{D_j}\sin q_j&\cos q_j
\end{pmatrix},
\qquad q_j=\frac{k h_j}{\sqrt{D_j}},
\]
with \(h_1=z\), \(h_2=1/2-z\), and \(h_3=1/2\). Define
\[
v_0=\binom{1}{\kappa_L},\quad
v_1=T_1v_0,\quad
v_2=T_2T_1v_0,\quad
v_3=T_3T_2T_1v_0.
\]
The characteristic equation is
\[
F(k,\theta)=(\kappa_R,1)v_3=0.
\]
For a simple eigenvalue \(\lambda_n=k_n^2\), \(F_k\ne0\) and
\[
\boxed{
\partial_\alpha k_n=-\frac{F_\alpha}{F_k},
\qquad
\partial_\alpha\lambda_n=-2k_n\frac{F_\alpha}{F_k}.
}
\tag{1.1}
\]
Here \(F_\alpha\) is the partial derivative at fixed \(k\), including the explicit dependence of \(h_1,h_2\) on \(z\).

Let \(u_n(x;\theta)\) be the left-normalized eigenfunction with \(u_n(0)=1\), \(D u_n'(0)=\kappa_L\). Its squared norm is
\[
N_n(\theta)=\sum_{j=1}^3\int_{I_j(\theta)}u_n(x;\theta)^2\,dx.
\]
The normalized eigenfunction is \(\phi_n=u_n/\sqrt{N_n}\).

## 2. Theorem: exact derivative of the normalization

For each coordinate
\[
\alpha\in\{D_1,D_2,D_3,z,\kappa_L,\kappa_R\},
\]
let \(\dot u_{n,\alpha}\) denote the total derivative of the left-normalized eigenfunction at fixed spatial coordinate, including the root motion \(\partial_\alpha k_n\). Then
\[
\boxed{
\partial_\alpha N_n
=2\sum_{j=1}^3\int_{I_j(\theta)}
u_n(x;\theta)\dot u_{n,\alpha}(x;\theta)\,dx.
}
\tag{2.1}
\]
For \(\alpha=z\), differentiating the three moving integration intervals also produces
\[
u_n(z-)^2-u_n(z+)^2,
\]
which vanishes by continuity of the eigenfunction. The fixed interface at \(x=1/2\) produces no boundary-motion term. Thus (2.1) holds for all six coordinates.

### Proof

Differentiate each layer integral by Leibniz' rule. For the first two layers, the endpoint terms at \(z\) are \(+u_n(z-)^2\) and \(-u_n(z+)^2\). Transmission continuity makes their sum zero. The remaining terms are the integrals of \(2u_n\dot u_{n,\alpha}\). For the other five coordinates the integration intervals are fixed, so the same formula follows directly. \(\square\)

## 3. Theorem: exact six-coordinate modal-amplitude derivatives

The left and right capture coefficients are
\[
c_{Ln}=\frac{\kappa_L u_n(1/2)}{N_n\lambda_n},
\qquad
c_{Rn}=\frac{\kappa_R u_n(1)u_n(1/2)}{N_n\lambda_n}.
\]
Consequently,
\[
\boxed{
\partial_\alpha c_{Ln}
=c_{Ln}\left[
\frac{\mathbf1_{\{\alpha=\kappa_L\}}}{\kappa_L}
+\frac{\dot u_{n,\alpha}(1/2)}{u_n(1/2)}
-\frac{\partial_\alpha N_n}{N_n}
-\frac{\partial_\alpha\lambda_n}{\lambda_n}
\right],
}
\tag{3.1}
\]
and
\[
\boxed{
\partial_\alpha c_{Rn}
=c_{Rn}\left[
\frac{\mathbf1_{\{\alpha=\kappa_R\}}}{\kappa_R}
+\frac{\dot u_{n,\alpha}(1)}{u_n(1)}
+\frac{\dot u_{n,\alpha}(1/2)}{u_n(1/2)}
-\frac{\partial_\alpha N_n}{N_n}
-\frac{\partial_\alpha\lambda_n}{\lambda_n}
\right].
}
\tag{3.2}
\]
These identities hold whenever the eigenvalue is simple and the displayed endpoint values are nonzero. For the first four Q1 modes, the endpoint factors are separated from zero by the existing interval state enclosures.

### Proof

Take the logarithmic derivative of each quotient defining \(c_{Ln}\) and \(c_{Rn}\). The derivative of \(\kappa_i\) contributes the indicator term, the endpoint eigenfunction values contribute the corresponding logarithmic derivatives, and the normalization and eigenvalue denominators contribute the final two terms. \(\square\)

## 4. Computing the total eigenfunction derivative from transfer matrices

For a point \(x\) in layer \(j\), write the partial transfer from the left endpoint as
\[
P_j(x;k,\theta)=T_j(k,x-x_{j-1})T_{j-1}\cdots T_1,
\qquad
u_n(x)=e_1^{\mathsf T}P_j(x;k_n,\theta)v_0.
\]
Then
\[
\boxed{
\dot u_{n,\alpha}(x)
=e_1^{\mathsf T}
\left[
\partial_\alpha P_j
+(\partial_kP_j)\partial_\alpha k_n
\right]v_0
+e_1^{\mathsf T}P_j\,\partial_\alpha v_0.
}
\tag{4.1}
\]
For \(\alpha=\kappa_L\), \(\partial_\alpha v_0=e_2\); for the other coordinates it is zero. The derivatives of \(P_j\) are finite product-rule sums of the analytic layer derivatives \(T_{j,D}\), \(T_{j,h}\), and \(T_{j,k}\). The interface coordinate uses \(\partial_z h_1=1\), \(\partial_z h_2=-1\).

Substitution of (4.1) into (2.1) gives \(\partial_\alpha N_n\) as a finite sum of one-dimensional integrals of trigonometric polynomials. These integrals have elementary closed forms and can be evaluated with outward interval arithmetic on Q1.

## 5. Q1 interval-certificate recipe

For each \(n=1,2,3,4\) and each of the six coordinates:

1. Use the continuous Q1 root interval and the interval enclosure of \(F_k\) to evaluate \(\partial_\alpha k_n\).
2. Propagate (4.1) to \(x=1/2\), \(x=1\), and throughout each layer.
3. Evaluate the three integrals in (2.1) with outward interval quadrature or exact trigonometric primitives.
4. Form (3.1)--(3.2) by interval quotient, using the already certified nonzero endpoint factors and positive \(N_n,\lambda_n\).

The resulting 48 intervals
\[
\partial_\alpha c_{Ln},\quad \partial_\alpha c_{Rn},
\qquad n=1,\ldots,4,\quad \alpha\in\Theta,
\]
are the finite-mode amplitude part of the Q1 response-jet certificate.

## 6. Scope

This theorem supplies exact analytic formulas for the modal-amplitude derivatives and a finite interval-computation recipe. It does not claim that the 48 derivative intervals have already been evaluated. The infinite spectral tail and the final filtered-curvature constant \(M_{1/3}(Q1)\) remain separate tasks.
