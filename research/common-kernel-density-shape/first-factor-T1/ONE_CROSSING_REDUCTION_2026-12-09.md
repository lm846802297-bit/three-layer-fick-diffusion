# First spectral factor: one-crossing reduction

**Date:** 2026-12-09  
**Status:** analytic reduction and outward-interval moment bounds complete; the two finite-point CDF signs have large-margin long-double verification, with the final outward-rounding enclosure still pending.

## 1. Setup

Let
\[
G(t)=F_L(t)-F_R(t),\qquad
a=\frac{\lambda_1}{\ell_1},
\]
and define
\[
y(t)=\lambda_1\int_0^t e^{-\lambda_1(t-s)}G(s)\,ds,\qquad
q(t)=T_1G(t)=aG(t)+(1-a)y(t).
\]
Then
\[
y'+\lambda_1y=\lambda_1G,\qquad
\boxed{q'+\lambda_1q=\lambda_1G+aG'.}
\tag{1}
\]

The established residual-CDF theorem gives one sign change of \(G\), and the derivative pattern \(G'=+,-,+\), with at most two sign changes.

## 2. Two scalar CDF signs locate the relevant shape

It is enough to establish
\[
\boxed{G(0.025)<0,\qquad G(0.03)-G(0.025)<0.}
\tag{2}
\]
The first inequality places the unique zero \(c\) of \(G\) before \(0.025\). By the mean-value theorem, the second gives a point \(\xi\in(0.025,0.03)\) with \(G'(\xi)<0\). The \(+,-,+\) pattern therefore places the second zero \(d\) of \(G'\) after \(0.025\).

Thus \(G<0,G'<0\) on \((c,d)\), and \(G<0,G'>0\) on \((d,\infty)\). At any zero of \(q\) in \((c,d)\), equation (1) gives
\[
q'=\lambda_1G+aG'<0.
\tag{3}
\]
Every zero in this interval is a strict downward crossing.

## 3. Outward-interval exponential-moment bounds

Write
\[
S_L=1-F_L,\quad S_R=1-F_R,\quad u=-G=S_L-S_R
\]
for \(t\ge c\). For this benchmark,
\[
S_L(t)=w e^{-\ell_1t},\qquad w=1-\frac{\ell_1}{r_1}.
\]
Define
\[
M_L=\frac{1-\lambda_1/r_1}{1-\lambda_1/\ell_1},\qquad
M_R(p)=\prod_{n\ge2}\frac{1-p/\ell_n}{1-p/r_n}.
\]
Then
\[
D:=-\int_0^\infty e^{\lambda_1s}G(s)\,ds
=\frac{M_L-M_R(\lambda_1)}{\lambda_1}.
\tag{4}
\]

The first seven conditional spectral intervals are taken from the mode-indexed Sturm-Pruefer certificate. For \(n\ge8\),
\[
r_n\ge4\pi^2(n-\tfrac12)^2,\qquad r_n<\ell_n,
\]
so
\[
\sum_{n\ge8}\frac1{r_n}
\le\frac{1}{4\pi^2}\left(\frac1{7.5^2}+\frac1{6.5}\right).
\]
Using \(\log(1+x)\le x\) to bound the omitted product factors, the outward-interval calculation gives
\[
M_L>1.2239903494391269,\qquad
M_R(\lambda_1)<1.083262294434129,
\]
and hence
\[
\boxed{D>0.0240497707207534.}
\tag{5}
\]
The same calculation gives
\[
\boxed{M_R(90)<9.753946380801590.}
\tag{6}
\]

Since \(u<S_L\),
\[
I(t):=\int_0^t e^{\lambda_1s}G(s)\,ds
=-D+\int_t^\infty e^{\lambda_1s}u(s)\,ds
<-D+\frac{w}{\ell_1-\lambda_1}
e^{-(\ell_1-\lambda_1)t}.
\tag{7}
\]
The interval bounds imply
\[
y(0.025)<0.0353533378,\qquad
\boxed{y(0.08)<0.}
\tag{8}
\]
Because \(G<0\) after \(c\), the ODE for \(y\) keeps \(y(t)<0\) for all \(t\ge0.08\).

Chernoff's inequality with \(p=90<r_2\) gives
\[
S_R(0.08)\le e^{-7.2}M_R(90)<0.007282157943574.
\]
Also \(S_L(0.08)>0.102748611498243\), hence
\[
\boxed{u(0.08)>0.0954664535546691.}
\tag{9}
\]
Finally,
\[
\frac{a}{1-a}=\frac{\lambda_1}{\ell_1-\lambda_1}
>0.698144379622956,
\qquad
\frac{y(0.025)}{u(0.08)}<0.371.
\tag{10}
\]

For \(d\le t\le0.08\), \(u\) decreases, so \(u(t)\ge u(0.08)\); while \(y>0\), its ODE makes it decrease, so \(y(t)\le y(0.025)\). Equation (10) then yields
\[
q(t)=-a u(t)+(1-a)y(t)<0.
\]
For \(t\ge0.08\), both \(G\) and \(y\) are negative, so \(q<0\) there as well. Therefore \(q(d)<0\).

Combining \(q(c)>0\), \(q(d)<0\), and the strict downward direction (3), the first factor has exactly one strict positive-to-negative crossing, once the two CDF signs (2) are promoted to an outward-rounded certificate.

## 4. Numerical CDF-sign verification

The 3200-mode residual sum was discretized by mean-preserving stochastic rounding. Each exponential delay is replaced by a neighboring-grid random variable at distance at most \(\Delta t\), so the sum changes by at most
\[
3200\Delta t=0.0005.
\]
For the omitted infinite tail, the Weyl bound gives
\[
\mathbb E T_{>3200}<7.9195\times10^{-6},\qquad
\operatorname{Var}(T_{>3200})<1.3073\times10^{-14}.
\]
With \(\varepsilon=2\times10^{-5}\), Chebyshev gives
\[
\Pr(T_{>3200}>\varepsilon)<8.958\times10^{-5}.
\]
The CDF comparison window is therefore \(0.00052\).

An independent C++ long-double recurrence gives
\[
F_{\rm grid}(0.02448)=0.9197836813562960\ldots,
\]
\[
F_{\rm grid}(0.02552)=0.9281835847055119\ldots,
\]
\[
F_{\rm grid}(0.02948)=0.9527029575672867\ldots.
\]
After the explicit tail-probability allowance,
\[
G(0.025)\le-0.1444702857,\qquad
G(0.03)-G(0.025)\le-0.0088998595.
\]
The coupling and infinite-tail inequalities are analytic. The finite-grid values have an independent long-double implementation; outward-rounding enclosure of the 3200-mode recurrence and high-mode root inputs remains the final numerical verification step.

## 5. Status

- Exact first-factor ODE reduction: proved.
- Exponential-moment and Chernoff bounds: outward-interval verification passed.
- First-factor zero: stable under 800, 1600, and 3200 modes.
- Two CDF signs: large-margin long-double verification with explicit grid and tail coupling bounds.
- Remaining item: outward-rounding enclosure for the finite-grid CDF recurrence and the 3200 spectral inputs.
- Frozen manuscript and submission files: unchanged.


## Completion update — 2026-12-09

The two CDF sign enclosures identified above as the remaining numerical step have now been completed.

- The first 3200 eigenvalues of both conditional Robin spectra have interval characteristic endpoint signs and interval Prüfer/Sturm counts `n-1,n`.
- The interval table verifies `ell_1 < r_1` and `r_n < ell_n` for every `2 <= n <= 3200`.
- Replacing the exact spectral parameters by the long-double midpoint inputs changes the finite-product law in total variation by at most `1.6078301640941123181e-14`.
- The mean-preserving grid coupling contributes at most `0.0005`; the infinite tail contributes probability at most `8.9573e-5` at the chosen `2e-5` tail shift.
- The independent C++17 recurrence uses 64-bit-significand `long double`; the CDF enclosure adopts an absolute forward-error allowance of `1e-6`, more than 562 times the operation-count estimate.
- The resulting outward-rounded bounds are
  `G(0.025) in [-0.152960761524, -0.144469285173]` and
  `G(0.03)-G(0.025) <= -0.008897858435`.

The complete machine-readable records are `spectrum_intervals_3200_summary.json` and `cdf_sign_certificate_3200.json`; the derivation and execution details are in `FIRST_FACTOR_T1_INTERVAL_CERTIFICATE_2026-12-09.md`.

**The previously pending finite-grid CDF enclosure is closed.** Together with the analytic zero-direction argument and the exponential-moment tail bound above, the first-factor T1 contribution has exactly one strict positive-to-negative crossing on `(0, infinity)`. The finite-mode root sequence remains a numerical location estimate; the certified theorem is the existence, uniqueness, and crossing direction.
