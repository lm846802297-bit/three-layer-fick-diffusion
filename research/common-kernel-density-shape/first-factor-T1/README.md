# First spectral factor on the three-layer Robin residual CDF

**Date:** 2026-12-09  
**Status:** high-resolution numerical verification; global hazard inequality not yet interval-certified  
**Branch:** \`research/spectral-minimum-common-kernel-2026-12-08\`

## 1. Question

For the three-layer Fick--Robin benchmark, let
\[
G(t)=F_L(t)-F_R(t),
\]
where \(F_L,F_R\) are the residual-delay CDFs in the spectral-minimum common-kernel factorization. The first common-kernel factor is
\[
T_1f(t)=a_1f(t)+(1-a_1)\lambda_1\int_0^t e^{-\lambda_1(t-s)}f(s)\,ds,
\qquad a_1=\frac{\lambda_1}{\mu_1},\quad \mu_1=\ell_1.
\]
The target is to test the threshold condition at the zero contacts of \(T_1G\).

## 2. Exact transform reduction

For the benchmark, \(\ell_1<r_1\) and \(r_n<\ell_n\) for every \(n\ge2\). Thus
\[
\widehat F_L(p)=\frac1p\frac{1+p/r_1}{1+p/\ell_1},\qquad
\widehat F_R(p)=\frac1p\prod_{n\ge2}\frac{1+p/\ell_n}{1+p/r_n}.
\]
The first factor has transform
\[
\widehat{T_1f}(p)=\frac{1+p/\ell_1}{1+p/\lambda_1}\widehat f(p).
\]
Consequently \(T_1G=F_{X_R}-F_{X_L+H_R}\), where \(X_R\) is zero-inflated exponential with atom \(\lambda_1/r_1\), \(X_L\) is zero-inflated exponential with atom \(\lambda_1/\ell_1\), both with positive-part rate \(\lambda_1\), and
\[
H_R\overset d=\sum_{n\ge2}B_nE_n,\quad
\Pr(B_n=1)=1-r_n/\ell_n,\quad
E_n\sim\operatorname{Exp}(r_n).
\]

Let \(S_R=1-F_R\), \(f_R=F_R'\), and \(h_R=f_R/S_R\). Define
\[
Q(t)=\frac{\Pr(X_L+H_R>t)}{\Pr(X_R>t)}.
\]
A direct differentiation gives the exact identity
\[
\boxed{
Q'(t)=\frac{\lambda_1e^{\lambda_1t}S_R(t)}{1-\lambda_1/r_1}
\left(1-\frac{h_R(t)}{\ell_1}\right).
}
\]
Therefore \(h_R(t)>\ell_1\) makes \(Q\) strictly decreasing. The already certified exponential-moment comparison gives
\[
Q(\infty)=\frac{M_R(\lambda_1)}{M_L(\lambda_1)}<1.
\]
Since \(T_1G>0\) up to the input crossing, the global inequality \(h_R(t)>\ell_1\) after that crossing would prove that \(T_1G\) has exactly one zero.

## 3. Numerical result

The first-mode parameters are
\[
\lambda_1=5.851534163839816,\quad
\ell_1=14.233087227404836,\quad
r_1=20.9567972007823,
\]
so
\[
a_1=0.4111219210806976.
\]
With 3200 right residual modes and a mean-preserving time-grid convolution at \(\Delta t=1.5625\times10^{-7}\), the finite-mode calculation finds one zero:
\[
t_*^{(3200)}=0.015291675643626485.
\]
At this zero,
\[
G(t_*)=-0.0374558577394,\qquad
G'(t_*)=-21.7668940331,
\]
\[
\boxed{r_u(t_*)=-G'(t_*)/G(t_*)=-581.1345767<\ell_1.}
\]
The threshold margin is about \(595.37\). The output slope is approximately \(-9.1679\), so the computed contact is a robust downward crossing.

A tail-mean correction based on exact modes 3201--10000 and the Weyl remainder gives the infinite-spectrum root estimate
\[
t_*\approx0.0152983674,\qquad r_u(t_*)\approx-580.5635.
\]
The omitted tail after mode 3200 has estimated mean \(4.7101034\times10^{-6}\) and standard deviation bounded by \(8.08\times10^{-8}\). The tail-corrected root is an asymptotic numerical estimate, not an interval-certified root.

On the computed interval from the input crossing to \(t=0.08\), the residual hazard satisfies
\[
\min h_R(t)\approx103.51098>\ell_1,
\]
with the minimum attained at the right endpoint of the sampled interval; the first residual pole is \(r_2=103.5096694\). At \(t=0.08\), \(G<0\), the exponential-memory variable is negative, and hence \(T_1G<0\). Since the established input theorem gives \(G(t)<0\) thereafter, the memory variable remains negative thereafter.

The numerical hazard margin strongly supports the full first-factor preservation statement. A uniform interval enclosure of \(h_R-\ell_1\) on the compact interval and a rigorous first-pole tail remainder are the remaining steps before promoting this to an analytic theorem.

## 4. Convergence and independent check

\`convergence.csv\` records mode refinement from 100 to 3200 and time-step halving at 400 and 800 modes. The root and threshold contact converge stably; the threshold remains hundreds of rate units below \(\ell_1\).

At the 3200-mode root, the ODE recurrence for the exponential memory gives
\[
y(t_*)=0.0261495965647461.
\]
Independent direct quadrature gives
\[
y_{\rm quad}(t_*)=0.0261495965362639,
\]
which leaves \(|T_1G(t_*)|<1.7\times10^{-11}\) when evaluated at the ODE root.

The time-grid scheme uses stochastic rounding of each exponential bin, preserving each factor's mean. The convolution is performed sequentially with a stable first-order recurrence, so no circular FFT wrap-around is introduced.

## 5. Reproduction

Requires Python 3.13, NumPy 2.3, and SciPy 1.17.

\`\`\`bash
python compute_first_factor.py
python compute_tail_mean.py
python convergence_qgrid.py
\`\`\`

\`input.json\` records the benchmark, first full-spectrum eigenvalue, mode count, time step, time window, and spectral scan step. \`results.json\`, \`convergence.csv\`, \`time_series_keypoints.csv\`, and \`tail_mean_summary.json\` preserve the principal numerical outputs. \`SHA256SUMS.txt\` records the committed source and input fingerprints.

## 6. Status

- First-factor zero and threshold condition: numerically verified with a large margin.
- Independent integral check: passed.
- Mode/time-step convergence: passed at the recorded resolutions.
- Global hazard inequality \(h_R>\ell_1\): numerically supported; interval proof remains open.
- No changes were made to the frozen manuscript or submission files.
