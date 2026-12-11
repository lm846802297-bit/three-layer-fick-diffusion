# Independent sign audit for the moving-interface shape derivative

## 1. Correct variational identity

Let the first/second layer interface be \(z\), with diffusivities \(D_1,D_2\). For a moving transmission interface, the shape derivative is evaluated on transmission solutions, using their common flux
\[
J_u=D_1u'(z-)=D_2u'(z+),\qquad
J_v=D_1v'(z-)=D_2v'(z+).
\]
The correct Hadamard derivative is
\[
\boxed{
\partial_zq_z^{\rm shape}[u,v]
=\left(\frac1{D_2}-\frac1{D_1}\right)J_uJ_v.
}
\tag{1.1}
\]
The sign can be fixed without convention ambiguity by differentiating the transfer-matrix characteristic equation and comparing with the normalized Rayleigh eigenfunction.

For a simple \(L^2\)-normalized eigenpair,
\[
\boxed{
\partial_z\lambda_n
=\left(\frac1{D_2}-\frac1{D_1}\right)J_{\phi_n}(z)^2.
}
\tag{1.2}
\]

## 2. Benchmark sign

At \(D_1=25\), \(D_2=1/4\),
\[
\boxed{
\frac1{D_2}-\frac1{D_1}
=4-\frac1{25}=\frac{99}{25}>0.
}
\]
Therefore
\[
\boxed{
\partial_z\lambda_n
=\frac{99}{25}J_{\phi_n}(z)^2\ge0.
}
\tag{2.1}
\]
Extending the faster first layer increases the eigenvalues, in agreement with the min--max monotonicity of the quadratic form when the coefficient \(D(x)\) increases pointwise.

## 3. Independent numerical identity check at the benchmark

The first eigenvalue is defined by the transfer residual
\[
\mathcal F(k,z)=
(\kappa_R,1)T_3(k)T_2(k,z)T_1(k,z)
(1,\kappa_L)^{\mathsf T}=0,
\qquad \lambda_1=k_1^2.
\]
At
\[
(D_1,D_2,D_3,z,\kappa_L,\kappa_R)
=(25,1/4,1,25/66,4,4),
\]
high-precision implicit differentiation gives
\[
k_1=2.418994453040276595346343199036944169742,
\]
\[
\boxed{
\partial_z\lambda_1
=6.901313700110749929537325911615668297092.
}
\tag{3.1}
\]
Independently, normalizing the eigenfunction in \(L^2(0,1)\) and evaluating its continuous interface flux gives
\[
J_{\phi_1}(z)
=1.320134835869598587879174451981235155798,
\]
and hence
\[
\boxed{
\frac{99}{25}J_{\phi_1}(z)^2
=6.901313700110749929537325911615668297092.
}
\tag{3.2}
\]
The ratio of (3.1) to (3.2) is exactly \(1\) to the displayed 40-digit precision. A centered finite-difference check with step \(10^{-7}\) gives
\[
6.901313700110057595049870129660714511279.
\]
This independently confirms the positive sign and the coefficient in (1.2).

## 4. Consequences for heat-kernel and capture sensitivities

The Duhamel formula is
\[
\partial_ze^{-tH_z}
=-\int_0^t e^{-(t-s)H_z}
(\partial_zH_z)e^{-sH_z}\,ds
\]
in the form-pairing sense. Thus the heat-kernel derivative carries the coefficient
\[
-\left(\frac1{D_2}-\frac1{D_1}\right),
\]
and the cumulative capture derivative carries the same coefficient in its triangular time convolution.

The same positive shape coefficient must be used consistently in:
- the heat-kernel shape derivative;
- the cumulative-capture derivative;
- the resolvent derivative;
- the spectral eigenvalue derivative;
- the six-parameter response-jet formulas.

## 5. Audit conclusion and correction history

The correct interface coefficient is
\[
\boxed{D_2^{-1}-D_1^{-1}.}
\]
At the benchmark it is \(+99/25\). An earlier revision changed the original positive coefficient to \(D_1^{-1}-D_2^{-1}\); that sign correction was itself incorrect and is superseded by the present audit.

The decisive checks are:
1. min--max monotonicity under pointwise increase of the diffusion coefficient;
2. implicit differentiation of the transfer-matrix eigenvalue equation;
3. direct evaluation of the normalized eigenfunction interface flux.

The Robin local-time identities, static resistance derivatives, optical-distance derivatives, and the previously certified \(\kappa_R\)-only slice are unaffected. The six-dimensional response-jet calculation must use the positive coefficient established here.
