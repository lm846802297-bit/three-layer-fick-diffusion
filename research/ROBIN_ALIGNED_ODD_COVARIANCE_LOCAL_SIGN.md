# Local sign of the aligned-time odd covariance correction

At the aligned time \(t_{\rm al}=a+z_*\), write
\[
\phi(u)=\psi_X(u)-\psi_X(a),\qquad
\chi(u)=\ell_Z(t_{\rm al}-u)-\ell_Z(z_*).
\]
For \(0<r<z_*\), define
\[
\phi_o(r)=\frac{\phi(a+r)-\phi(a-r)}2,\qquad
\chi_o(r)=\frac{\chi(a+r)-\chi(a-r)}2.
\]
Because \(\psi_X'(a)=0\) and \(\ell_Z'(z_*)=-C_Z(z_*)=0\), their local expansions are
\[
\phi_o(r)=\frac{\psi_X'''(a)}6r^3+O(r^5),
\qquad
\chi_o(r)=\frac{C_Z''(z_*)}6r^3+O(r^5).
\]
Consequently,
\[
(1-m(r)^2)\phi_o(r)\chi_o(r)
=\frac{\psi_X'''(a)C_Z''(z_*)}{36}r^6+O(r^8),
\]
since \(m(r)=O(r)\) at the origin.

Full-spectrum outward interval propagation, including the previously certified characteristic-root and residue intervals and analytic Gaussian tails, gives
\[
\psi_X'''(a)\in
[-140000470111.1074281398789112179177114,\,
-140000470111.1074281398789111938077444]<0,
\]
\[
C_Z''(z_*)\in
[833143939.2920719217664148887397250,\,
833143939.2920719217701995069427540]>0.
\]
Thus
\[
\boxed{
\frac{\psi_X'''(a)C_Z''(z_*)}{36}
\in[-3.240015088086389352408352281,\,
-3.240015088086389352393634271]\times10^{18}<0.
}
\]
It follows that the conditional left/right covariance correction is strictly negative for all sufficiently small \(r>0\).

The exact even-profile baseline remains positive:
\[
\phi_e'(r)>0,\qquad \chi_e'(r)>0.
\]
The local odd correction therefore supplies a genuine negative contribution that must be quantitatively compared with the positive radial covariance. It rules out a proof based solely on pointwise positive association of the two conditional branches.

## Consequence for the next proof stage

The aligned-time branch-bias root \(r_m\) is now isolated, but the full covariance sign remains a separate quantitative problem. A positive sign for \(\psi_T'(t_{\rm al})\) should not be imposed as an acceptance condition without first bounding the negative odd contribution.

For the original single-peakedness theorem, the more direct unresolved target remains the first-spectral-edge crossing numerator
\[
\boxed{
(\rho_2+h_\theta)\psi_\theta'
+2A_\theta h_\theta(\rho_2+\ell_\theta)>0,
\qquad A_\theta=-h_\theta',
}
\]
at zeros of \(R_{\rho_2,\theta}''\). The score-floor result \(\ell_\theta>-\rho_2\) is already available. The next analytic task is to bound \(\psi_\theta'\) from below using its exact conditional decomposition, rather than to assume a positive aligned-time covariance.
