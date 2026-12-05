# Late-time positivity of the Robin reverse-hazard gap

## 1. Result

For the fixed static equal-resistance three-layer Robin benchmark with \(\kappa=4\), the scalar reverse-hazard criterion at

\[
\varepsilon=0.035,\qquad 2\varepsilon=0.070
\]

has the outward-rounded lower bound

\[
\boxed{\mathcal D(0.035)>16.6704063459.}
\]

The exact comparison inequality is

\[
\Delta(t)=h_X'(t)-h_T'(t)
\geq \frac{f_Z(t)}{F_T(t)}\,\mathcal D(\varepsilon),
\qquad t\geq 2\varepsilon.
\]

Since \(f_Z(t)>0\), \(F_T(t)>0\), and the certified scalar lower bound is strictly positive,

\[
\boxed{\Delta(t)>0,\qquad t\geq0.070.}
\]

This closes the late-time half-line by a finite scalar comparison. It does not use a pointwise positivity assumption for the first spectral edge.

## 2. Scalar criterion

Let \(\psi_X=f_X'/F_X\), and let \(u_\psi\) be its unique minimum, so that

\[
\psi_X'(u)<0\quad(0<u<u_\psi),\qquad
\psi_X'(u)>0\quad(u>u_\psi).
\]

For \(\varepsilon>u_\psi\), define

\[
M_\varepsilon=-\ell_Z(\varepsilon),\qquad
\ell_Z=(\log f_Z)'.
\]

The one-zero curvature theorem for \(f_Z\), together with the first-pole limit, gives for \(s\geq\varepsilon>z_*\)

\[
- M_\varepsilon\leq\ell_Z(s)<-\rho_2.
\]

Consequently, for \(0\leq v\leq\varepsilon\) and \(t\geq2\varepsilon\),

\[
e^{\rho_2v}\leq\frac{f_Z(t-v)}{f_Z(t)}\leq e^{M_\varepsilon v}.
\]

The reverse-hazard derivative identity and the sign split at \(u_\psi\) therefore yield

\[
\boxed{
\begin{aligned}
\mathcal D(\varepsilon)={}&
[\psi_X(2\varepsilon)-\psi_X(\varepsilon)]
\int_0^\varepsilon F_X(v)e^{\rho_2v}\,dv\\
&-\int_0^{u_\psi}F_X(v)e^{M_\varepsilon v}
[\psi_X(v)-\psi_X(u_\psi)]\,dv.
\end{aligned}
}
\]

A positive value proves the required gap for every \(t\geq2\varepsilon\).

## 3. Interval inputs and spectral tails

- The first 82 global \(X\)-roots were enclosed with interval Sturm–Prüfer indices \(0,\ldots,81\).
- The 79 finite \(X\)-residues \(B_i\), \(i=2,\ldots,80\), were evaluated from the exact characteristic derivative.
- The omitted \(X\)-tail was bounded using the archived Neumann-bracketing and Lagrange-residue estimates. At \(\tau=0.0015\), the reused conservative bounds are
  \[
  \sum_{i>80}|B_i|e^{-\eta_i\tau}<3\times10^{-49},\quad
  \sum_{i>80}|B_i|\eta_i e^{-\eta_i\tau}<2\times10^{-42},
  \]
  \[
  \sum_{i>80}\frac{|B_i|}{\eta_i}e^{-\eta_i\tau}<4\times10^{-54}.
  \]
- The first 21 right- and left-half roots were isolated and indexed by their strictly increasing Robin Prüfer phases. The 20 finite \(Z\)-residues \(A_j\), \(j=2,\ldots,21\), were evaluated from the exact half-spectrum residue formula.
- The omitted \(Z\)-tail uses
  \[
  |A_j|\leq266j,\qquad \pi^2j^2\leq\rho_j\leq4\pi^2j^2,
  \]
  and a first-term/geometric-ratio Gaussian bound at \(\varepsilon=0.035\).

For the positive lobe, the contribution from \((0,0.0015)\) was omitted, which only lowers the certified bound. The optical interval \((0,0.0015)\) in the adverse lobe was bounded by integration by parts:

\[
\int_0^{0.0015}e^{M_\varepsilon v}
[f_X'(v)-\psi_X(u_\psi)F_X(v)]\,dv
\leq e^{M_\varepsilon u_+}
\left[f_X(0.0015)+|\psi_X(u_\psi)|u_+F_X(0.0015)\right],
\]
where \(u_+=0.0144308\) is used in place of the shorter optical endpoint to enlarge the upper bound.

## 4. Certified numerical ledger

\[
\begin{array}{ll}
 u_\psi & [0.0144307,\,0.0144308]\\
 \psi_X(u_\psi) & [-3517.3989481,\,-3517.1875595]\\
 \rho_2 & [87.70854632582990817,\,87.70854632582990818]\\
 M_\varepsilon & [89.20521754982851631,\,89.20521754982851632]\\
 \psi_X(2\varepsilon)-\psi_X(\varepsilon) & >620.9825736769\\
 \int_{0.0015}^{\varepsilon}F_X(v)e^{\rho_2v}\,dv & >0.1212160591929\\
 \text{positive lobe} & >75.2730604086\\
 \text{negative compact lobe} & <58.5947271072\\
 \text{negative optical lobe} & <0.0079269556\\
 \text{total negative lobe} & <58.6026540628
\end{array}
\]

Thus

\[
\boxed{\mathcal D(0.035)>75.2730604086-58.6026540628
>16.6704063459.}
\]

An independent 100-mode, 60-digit point evaluation gives \(\mathcal D(0.035)\simeq16.6787230751\) before the optical endpoint allowance; the interval result is consistent and includes the analytic endpoint and infinite-tail bounds.

## 5. Proof dependencies

The unique-minimum property of \(\psi_X\) uses the archived \(N_X\) interval certificates on \([0.0015,0.0144]\) and \([0.0145,\infty)\), together with the positive derivative certificate on \([0.0144,0.0145]\). The new interval run brackets its unique zero by

\[
 u_\psi\in[0.0144307,0.0144308].
\]

On \(0<t\leq0.0015\), the short-time transfer-matrix representation gives

\[
q_X(t)=c+(\log g_q)'(t)+(\log(1+w))'(t),
\]

with \(1+w>0.989\), \(|w'|<7.6\), and

\[
(\log g_q)'(t)=\frac{D}{4t^2}-\frac{5}{2t}-\frac{2}{D-2t},
\qquad D=\frac{49}{484}.
\]

The main term is decreasing on this interval and at \(t=0.0015\) exceeds \(9561.82\); hence \(q_X(t)>9550\). The same short-time certificate gives \(q_X'(t)<0\). Together with the global \(h_X'(t)<0\),

\[
\psi_X'=h_X'q_X+h_Xq_X'<0.
\]

This supplies the missing optical-endpoint sign needed by the scalar criterion.

The late-branch score bound for \(Z\) uses the certified unique curvature switch \(z_*\in(0.01102,0.01103)\) and the first-pole limit \(\ell_Z(s)\to-\rho_2\) from below.

## 6. Subsequent continuous coverage

The subsequent corrected CDF-contour Taylor certificates establish
\[
\Delta(t)>0
\]
on the following intervals:

- \([10^{-4},0.0015]\): 273 geometric rational panels, ratio \(1.01\), all accepted; minimum lower bound \(2.0817709796\times10^7\).
- \([0.0015,0.025]\): 108 adaptive rational terminal panels, all accepted; minimum lower bound \(4083.7186872\).
- \([0.025,0.070]\): 180 equal rational panels, all accepted; minimum lower bound \(121.1386367\).
- \([0.070,\infty)\): the present scalar certificate, with \(\mathcal D(0.035)>16.6704063459\).

The analytic origin certificate uses the complete optical bound
\(t^2|\ell_\theta''|<0.021342004\) and the exact leading coefficient
\(2(\beta_T-\beta_X)=9/121\) to prove
\[
\Delta(t)>\frac{0.0743758968884562}{t^3}>0,
\qquad 0<t\le10^{-4}.
\]
Together with the four intervals above, this closes
\[
\boxed{\Delta(t)>0\qquad\forall\,t>0.}
\]
See ROBIN_DELTA_ORIGIN_ANALYTIC_CERTIFICATE.md and the four continuous/late-time companion certificates.
