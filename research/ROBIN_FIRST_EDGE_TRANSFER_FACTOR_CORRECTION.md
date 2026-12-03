# First-edge transfer-factor and quotient-sign correction (2026-12-04)

## 1. Exact transform identity

For
\[
I_\rho(t)=\int_0^t e^{-\rho(t-x)}f_\theta(x)\,dx,
\qquad
F_\theta(t)=\int_0^t f_\theta(x)\,dx,
\]
the Laplace transforms satisfy
\[
\widehat I_\rho(s)=\frac{\widehat f_\theta(s)}{s+\rho},
\qquad
\widehat F_\theta(s)=\frac{\widehat f_\theta(s)}s.
\]
Thus the exact multiplier mapping the CDF transform to the exponential-kernel numerator transform is
\[
M_\rho(s)=\frac{s}{s+\rho}.
\]

With the shifted spectral variable \(c=\lambda_2\) and \(R_2=c+\rho_2\), the saddle representation \(s=(p^2+ct)/t\) gives
\[
M_{\rho_2}(p,t)=\frac{p^2+ct}{p^2+R_2t}.
\]
Hence
\[
\boxed{
1-M_{\rho_2}(p,t)
=\frac{(R_2-c)t}{p^2+R_2t}
=\frac{\rho_2t}{p^2+R_2t}.
}
\]

## 2. One common sign convention for both interval paths

The moments routine stores the moments of \(F_\theta-I_{\rho_2}\), divided by a positive scale. Its normalized quotient is therefore
\[
S_{\rho_2,\theta}(t)
=\left(\frac{F_\theta-I_{\rho_2}}{F_\theta}\right)''
=-R_{\rho_2,\theta}''(t).
\]
Consequently the correct multiplier defect in moments is \(1-M_{\rho_2}\), namely
\[
\boxed{\texttt{one\_minus\_multiplier = EDGE\_RATE*t/denominator}.}
\]

The taylor_quotient path has now been changed to use the same numerator \(F-I\), with
\[
\boxed{\texttt{one\_minus\_edge = EDGE\_RATE*t0/(p*p+R2*t0)}.}
\]
Its accepted sign is correspondingly \(S=-R''<0\) in the late-time region.

This common convention agrees with the original continuation logic:
\[
S>0 \text{ before the unique zero},\qquad
S<0 \text{ after the unique zero}.
\]
At the zero, the continuation conditions are
\[
\partial_t S<0,\qquad \partial_\theta S>0,
\]
equivalent to
\[
\partial_t R''>0,\qquad \partial_\theta R''<0.
\]

## 3. Source changes

In certify_first_edge_continuation.py:

1. moments uses \(1-M_{\rho_2}\), matching its stored \(F-I\) numerator.
2. taylor_quotient also uses \(1-M_{\rho_2}\), rather than \(M_{\rho_2}\).
3. middle_cover accepts the negative sign of \(S=-R''\), consistent with its late-time scope.

The earlier intermediate patch used \(M-1\) in moments and left \(M\) in taylor_quotient; that patch did not yet unify the stored quotient convention. This note supersedes that intermediate description.

## 4. Verification boundary

The exact transform identity and the common quotient convention are algebraic. The endpoint and continuous Arb enclosures must be rerun against this final source. Previous continuation PASS outputs are not carried forward until that run succeeds.

The short-time Brascamp--Lieb result through \(t_0=0.01103\), the independent \(Z_c\) curvature theorem, and the original Robin spectra are unchanged. No roots or residues are recomputed by this correction.

## 5. Quadrature enclosure refinement

The full Arb continuation driver uses a 1/24 Gaussian trapezoid spacing with cutoff 8 and a symmetric moment error radius of \\(2\\times10^{-7}\\). The strip-norm and Gaussian-tail majorants give an alias-plus-tail error below this radius. The independent mpmath.iv point-check uses a finer 1/32 spacing and a \\(2\\times10^{-13}\\) radius. These are two separate enclosures of the same integral.

## 6. Fixed acceptance tests

1. Verify \(M=s/(s+\rho_2)\) and \(1-M=(R_2-c)t/(p^2+R_2t)\).
2. Verify that moments and taylor_quotient both encode \(F-I\).
3. Reproduce the endpoint brackets at \(\theta=0,1\).
4. Early, crossing, after-crossing, and middle Arb interval covers: PASS.
5. Source/input/output hashes, runtime, hardware, and native output: archived in the full continuation provenance.
