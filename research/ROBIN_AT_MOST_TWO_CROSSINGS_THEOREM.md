# At-most-two-crossings theorem for the physical cumulative-capture difference

## 1. Definitions and normalization

Let
\[
A_L(t)=\kappa\int_0^t p(0,s)\,ds,\qquad
A_R(t)=\kappa\int_0^t p(1,s)\,ds,
\]
and
\[
\Delta_{\rm cap}(t)=A_L(t)-A_R(t).
\]
Write the eventual capture amounts as \(A_L(\infty),A_R(\infty)>0\), and normalize
\[
F_L(t)=\frac{A_L(t)}{A_L(\infty)},\qquad
F_R(t)=\frac{A_R(t)}{A_R(\infty)},\qquad
\gamma=\frac{A_L(\infty)}{A_R(\infty)}>0.
\]
Thus
\[
\Delta_{\rm cap}(t)
=A_L(\infty)\left(F_L(t)-\frac{F_R(t)}{\gamma}\right).
\]
For the first spectral rate \(\lambda_1>0\), define
\[
G_L=F_L+\frac{F_L'}{\lambda_1},\qquad
G_R=F_R+\frac{F_R'}{\lambda_1}.
\]
Then the first-mode differential transform is the exact identity
\[
\boxed{
J(t):=(\partial_t+\lambda_1)\Delta_{\rm cap}(t)
=\lambda_1A_L(\infty)
\left(G_L(t)-\frac{G_R(t)}{\gamma}\right).
}
\tag{1.1}
\]

The derivative-response ratio is
\[
\boxed{r(t)=\frac{G_R'(t)}{G_L'(t)}.}
\tag{1.2}
\]

## 2. Positivity of the left transformed response derivative

For the fixed \(\kappa=4\) three-layer benchmark, the exact spectral/convolution factorization gives
\[
G_L'(t)=\frac{c}{b}[k'(t)+bk(t)]
=\frac{cM_X}{b}e^{-ct}
\left(F_X'(t)+\beta F_X(t)\right),
\]
where \(c,b,M_X,\beta>0\), and \(F_X,F_X'>0\) for \(t>0\). Therefore
\[
\boxed{G_L'(t)>0\qquad(t>0).}
\tag{2.1}
\]

The derivative-response ratio has the exact factorization
\[
r(t)=\frac{bM_Z}{a}
\frac{F_T(t)}{F_X(t)}
\frac{h_T(t)-\alpha}{h_X(t)+\beta},
\qquad
h_X=\frac{F_X'}{F_X},\quad h_T=\frac{F_T'}{F_T}.
\tag{2.2}
\]
Its positive interval is \((0,t_\star)\), where
\[
h_T(t_\star)=\alpha,\qquad
0.10462124<t_\star<0.10462125.
\]
The full-domain curvature certificate proves
\[
(\log r)''<0\qquad(0<t<t_\star).
\tag{2.3}
\]
The optical endpoint asymptotics give
\[
\beta_T=\frac1{16},\qquad
\beta_X=\frac{49}{1936},\qquad
\beta_T-\beta_X=\frac9{242}>0,
\]
and
\[
\frac{F_T(t)}{F_X(t)}
\sim C\exp\left(-\frac{9}{242t}\right),
\qquad
\frac{h_T(t)-\alpha}{h_X(t)+\beta}
\longrightarrow\frac{\beta_T}{\beta_X}.
\]
Hence
\[
\boxed{\lim_{t\downarrow0}r(t)=0.}
\tag{2.4}
\]
At the other end of the positive interval,
\[
\boxed{r(t_\star)=0.}
\tag{2.5}
\]
For \(t>t_\star\), \(h_T(t)<\alpha\), so
\[
\boxed{r(t)<0\qquad(t>t_\star).}
\tag{2.6}
\]

## 3. A strict-log-concavity superlevel lemma

Fix any \(\gamma>0\). Since \(r>0\) and \(\log r\) is strictly concave on \((0,t_\star)\), the superlevel set
\[
\{t\in(0,t_\star):r(t)>\gamma\}
\]
is an interval, possibly empty. Equations (2.4)–(2.6) show that \(r-\gamma<0\) near \(t=0\), at \(t=t_\star\), and for every \(t>t_\star\). Consequently,
\[
\boxed{r(t)=\gamma\text{ has at most two distinct solutions on }(0,\infty).}
\tag{3.1}
\]
Equivalently, \(r-\gamma\) has at most two sign changes.

## 4. First Rolle step: from the derivative ratio to the first-mode transform

Set
\[
H(t)=G_R(t)-\gamma G_L(t).
\]
By (1.2),
\[
\boxed{H'(t)=G_L'(t)[r(t)-\gamma].}
\tag{4.1}
\]
Since \(G_L'>0\), \(H'\) has the same zeros and sign changes as \(r-\gamma\). By (3.1), \(H'\) has at most two distinct positive-time zeros. The short-time optical behavior gives
\[
F_L(0)=F_R(0)=F_L'(0)=F_R'(0)=0,
\]
and hence
\[
H(0)=0.
\]
If \(H\) had three distinct positive-time zeros, then together with \(H(0)=0\) it would have four distinct zeros, forcing at least three distinct zeros of \(H'\) by Rolle's theorem. Therefore
\[
\boxed{H(t)=0\text{ has at most two distinct positive-time solutions.}}
\tag{4.2}
\]
Using (1.1),
\[
J(t)=-\frac{\lambda_1A_L(\infty)}{\gamma}H(t),
\]
so
\[
\boxed{J(t)=0\text{ has at most two distinct positive-time solutions.}}
\tag{4.3}
\]

Equivalently, the auxiliary ratio \(Q=G_R/G_L\) crosses the target level \(\gamma\) at most twice wherever \(G_L>0\).

## 5. Second Rolle step: from the first-mode transform to the physical capture difference

Define
\[
Y(t)=e^{\lambda_1t}\Delta_{\rm cap}(t).
\]
By (1.1),
\[
\boxed{Y'(t)=e^{\lambda_1t}J(t).}
\tag{5.1}
\]
The positive exponential factor preserves zeros, so (4.3) implies that \(Y'\) has at most two distinct positive-time zeros.

Because both cumulative captures vanish at the release time,
\[
Y(0)=\Delta_{\rm cap}(0)=0.
\]
If \(\Delta_{\rm cap}\) had three distinct positive-time zeros, then \(Y\) would have at least four distinct zeros including \(t=0\). Rolle's theorem would force at least three distinct positive-time zeros of \(Y'\), contradicting (5.1) and (4.3). Thus
\[
\boxed{
\Delta_{\rm cap}(t)=A_L(t)-A_R(t)
\text{ has at most two distinct zeros for }t>0.
}
\tag{5.2}
\]

In particular, the number of strict cumulative-capture order reversals obeys
\[
\boxed{N_{\rm cross}\le2.}
\tag{5.3}
\]

The proof bounds all distinct positive-time zeros, including tangencies, and therefore also bounds the strict sign-changing crossings.

## 6. Dependency chain and archived certificates

The at-most-two-crossings theorem depends on the following completed results:

1. Exact first-mode transform identity (1.1) and the normalized-response convention.
2. Exact derivative-response factorization (2.2).
3. Positivity \(G_L'>0\), from the positive CDF representation.
4. Optical endpoint limits \(r(0+)=0\), \(r(t_\star)=0\), and negativity for \(t>t_\star\).
5. Strict log-concavity \((\log r)''<0\) on \((0,t_\star)\), certified by the reverse-hazard gap and final-curvature component proofs.
6. Two applications of Rolle's theorem, with the initial zeros \(H(0)=0\) and \(\Delta_{\rm cap}(0)=0\) included explicitly.

The corrected threshold bracket is
\[
0.10462124<t_\star<0.10462125.
\]
The active numerical dependency chain is:
- ROBIN_CAPTURE_RATIO_STRICT_LOG_CONCAVITY_CERTIFICATE.md
- ROBIN_CORRECTED_CDF_FULL_DOMAIN_CURVATURE_CERTIFICATE_2026-12-05.md
- ROBIN_DELTA_ORIGIN_ANALYTIC_CERTIFICATE.md
- ROBIN_DELTA_SHORT_TIME_GEOMETRIC_CERTIFICATE.md
- ROBIN_DELTA_EARLY_MIDDLE_INTERVAL_CONTINUOUS_CERTIFICATE.md
- ROBIN_DELTA_MIDDLE_INTERVAL_CONTINUOUS_CERTIFICATE.md
- ROBIN_DELTA_LATE_SCALAR_INTERVAL_CERTIFICATE.md
- robin_delta_corrected_transfer_*_provenance_2026-12-06.json
- robin_capture_ratio_strict_log_concavity_provenance.json

The former threshold bracket near 0.1152143 and its dependent interval ledgers are historical. No spectral roots or residues are recomputed in this crossing-count reduction.
