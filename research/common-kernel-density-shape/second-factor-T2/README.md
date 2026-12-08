# Second spectral factor T2: finite-mode diagnostic

**Status:** numerical convergence diagnostic; analytic preservation proof remains open.

The first factor has already been proved to have exactly one positive-to-negative crossing. This package studies
\[
f_1=T_1G,\qquad f_2=T_2f_1,
\]
with
\[
\lambda_1=5.85153416383962693045868182874197885\ldots,
\quad \mu_1=\ell_1,
\]
\[
\lambda_2=15.8011230646448328251472294974890633184\ldots,
\quad \mu_2=r_2=103.5096693904746\ldots.
\]

The full Robin--Robin first two eigenvalues were isolated in 80-digit interval arithmetic. The second \(k_2\) bracket has width \(2\times10^{-40}\), opposite interval characteristic signs, and Sturm zero count one at both endpoints. Reproduction: \`certify_full_lambda_modes.py\`.

## Numerical findings

| Conditional modes | \(\Delta t\) | Zero of \(T_2T_1G\) | Second zero of \((T_1G)'\) |
|---:|---:|---:|---:|
| 50 | \(10^{-6}\) | 0.03129767 | 0.04343079 |
| 75 | \(10^{-6}\) | 0.03175654 | 0.04357824 |
| 100 | \(10^{-6}\) | 0.03198677 | 0.04365204 |
| 100 | \(5\times10^{-7}\) | 0.03198792 | 0.04365211 |
| 100 | \(2.5\times10^{-7}\) | 0.03198849 | 0.04365215 |

At the last resolution:
\[
f_1(d_1)\simeq-0.06696431,\qquad
y_2(d_1)\simeq-0.00169391,
\]
\[
f_2(d_1)\simeq-0.01165767.
\]
At the computed zero \(t_2\simeq0.03198849\):
\[
f_1(t_2)\simeq-0.06251476,\qquad
f_1'(t_2)\simeq-0.96280696,
\]
\[
-\frac{f_1'(t_2)}{f_1(t_2)}\simeq-15.4013<\mu_2.
\]
The output derivative at the zero is approximately \(-1.1348\), so the observed crossing is downward.

An independent Simpson quadrature check reproduces the ODE-recursion values at the T2 zero and at \(d_1\), with absolute differences below \(2.2\times10^{-13}\). Results: \`independent_check.json\`.

## Exact proof reduction

Let \(c_1\) be the unique zero of \(f_1\), and let \(d_1\) be the first minimum of \(f_1\) after \(c_1\). If the following two benchmark-specific facts are certified,
\[
f_1'(t)<0\quad(c_1<t<d_1),
\qquad
y_2(d_1)<0,
\]
then the second-factor theorem follows immediately.

Indeed, at any zero of \(f_2\) in \((c_1,d_1)\),
\[
f_2'=\lambda_2f_1+a_2f_1'<0.
\]
Also \(f_2(c_1)>0\). Since \(f_1(d_1)<0\) and \(y_2(d_1)<0\), we have \(f_2(d_1)<0\). For all later times, \(f_1<0\); the ODE
\[
y_2'=\lambda_2(f_1-y_2)
\]
keeps \(y_2\) negative after \(d_1\), so \(f_2<0\) thereafter. Thus the two displayed facts are sufficient for
\[
S^-(T_2T_1G)=1.
\]

The finite-mode computations support both facts with substantial margins. They do not yet provide an interval certificate for \(f_1'\) on \((c_1,d_1)\) or for \(y_2(d_1)\). These are the only two numerical-analysis targets for the next stage.

## Reproduction

First run the first-factor CDF certificate package to generate the 100-mode interval spectrum:
\`../first-factor-T1/cdf-sign-certificate-100-mode/run_all.sh\`.

Then run the T2 package:
\`./run_all.sh\`.

The calculation uses the certified conditional eigenvalue intervals, long-double arithmetic, sequential exponential-factor convolution, and independent Simpson quadrature. Mode truncation and time-step refinement are reported separately. This is a finite-mode diagnostic, not an infinite-spectrum proof.
