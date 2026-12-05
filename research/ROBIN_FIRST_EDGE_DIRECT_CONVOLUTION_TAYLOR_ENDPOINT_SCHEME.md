# First-edge direct-convolution endpoint Taylor scheme

## 1. Purpose and status

This note refines the endpoint treatment in the fixed-\(\theta=1\) first spectral-edge calculation. It combines the direct \(X\)-\(Z\) convolution identities with second-order Taylor enclosures at the two optical endpoints.

The note is an analytic reduction. It does not report a new numerical root interval or a completed crossing certificate.

## 2. Compact-interval convolution formulas

Let
\[
J_\epsilon=[\epsilon,t-\epsilon].
\]
The Robin endpoint asymptotics give
\[
f_X(0+)=f_X'(0+)=0.
\]
Consequently,
\[
\boxed{
f_T^{(k)}(t)=\int_0^t f_X^{(k)}(u)f_Z(t-u)\,du,
\qquad k=0,1,2.
}
\]
On \(J_\epsilon\), use
\[
f_X^{(k)}(u)=\sum_i(-\eta_i)^kB_i e^{-\eta_i u},
\qquad
f_Z(s)=\sum_jA_je^{-\rho_js}.
\]
Define
\[
E_{ij}(t;\epsilon)
=\int_\epsilon^{t-\epsilon}
e^{-\eta_i u-\rho_j(t-u)}\,du.
\]
For \(\eta_i\ne\rho_j\),
\[
\boxed{
E_{ij}
=
\frac{
e^{-\eta_i\epsilon-\rho_j(t-\epsilon)}
-e^{-\eta_i(t-\epsilon)-\rho_j\epsilon}
}{\eta_i-\rho_j}.
}
\]
The compact contribution is therefore the finite double sum
\[
S_k(t;\epsilon)
=\sum_{i,j}(-\eta_i)^kB_iA_jE_{ij}(t;\epsilon).
\]
The compact CDF contribution follows from
\[
F_T(t)=\int_0^t f_X(u)F_Z(t-u)\,du,
\qquad
F_Z(s)=1-\sum_j\frac{A_j}{\rho_j}e^{-\rho_js}.
\]
All omitted X and Z modes on \(J_\epsilon\) are bounded separately by the existing Gaussian spectral-tail estimates.

## 3. Left endpoint: second-order Taylor enclosure

For \(k=0,1,2\), put
\[
M_{X,k}^{(0)}=\int_0^\epsilon f_X^{(k)}(u)\,du,
\qquad
M_{X,k}^{(1)}=\int_0^\epsilon u f_X^{(k)}(u)\,du.
\]
The optical certificate gives
\[
f_X>0,\qquad f_X'>0,\qquad f_X''>0
\quad(0<u\le\epsilon\le0.0015).
\]
Using the endpoint conditions,
\[
\begin{array}{c|cc}
k&M_{X,k}^{(0)}&M_{X,k}^{(1)}\\ \hline
0&F_X(\epsilon)&[0,\epsilon F_X(\epsilon)]\\
1&f_X(\epsilon)&\epsilon f_X(\epsilon)-F_X(\epsilon)\\
2&f_X'(\epsilon)&\epsilon f_X'(\epsilon)-f_X(\epsilon)
\end{array}
\]
where the \(k=0\) first moment is enclosed by positivity.

Taylor's theorem applied to \(f_Z(t-u)\) gives
\[
\boxed{
\begin{aligned}
L_k(t)
&:=\int_0^\epsilon f_X^{(k)}(u)f_Z(t-u)\,du\\
&=f_Z(t)M_{X,k}^{(0)}
-f_Z'(t)M_{X,k}^{(1)}+R_{L,k},
\end{aligned}
}
\]
with
\[
\boxed{
|R_{L,k}|
\le\frac{\epsilon^2}{2}
M_{X,k}^{(0)}
\sup_{s\in[t-\epsilon,t]}|f_Z''(s)|.
}
\]
This uses endpoint values and one second-derivative envelope rather than a rectangle bound over the entire strip.

## 4. Right endpoint: second-order Taylor enclosure

Put
\[
M_Z^{(1)}=\int_0^\epsilon s f_Z(s)\,ds,
\qquad
0\le M_Z^{(1)}\le\epsilon F_Z(\epsilon).
\]
Taylor expansion of \(f_X^{(k)}(t-s)\) gives
\[
\boxed{
\begin{aligned}
R_k(t)
&:=\int_{t-\epsilon}^t f_X^{(k)}(u)f_Z(t-u)\,du\\
&=f_X^{(k)}(t)F_Z(\epsilon)
-f_X^{(k+1)}(t)M_Z^{(1)}+R_{R,k},
\end{aligned}
}
\]
where
\[
\boxed{
|R_{R,k}|
\le\frac{\epsilon^2}{2}F_Z(\epsilon)
\sup_{u\in[t-\epsilon,t]}|f_X^{(k+2)}(u)|.
}
\]
For \(k=0,1,2\), the largest derivative required is \(f_X^{(4)}\), already covered by the archived fourth-order optical estimates and the high-time spectral tail bounds.

## 5. Accurate evaluation of the exponential-age endpoint kernel

For the first spectral edge \(\rho=\rho_2\), define
\[
K_\rho(s)=\int_0^s e^{-\rho(s-v)}f_Z(v)\,dv.
\]
Choose \(0<\delta<\epsilon\). Then
\[
K_\rho(\epsilon)
=\int_0^\delta e^{-\rho(\epsilon-v)}f_Z(v)\,dv
+\int_\delta^\epsilon e^{-\rho(\epsilon-v)}f_Z(v)\,dv.
\]
The first term satisfies
\[
0\le K_\rho^{(0,\delta)}(\epsilon)\le F_Z(\delta).
\]
On \([\delta,\epsilon]\), use the finite Z spectral expansion. For the resonant first mode,
\[
\boxed{
K_{\rho,2}^{(\delta,\epsilon)}
=A_2(\epsilon-\delta)e^{-\rho\epsilon}.
}
\]
For \(j\ge3\),
\[
\boxed{
K_{\rho,j}^{(\delta,\epsilon)}
=A_j
\frac{
e^{-\rho_j\epsilon}
-e^{-\rho_j\delta}e^{-\rho(\epsilon-\delta)}
}{\rho-\rho_j}.
}
\]
If the omitted Z residues satisfy
\[
|A_j|\le C_Zj,\qquad \rho_j\ge\pi^2j^2,
\]
their contribution is bounded by
\[
\boxed{
E_K\le
C_Z(\epsilon-\delta)
\sum_{j>N}j e^{-\pi^2j^2\delta}.
}
\]
Thus \(K_\rho(\epsilon)\) is enclosed by a finite spectral sum, the small CDF \(F_Z(\delta)\), and an explicit Gaussian tail.

For \(s\ge\epsilon\), the exact renewal identity is
\[
K_\rho(s)
=e^{-\rho(s-\epsilon)}K_\rho(\epsilon)
+\int_\epsilon^s e^{-\rho(s-v)}f_Z(v)\,dv.
\]
The second term is integrated mode by mode. The resonant mode is treated separately, so no division by \(\rho-\rho_2\) occurs.

## 6. Root function and interval-Newton target

With
\[
R_\rho(t)=\frac{I_\rho(t)}{F_T(t)},
\qquad
h_T=\frac{f_T}{F_T},
\]
the first-edge curvature is
\[
Q_\rho(t)
=[(\rho+h_T)^2+A_T]R_\rho
-[h_T(\rho+h_T)+A_T],
\qquad A_T=-h_T'.
\]
The derivative is available from the exact ODE:
\[
Q_\rho'
=h_T''(1-R_\rho)+2A_TR_\rho'
-(\rho+h_T)Q_\rho,
\]
where
\[
h_T''=\frac{f_T''}{F_T}
-\frac{3f_Tf_T'}{F_T^2}
+\frac{2f_T^3}{F_T^3},
\qquad
R_\rho'=h_T-(\rho+h_T)R_\rho.
\]
The acceptance test remains:
1. opposite strict signs of \(Q_\rho\) at the two endpoints of a time box;
2. \(0\notin Q_\rho'(T)\);
3. interval Newton maps the box strictly into its interior.

## 7. Scope

This reduction removes the need to bound the high-mode infinite product in the T-residue coefficients. It uses only the original X and Z spectra, direct convolution, endpoint optical information, and their existing Gaussian spectral tails.

The endpoint Taylor formulas and the split evaluation of \(K_{\rho_2}(\epsilon)\) are exact analytic enclosures. Their joint numerical interval propagation, root isolation, and final crossing-margin test remain to be executed.
