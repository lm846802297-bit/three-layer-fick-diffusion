# Independent sign audit for the moving-interface shape derivative

## 1. Variational derivation

Let the first/second layer interface be \(z\), with diffusivities \(D_1,D_2\). For fixed transmission functions \(u,v\), the diffusion form is
\[
q_z[u,v]
=\int_0^zD_1u'v'\,dx
+\int_z^{1/2}D_2u'v'\,dx
+\int_{1/2}^1D_3u'v'\,dx
+\text{Robin boundary terms}.
\]
Differentiation with respect to the moving endpoint gives
\[
\partial_zq_z[u,v]
=D_1u'(z-)v'(z-)-D_2u'(z+)v'(z+).
\]
The transmission condition is continuity of flux:
\[
J_u=D_1u'(z-)=D_2u'(z+),\qquad
J_v=D_1v'(z-)=D_2v'(z+).
\]
Hence
\[
\boxed{
\partial_zq_z[u,v]
=\left(\frac1{D_1}-\frac1{D_2}\right)J_uJ_v.
}
\tag{1.1}
\]
This fixes the sign without relying on a transfer-matrix convention or on differentiating an eigenvalue numerically.

For a simple \(L^2\)-normalized eigenpair,
\[
q_z[\phi_n,v]=\lambda_n\langle\phi_n,v\rangle,
\]
the Hellmann--Feynman identity gives
\[
\boxed{
\partial_z\lambda_n
=\left(\frac1{D_1}-\frac1{D_2}\right)J_{\phi_n}(z)^2.
}
\tag{1.2}
\]

## 2. Consequence at the benchmark

At \(D_1=25\), \(D_2=1/4\),
\[
\frac1{D_1}-\frac1{D_2}
=\frac1{25}-4=-\frac{99}{25}.
\]
Therefore
\[
\boxed{
\partial_z\lambda_n
=-\frac{99}{25}J_{\phi_n}(z)^2\le0.
}
\tag{2.1}
\]
The inequality is strict whenever the eigenfunction has nonzero interface flux. Extending the faster first layer lowers the simple eigenvalues.

The static resistance imbalance has the separate derivative
\[
\partial_zd_\infty
=\frac{2\mathcal R_R(1/D_2-1/D_1)}
{(\mathcal R_L+\mathcal R_R)^2}>0
\]
at the equal-resistance benchmark. The optical distance difference also satisfies
\[
\partial_z(d_R-d_L)
=\frac1{\sqrt{D_2}}-\frac1{\sqrt{D_1}}
=\frac95>0.
\]
Thus the spectral, static, and optical responses have distinct directions and must remain separate in the finite-time parameter sensitivity.

## 3. Propagation into heat-kernel and capture sensitivities

For a differentiable family of positive self-adjoint operators, the first Duhamel variation is
\[
\partial_ze^{-tH_z}
=-\int_0^t e^{-(t-s)H_z}
(\partial_zH_z)e^{-sH_z}\,ds
\]
in the form-pairing sense. Substitution of (1.1) gives the heat-kernel derivative with coefficient
\[
-\left(\frac1{D_1}-\frac1{D_2}\right),
\]
and integration over the capture time gives the triangular convolution over \(a,b\ge0\), \(a+b\le t\).

Therefore the same corrected coefficient must be used in:
- the heat-kernel shape derivative;
- the cumulative-capture derivative;
- the resolvent derivative;
- the spectral eigenvalue derivative;
- the six-parameter response-jet formulas.

## 4. Audit conclusion

The correct interface coefficient is
\[
\boxed{D_1^{-1}-D_2^{-1}.}
\]
For the benchmark it is negative. The earlier coefficient \(D_2^{-1}-D_1^{-1}\) in the interface shape derivative was reversed and is superseded by this note.

This correction changes no Robin local-time theorem, no static resistance formula, and no already certified \(\kappa_R\)-slice. It does change the sign of the interface-coordinate spectral sensitivity and the corresponding Duhamel terms. The complete six-dimensional radius remains unevaluated.
