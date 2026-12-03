# First-edge transfer-factor correction (2026-12-04)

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

The spectral interpolation is shifted by the lowest full eigenvalue \(c=\lambda_2\). With the first right-half edge \(R_2\), the relative edge is
\[
\rho_2=R_2-c.
\]
Under the saddle scaling \(s=(p^2+ct)/t\), the multiplier is
\[
\boxed{
M_{\rho_2}(p,t)=\frac{p^2+ct}{p^2+R_2t}.
}
\]
Therefore
\[
\boxed{
M_{\rho_2}(p,t)-1
=-\frac{(R_2-c)t}{p^2+R_2t}
=-\frac{\rho_2t}{p^2+R_2t}.
}
\]

## 2. Implementation inconsistency

In certify_first_edge_continuation.py, the taylor_quotient path already uses the shifted numerator \(p^2+ct\):
\[
\texttt{edge=(p*p+C*t)/(p*p+EDGE\_WAVENUMBER**2*t)}.
\]
The moments path instead used
\[
-\frac{\texttt{centered}+R_2t}{p^2+R_2t},
\qquad
\texttt{centered}=p^2-u_{\rm saddle}^2,
\]
which is
\[
\frac{u_{\rm saddle}^2}{p^2+R_2t}-1.
\]
That is not the exact convolution multiplier minus one. It also fails to agree with the already-correct taylor_quotient factor.

The corrected expression is
\[
\boxed{
\texttt{m\_minus\_one = -EDGE\_RATE*t/denominator}
}
\]
with EDGE_RATE = R_2-c.

## 3. Consequences for the proof record

The exact ODE for \(R_\rho=I_\rho/F_\theta\), the direct convolution identities, and the taylor_quotient transfer factor remain algebraically valid.

The numerical first-edge continuation enclosures produced through the old moments path must be rerun with the corrected multiplier. In particular, the old PASS outputs, endpoint brackets, and parameter-derivative enclosures are not carried forward as certified results until that rerun passes. The separate \(Z_c\) curvature theorem and the Brascamp--Lieb result through \(t_0=0.01103\) are independent of this implementation and remain unchanged.

## 4. Fixed acceptance tests for the rerun

1. Check symbolically that
   \[
   \frac{p^2+ct}{p^2+R_2t}-1
   =-\frac{(R_2-c)t}{p^2+R_2t}.
   \]
2. Check that moments and taylor_quotient use the same multiplier.
3. Rerun the endpoint sign brackets at \(\theta=0,1\).
4. Rerun the early, crossing, after-crossing, and middle interval covers.
5. Record the exact source/input/output hashes and runtime. Only the new native outputs determine whether the first-edge continuation theorem remains certified.

No spectrum roots or residues are recomputed by this correction.
