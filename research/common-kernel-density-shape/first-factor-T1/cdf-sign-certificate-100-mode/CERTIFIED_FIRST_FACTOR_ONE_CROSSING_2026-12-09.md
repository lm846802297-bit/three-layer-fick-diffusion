# First spectral factor: certified single crossing for the three-layer Robin benchmark

**Date:** 2026-12-09  
**Status:** completed for the fixed three-layer benchmark  
**Scope:** the first zero-inflated exponential factor acting on the infinite-spectrum residual CDF difference

## 1. The two CDF signs are now certified

Let
\[
G(t)=F_L(t)-F_R(t),
\]
where the residual laws have transforms
\[
\widehat F_L(p)=\frac1p\frac{1+p/r_1}{1+p/\ell_1},\qquad
\widehat F_R(p)=\frac1p\prod_{n\ge2}\frac{1+p/\ell_n}{1+p/r_n}.
\]
The two required inequalities are
\[
\boxed{G(0.025)<0,\qquad G(0.03)-G(0.025)<0.}
\tag{1}
\]

The certified outward upper bounds are
\[
\boxed{G(0.025)<-0.14589451774211549266,}
\tag{2}
\]
\[
\boxed{G(0.03)-G(0.025)<-0.01236185848277572862.}
\tag{3}
\]
Both margins are large compared with the numerical enclosure widths.

## 2. Certified conditional spectra

The first 100 left and reversed-right conditional eigenvalues were isolated in 70-digit interval arithmetic. Candidate brackets were seeded by a dense floating scan, then independently indexed by interval Prüfer phases. At the two endpoints of the nth bracket, the characteristic function has opposite interval-certified signs and the Prüfer zero counts are exactly \(n-1\) and \(n\). Thus each bracket contains precisely the nth eigenvalue.

The same interval comparisons certify
\[
\ell_1<r_1,\qquad r_n<\ell_n\quad(2\le n\le100).
\]
The full 70-digit 100-pair enclosure, endpoint signs, and Prüfer counts are generated as \`mode_intervals_100.json\` by \`run_all.sh\`. The committed \`mode_intervals_100_compact.csv\` preserves every interval after outward widening by \(10^{-22}\) and 30-significant-digit formatting, together with endpoint signs and Prüfer counts. Input and source fingerprints are recorded in the generated full JSON.

## 3. Infinite spectral tail: exponential-moment Chernoff bound

For \(n\ge2\), the right residual delay factor has the Bernoulli--exponential representation
\[
X_n=B_nE_n,\qquad
\Pr(B_n=1)=w_n=1-\frac{r_n}{\ell_n},\qquad
E_n\sim\operatorname{Exp}(r_n).
\]
Write
\[
S_{>100}=\sum_{n\ge101}X_n.
\]
The right half of the benchmark is uniform. Its reversed Robin--Dirichlet characteristic equation is
\[
\cos(k_n/2)+\frac4{k_n}\sin(k_n/2)=0.
\]
Its nth root lies in \(((2n-1)\pi,2n\pi)\), so
\[
r_n=k_n^2>4\pi^2(n-\tfrac12)^2.
\]
Consequently, with
\[
r_*:=4\pi^2(100.5)^2,
\]
we have
\[
\sum_{n\ge101}\mathbb E X_n
\le \sum_{n\ge101}\frac1{r_n}
\le m_*:=\frac1{4\pi^2}
\left(\frac1{100.5^2}+\frac1{99.5}\right)
<0.000257083726311052.
\tag{4}
\]

For \(0<\theta<r_*\),
\[
\mathbb E e^{\theta X_n}
=1+\frac{w_n\theta}{r_n-\theta},
\]
and hence
\[
\log\mathbb E e^{\theta S_{>100}}
\le \frac{\theta m_*}{1-\theta/r_*}.
\]
Choose \(\theta=r_*/4\) and \(\varepsilon=2\times10^{-4}\). Chernoff's inequality gives
\[
\boxed{
\Pr(S_{>100}>m_*+\varepsilon)
<1.125621448891\times10^{-5}.
}
\tag{5}
\]
This is an infinite-tail bound; no finite-mode replacement is made in the final CDF inequalities.

## 4. Outward-rounded finite-mode CDF recurrence

For the first 99 residual factors (modes \(2,\ldots,100\)), set
\[
\Delta t=5.00000000000000000018125\times10^{-7},\qquad
z_n=e^{-r_n\Delta t},
\]
\[
\beta_n=\frac1{r_n\Delta t}-\frac1{e^{r_n\Delta t}-1}.
\]
Given a grid mass sequence \(p_k\), define
\[
c_k=p_k+z_nc_{k-1},\qquad c_{-1}=0.
\]
The next factor is propagated by
\[
\boxed{
 p_k^{\rm new}
 =\frac{r_n}{\ell_n}p_k
 +\left(1-\frac{r_n}{\ell_n}\right)(1-z_n)
 \left[(1-\beta_n)c_k+\beta_nc_{k-1}\right].
}
\tag{6}
\]
This recurrence is the exact distribution of the sum after replacing each exponential waiting time by stochastic rounding to its two neighboring grid points. Conditional on the original waiting time, the rounded value has the same mean and differs from it by at most \(\Delta t\). Thus the total coupling error for 99 factors is at most \(99\Delta t\), and we use the slightly larger bound
\[
e:=100\Delta t<0.000050000000000000000002.
\tag{7}
\]

All rate-dependent coefficients in (6) were formed from the 100 interval eigenvalue pairs with 70-digit \`mpmath.iv\` arithmetic. The positive recurrence was then evaluated in C++ \`long double\` (64-bit significand), with \`nextafterl\` outward expansion after every multiplication and addition. The compiler was \`g++ 14.2.0\`, using \`-O3 -std=c++17\` without fast-math. The three resulting CDF intervals are:

| Grid index | CDF interval |
|---:|---:|
| 48985 | [0.921128709346816231602791, 0.921128709346829430083727] |
| 50100 | [0.925670888655409764955023, 0.925670888655423196268376] |
| 58985 | [0.953483848183086550251170, 0.953483848183101682189841] |

The actual grid times are the corresponding indices multiplied by the enclosed long-double \(\Delta t\). The first and third grid points lie below the shifted lower-CDF arguments used below; the middle grid point lies above the upper-CDF argument.

A second implementation using SciPy's \`lfilter\` in long-double arithmetic places all three point estimates inside the C++ outward intervals. The independent values and containment checks are recorded in \`independent_check.json\`.

## 5. Transfer from the finite grid to the infinite residual law

Let \(F_{100}\) denote the CDF of the sum of modes 2 through 100, and \(F_{\rm grid}\) the stochastic-grid CDF. Put
\[
\delta=m_*+\varepsilon.
\]
Independence of the omitted tail and the first 99 factors, together with (5), gives
\[
F_R(t)\ge (1-p_*)F_{100}(t-\delta),
\qquad p_*:=1.125621448891\times10^{-5}.
\]
The deterministic grid coupling gives
\[
F_{100}(t-\delta)\ge F_{\rm grid}(t-\delta-e),
\qquad
F_{100}(t)\le F_{\rm grid}(t+e).
\]
Using the certified grid points in Section 4 and outward interval evaluation of
\[
F_L(t)=1-\left(1-\frac{\ell_1}{r_1}\right)e^{-\ell_1t},
\]
we obtain
\[
F_R(0.025)>0.921118340924491931774205,
\]
which, together with
\[
F_L(0.025)<0.775223823182376439112613,
\]
gives (2).

Likewise,
\[
F_R(0.03)-F_R(0.025)>0.0278022269089564946607435,
\]
whereas
\[
F_L(0.03)-F_L(0.025)<0.0154403684261807660395622.
\]
Their difference gives (3).

The final outward-interval values and all Boolean acceptance checks are preserved in \`cdf_100_interval_results.json\`.

## 6. First-factor single-crossing theorem

Let \(c\) be the unique zero of \(G\), and define
\[
y(t)=\lambda_1\int_0^t e^{-\lambda_1(t-s)}G(s)\,ds,
\qquad
q(t)=T_1G(t)=a_1G(t)+(1-a_1)y(t),
\]
where \(a_1=\lambda_1/\ell_1\). Then
\[
\boxed{q'(t)+\lambda_1q(t)=\lambda_1G(t)+a_1G'(t).}
\tag{8}
\]

The established residual-CDF theorem gives \(G>0\) before \(c\), \(G<0\) after \(c\), and the derivative sign pattern \(G'=+,-,+\), with positive derivative near both endpoints. Since \(G(0+)>0\), the first zero of \(G'\) lies before \(c\). The second zero, denoted \(d\), lies after the point \(\xi\in(0.025,0.03)\) supplied by (3), so \(d>0.025\). Therefore
\[
G(t)<0,\quad G'(t)<0\qquad(c<t<d).
\]
At every zero of \(q\) in this interval, (8) yields
\[
q'(t)=\lambda_1G(t)+a_1G'(t)<0.
\tag{9}
\]
Also \(q(c)>0\), because \(G\) is positive on \((0,c)\) and hence \(y(c)>0\).

The already interval-verified exponential-moment estimates give
\[
y(0.025)<0.0353533378,\qquad y(0.08)<0,
\]
\[
u(0.08):=-G(0.08)>0.0954664535546691,
\]
\[
\frac{a_1}{1-a_1}>0.698144379622956,
\qquad
\frac{y(0.025)}{u(0.08)}<0.3703.
\]
If \(d\le0.08\), then on \([d,0.08]\), \(u=-G\) decreases and, while \(y>0\), the equation \(y'=\lambda_1(G-y)\) makes \(y\) decrease. Hence
\[
\frac{y(t)}{u(t)}\le\frac{y(0.025)}{u(0.08)}
<0.3703<\frac{a_1}{1-a_1},
\]
so \(q(t)=-a_1u(t)+(1-a_1)y(t)<0\). If \(y(t)\le0\), the same conclusion is immediate. For all \(t\ge0.08\), both \(G(t)\) and \(y(t)\) are negative, so \(q(t)<0\) there. In particular, \(q(d)<0\), whether \(d\) lies before or after 0.08.

Since \(q(c)>0\), \(q(d)<0\), and every zero in \((c,d)\) is a strict downward crossing by (9), there is exactly one zero. The output remains negative after \(d\) and positive before \(c\). Therefore
\[
\boxed{S^-(T_1G)=1.}
\]

**Conclusion:** the first zero-inflated exponential spectral factor preserves the single positive-to-negative crossing for the fixed three-layer Robin benchmark. This closes the first-factor step of the factorwise programme.

## 7. Reproduction and provenance

Run from this directory:

\`\`\`bash
./run_all.sh
\`\`\`

The full run takes about 9.6 seconds in the recorded Linux CPU environment. The package stores:
- exact benchmark input and a compact outward-widened 100-pair spectral interval table;
- the script that regenerates the full 70-digit mode-indexed spectral intervals;
- interval coefficient generator and generated coefficients;
- C++ outward-rounded grid recurrence and its raw output;
- an independent SciPy long-double recurrence check;
- the final Chernoff/CDF interval calculation;
- run metadata and SHA-256 fingerprints.

The calculations were executed locally in the ChatGPT Linux environment, not through GitHub Actions. The frozen manuscript was not modified.
