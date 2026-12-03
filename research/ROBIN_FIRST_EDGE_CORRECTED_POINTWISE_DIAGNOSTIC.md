# Corrected first-edge transfer: pointwise interval diagnostic (2026-12-04)

## 1. Exact convention

For the exponential-kernel convolution numerator
\[
I_{\rho}(t)=\int_0^t e^{-\rho(t-s)}f_\theta(s)\,ds,
\qquad F_\theta(t)=\int_0^t f_\theta(s)\,ds,
\]
the Laplace multiplier is \(M_\rho(s)=s/(s+\rho)\). In the shifted saddle variable,
\[
M_{\rho_2}(p,t)=\frac{p^2+ct}{p^2+R_2t},\qquad
1-M_{\rho_2}=\frac{(R_2-c)t}{p^2+R_2t}.
\]
The common stored quotient in both interval paths is
\[
S_{\rho_2,\theta}(t)=\left(\frac{F_\theta-I_{\rho_2}}{F_\theta}\right)''=-R_{\rho_2,\theta}''.
\]
Thus \(S\) is positive before the first-edge zero and negative after it. Its log-time derivative is \(\partial_{\log t}S=t\partial_tS\).

## 2. Environment and quadrature

The current Linux environment is Python 3.13.5, mpmath 1.3.0, SciPy 1.17.0, python-flint 0.9.0, x86_64, AMD EPYC 9V74, five visible CPU cores and 5.8 GiB RAM. The mpmath.iv point-check was completed before the Arb wheel was installed. The wheel was subsequently obtained as an environment bootstrap artifact and installed locally; the corrected Arb endpoint driver has now passed its short-time and late-time endpoint tests. The full continuous adaptive cover is being run separately.

The interval point-check uses 45 decimal digits, a Gaussian trapezoid spacing \(1/32\), cutoff 8, and a symmetric quadrature error radius \(2\times10^{-13}\). The source strip-norm and Gaussian-tail majorants give an alias-plus-tail estimate below \(1.385\times10^{-13}\), within the asserted radius.

## 3. Endpoint signs

The mpmath.iv enclosures give:

- \(\theta=0,t=0.010687\): \(S\in[2.6114383,2.6114391]\times10^{-5}>0\).
- \(\theta=0,t=0.010689\): \(S\in[-2.3955718,-2.3955709]\times10^{-5}<0\).
- \(\theta=1,t=0.017690\): \(S\in[2.2561769,2.2561809]\times10^{-5}>0\).
- \(\theta=1,t=0.017692\): \(S\in[-2.3167966,-2.3167927]\times10^{-5}<0\).

At all four endpoint boxes, \(\partial_{\log t}S<0\) and \(\partial_\theta S>0\).

## 4. Parameter point checks

For \(\theta=0,0.1,\ldots,1\), each root-time box (radius \(10^{-10}\) around the high-precision root) was checked with interval arithmetic. Every box contains a zero of \(S\), with
\[
\partial_{\log t}S<0,\qquad \partial_\theta S>0,
\]
and hence
\[
\frac{dt_e}{d\theta}=-t_e\frac{\partial_\theta S}{\partial_{\log t}S}>0.
\]
The sampled root interval runs from \(0.01068804318264109\) to \(0.017690986800223414\). The pointwise interval estimates for the root slope lie within approximately
\[
0.00696733<\frac{dt_e}{d\theta}<0.00701392.
\]

The independent moments and shifted Taylor-contour implementations agree at three test points to a reported absolute difference below \(3.2\times10^{-25}\) in 70-digit arithmetic.

## 5. Status

This closes the exact multiplier/sign-convention correction and gives independent interval checks at the endpoint brackets and eleven parameter points. It is not the full continuous \((\theta,t)\) Arb cover. The next acceptance step remains the full early/crossing/after/middle adaptive cover using the corrected source, followed by its native output and provenance. The early-region Arb cover has been launched; its final result is pending. The previous first-edge PASS output is not reused.
