# Direct X-Z convolution identities for the first spectral edge

## 1. Density and CDF convolution

For independent nonnegative \(X,Z\),
\[
f_T(t)=\int_0^t f_X(u)f_Z(t-u)\,du,
\qquad
F_T(t)=\int_0^t F_X(u)f_Z(t-u)\,du.
\]
Leibniz differentiation gives
\[
f_T'(t)=\int_0^t f_X'(u)f_Z(t-u)\,du
+f_X(0+)f_Z(t),
\]
and
\[
f_T''(t)=\int_0^t f_X''(u)f_Z(t-u)\,du
+f_X'(0+)f_Z(t)+f_X(0+)f_Z'(t).
\]
For the Robin first-passage densities, \(f_X(0+)=f_X'(0+)=0\), so
\[
\boxed{
f_T^{(k)}(t)=\int_0^t f_X^{(k)}(u)f_Z(t-u)\,du,
\quad k=0,1,2.
}
\]
These formulas use only the original X and Z spectra.

## 2. First-edge exponential numerator

Let
\[
I_\rho(t)=\int_0^t e^{-\rho(t-x)}f_T(x)\,dx.
\]
Fubini's theorem gives
\[
I_\rho(t)=\int_0^t f_X(u)K_\rho(t-u)\,du,
\]
where
\[
K_\rho(w)=\int_0^w e^{-\rho(w-v)}f_Z(v)\,dv.
\]
If
\[
f_Z(v)=\sum_j A_j e^{-\rho_jv},
\]
then, for \(\rho_j\ne\rho\),
\[
K_\rho(w)=\sum_j A_j
\frac{e^{-\rho_jw}-e^{-\rho w}}{\rho-\rho_j}.
\]
At a resonant mode \(\rho_j=\rho\), its contribution is \(A_jwe^{-\rho w}\). Direct differentiation verifies
\[
K_\rho'(w)+\rho K_\rho(w)=f_Z(w),\qquad K_\rho(0)=0.
\]

The normalized first-edge ratio is
\[
R_\rho(t)=\frac{I_\rho(t)}{F_T(t)}.
\]
Since \(I_\rho'=f_T-\rho I_\rho\) and \(F_T'=f_T\),
\[
R_\rho'=h_T-(\rho+h_T)R_\rho,
\qquad h_T=\frac{f_T}{F_T}.
\]
Writing \(A_T=-h_T'\), differentiation gives
\[
\boxed{
R_\rho''=
[(\rho+h_T)^2+A_T]R_\rho
-[h_T(\rho+h_T)+A_T].
}
\]
This ODE identity and the single-mode identity for \(K_\rho\) pass exact SymPy checks.

## 3. Shared interval quadrature architecture

At a fixed time box \(t\in T\), the same X-Z integrand supplies:
\[
f_T^{(k)}(t)=\int_0^t f_X^{(k)}(u)f_Z(t-u)\,du,
\quad k=0,1,2,
\]
the CDF
\[
F_T(t)=\int_0^t F_X(u)f_Z(t-u)\,du,
\]
the first-edge numerator
\[
I_{\rho_2}(t)=\int_0^t f_X(u)K_{\rho_2}(t-u)\,du,
\]
and the conditional bin masses
\[
p_i(t)=\frac{1}{f_T(t)}
\int_{x_{i-1}}^{x_i}f_X(u)f_Z(t-u)\,du.
\]
The curvature integral on a bin is
\[
I_{X,i}(t)=\frac{1}{f_T(t)}
\int_{x_{i-1}}^{x_i}f_X(u)C_X(u)f_Z(t-u)\,du.
\]
Thus the root isolation, \(\Gamma\), curvature expectation and variance lower bound can share one partition and one set of spectral enclosures.

## 4. Endpoint and spectral-tail treatment

The convolution derivative identities require the endpoint terms displayed in Section 1 to vanish; this is verified from the Robin short-time asymptotics.

A direct convolution removes the T-residue product, but it does not automatically remove the X and Z spectral-tail problem. In particular, a crude termwise absolute bound on the spectral representation of \(K_{\rho_2}\) may lose integrability as \(w\downarrow0\). The near-endpoint region should therefore use the already developed short-time reflection/image representation, while the compact interior can use interval spectral sums. This avoids treating a conditionally cancelling short-time spectral series as an absolutely convergent one.

## 5. Next finite acceptance test

For \(\theta=1\), implement the shared partition and outwardly enclose:
1. the zero of \(R_{\rho_2}''\);
2. \(f_T,f_T',f_T'',F_T\) and \(I_{\rho_2}\);
3. each bin mass \(p_i\) and endpoint score value;
4. the positive-curvature expectation and optical endpoint remainders.

Then test
\[
\boxed{
V_{\rm bin}^{\rm lower}
-I_X^{\rm upper}
+\Gamma_{\rho_2,1}^{\rm lower}>0.
}
\]
The finite-mode diagnostic is a guide for selecting the time and integration boxes; it is not itself the certificate.

## 6. Verification record

The exact ODE identity for \(R_\rho''\) and the modewise formula for \(K_\rho\) were independently checked by SymPy. The convolution derivative boundary terms are written explicitly above; their vanishing uses \(f_X(0+)=f_X'(0+)=0\).
