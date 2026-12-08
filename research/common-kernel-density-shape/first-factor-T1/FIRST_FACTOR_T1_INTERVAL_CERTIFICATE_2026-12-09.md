# First-factor T1: 3200-mode interval spectrum and CDF sign certificate

**Status: the two remaining finite-grid CDF signs are now certified.** This closes the numerical enclosure step in the first-factor one-crossing reduction recorded in `ONE_CROSSING_REDUCTION_2026-12-09.md`.

## 1. Certified conditional spectra

For each conditional Robin spectrum, the numerical scan is used only to locate candidate roots. Every one of the first 3200 roots is then enclosed by 80-digit bisection. At both endpoints of every bracket:

- the interval characteristic value has a strict, opposite sign at the two endpoints;
- the interval Prüfer/Sturm zero count is exactly `n-1` at the lower endpoint and `n` at the upper endpoint.

The resulting interval table therefore identifies the mode number, rather than relying on a floating-point root ordering. The interval ordering checks give

\[
\ell_1<r_1,
\qquad r_n<\ell_n\quad (2\le n\le 3200),
\]

with minimum certified gap

\[
\min_{2\le n\le 3200}(\ell_n-r_n)
\ge 72.2449660212229795966874598778.
\]

The first-mode intervals are

\[
\ell_1\in[14.233087227404835879548900134464,
          14.233087227404921660278857703613],
\]

\[
r_1\in[20.956797200782094257384607002518,
        20.956797200782198345857629032410].
\]

The root-isolation script regenerates the exact high-precision interval table `spectrum_intervals_3200.csv`; `make_compact_root_intervals.py` produces the outward-expanded binary64 compact table `spectrum_intervals_3200_compact.csv.xz`. Both generated tables and the long-double input arrays are included in the local reproducibility archive; GitHub stores the source scripts and machine-readable certificate summaries. The compact table is obtained by applying `nextafter` downwards to every lower endpoint and upwards to every upper endpoint.

## 2. Propagation of root-input uncertainty

For each residual factor, the delay law is

\[
P_n=q_n\delta_0+(1-q_n)\operatorname{Exp}(r_n),
\qquad q_n=\frac{r_n}{\ell_n}.
\]

Let \((r_n^0,\ell_n^0)\) be the long-double midpoint inputs, and let \(\delta_r,\delta_\ell\) bound the full interval radii including decimal-to-long-double parsing. On the certified root rectangle,

\[
|q_n-q_n^0|
\le \frac{\delta_r}{\ell_{n,\min}}
 +\frac{r_{n,\max}\delta_\ell}{\ell_{n,\min}^2}.
\]

The exponential family satisfies

\[
\operatorname{TV}(\operatorname{Exp}(r_n),\operatorname{Exp}(r_n^0))
\le \frac{\delta_r}{e\,r_{n,\min}}.
\]

Consequently,

\[
\operatorname{TV}(P_n,P_n^0)
\le |q_n-q_n^0|+\frac{\delta_r}{e\,r_{n,\min}}.
\]

Tensorization over the independent factors gives the finite-product law bound

\[
\boxed{\eta_{\rm roots}=1.6078301640941123181\times10^{-14}.}
\]

This bounds the CDF error at every time caused by replacing the exact spectral parameters by the long-double midpoint inputs.

## 3. Time-grid and infinite-tail bounds

The discrete exponential recurrence uses

\[
\Delta t=1.5625\times10^{-7},\qquad N=3200.
\]

Each mean-preserving two-point exponential quantization moves a delay by at most one grid interval. Thus the sum is coupled with deterministic error

\[
N\Delta t=0.0005.
\]

For the omitted modes \(n>3200\), the Robin/Dirichlet comparison gives

\[
r_n\ge 4\pi^2(n-\tfrac12)^2.
\]

The integral-test tail estimates used here are

\[
\mathbb E T_{>3200}\le 7.9194\times10^{-6},
\qquad
\operatorname{Var}(T_{>3200})\le1.3073\times10^{-14}.
\]

With \(\varepsilon=2\times10^{-5}\), Chebyshev gives

\[
P(T_{>3200}>\varepsilon)\le8.9573\times10^{-5}.
\]

Combining grid and tail shifts gives the required total time shift

\[
0.0005+0.00002=0.00052.
\]

## 4. Long-double recurrence error allowance

The CDF recurrence was evaluated independently in C++17 using 80-bit `long double` (`LDBL_MANT_DIG=64`). For \(M=512000\) grid points and \(N=3200\) factors, the operation-count estimate based on \(u=2^{-64}\) is

\[
10N\gamma_{2M+30}=1.7764088811\times10^{-9}.
\]

The certificate adopts the more conservative absolute CDF allowance

\[
\boxed{\eta_{\rm fp}=10^{-6},}
\]

which is more than 562 times the operation-count estimate. The combined root-input and arithmetic allowance is therefore included explicitly in the CDF bounds below.

## 5. Outward CDF intervals and the two signs

The long-double recurrence gives

| Grid time | \(F_{R,3200}^{\rm grid}(t)\) |
|---:|---:|
| 0.02448 | 0.919783681356297859639266 |
| 0.02552 | 0.928183584705513507642598 |
| 0.02948 | 0.952702957567287749397842 |
| 0.03052 | 0.957587715678983385214889 |

Using the certified first-mode intervals in

\[
F_L(t)=1-\left(1-\frac{\ell_1}{r_1}\right)e^{-\ell_1t},
\]

interval arithmetic gives

\[
F_L(0.025)\in[0.7752238231823739542652220398067,
               0.7752238231823796672803423335735],
\]

\[
F_L(0.03)\in[0.7906641916085548851288452264947,
              0.7906641916085602954893228939122].
\]

After applying the grid shift, infinite-tail probability, root-input TV and long-double arithmetic allowances, the first CDF sign is enclosed by

\[
\boxed{G(0.025)\in[-0.152960761523155632,
                    -0.144469285173902114].}
\]

The increment is enclosed from above by

\[
\boxed{G(0.03)-G(0.025)\le-0.008897858435555744.}
\]

Both inequalities are strict with large margins. These are the two finite-grid signs left open in the prior reduction note.

## 6. Consequence for the first-factor crossing

The analytic part of the reduction establishes that the first-factor auxiliary function is positive before the bracket, negative after the bracket, and that every zero in the intervening interval has strictly negative derivative. The two certified CDF inequalities above complete the remaining numerical enclosure step. Therefore the first-factor T1 contribution has exactly one strict positive-to-negative crossing on \((0,\infty)\).

The finite-mode root sequence in `numerical_results_summary.json` remains a numerical location estimate; the theorem is the uniqueness and crossing-direction statement. The finite-mode root is not presented as an interval-certified value of the infinite-spectrum crossing location.

## 7. Reproducibility

- `verify_first_factor_3200_spectrum.py`: root scan, high-precision bisection, interval endpoint signs, Sturm counts, and root-law TV bound.
- `make_compact_root_intervals.py`: outward binary64 interval export.
- `cdf_longdouble_3200.cpp`: independent C++17 long-double finite-grid recurrence.
- `certify_first_factor_cdf_signs.py`: combines root intervals, grid coupling, tail estimates, and forward-error allowance.
- `spectrum_interval_config.json`: fixed root-isolation parameters and operator geometry.
- `spectrum_intervals_3200_summary.json` and `cdf_sign_certificate_3200.json`: machine-readable acceptance records.

The root isolation ran locally on Linux with Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0, 80-digit point arithmetic and 60-digit interval arithmetic. The C++ recurrence ran locally with 64-bit-significand `long double`. No GitHub Actions computation was used.
