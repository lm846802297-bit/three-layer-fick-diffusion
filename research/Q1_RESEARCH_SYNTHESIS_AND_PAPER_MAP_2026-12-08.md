# Research synthesis and manuscript map: Q1 capture-order theorem

**Snapshot:** 2026-12-08  
**Repository:** lm846802297-bit/three-layer-fick-diffusion  
**Manuscript branch:** manuscript/q1-robustness-2026-12-08  
**Research evidence branch:** theory/parameter-sensitivity-theorems-2026-12-06  
**Target journal:** *Journal of Physics A: Mathematical and Theoretical*

## 1. Paper identity and scope

The manuscript develops one connected result with two levels of strength:

1. At the central equal-resistance benchmark, the physical cumulative-capture difference has **exactly one simple positive-time zero**.
2. Throughout the explicit six-dimensional Q1 enclosure around that benchmark, the physical cumulative-capture difference has **at most two distinct positive-time zeros**, including tangencies.

The two statements use the same first-mode transformation and derivative-response ratio. The first is an exact benchmark result; the second is a parameter-uniform stability theorem.

The paper is the three-layer Fick--Robin project. It is separate from the submitted *Journal of Statistical Physics* manuscript, “Crossing and Recrossing of Cumulative Capture Probabilities in One-Dimensional Robin Diffusion” (JOSS-D-26-00734). The JSP submission remains on its own review track. The exact-three-crossing and late-triple constructions in the repository concern other parameter sets and remain separate results; they are not part of this paper's theorem or numerical evidence.

The working title remains:

**Exactly One Capture-Order Reversal in a Three-Layer Fick--Robin Benchmark**

The Q1 theorem is included as the parameter-robustness result supporting the benchmark theorem.

## 2. Main physical definitions

For a midpoint source \(x_0=1/2\), define
\[
A_L(t;\theta)=\kappa_L\int_0^t p(0,s;\theta)\,ds,\qquad
A_R(t;\theta)=\kappa_R\int_0^t p(1,s;\theta)\,ds,
\]
and
\[
\Delta_{\rm cap}(t;\theta)=A_L(t;\theta)-A_R(t;\theta).
\]
Let \(a_i(\theta)=A_i(\infty;\theta)>0\), \(F_i=A_i/a_i\), and
\[
G_i=F_i+\frac{F_i'}{\lambda_1},\qquad P_i=G_i',
\qquad \gamma(\theta)=\frac{a_L(\theta)}{a_R(\theta)}>0,
\qquad r(t,\theta)=\frac{P_R(t,\theta)}{P_L(t,\theta)}.
\]
The exact identities are
\[
J=(\partial_t+\lambda_1)\Delta_{\rm cap}
=\lambda_1a_L\left(G_L-\frac{G_R}{\gamma}\right),
\]
\[
H=G_R-\gamma G_L,\qquad H'=P_L(r-\gamma),
\]
\[
J=-\frac{\lambda_1a_L}{\gamma}H,\qquad
\frac{d}{dt}\left(e^{\lambda_1t}\Delta_{\rm cap}\right)
=e^{\lambda_1t}J.
\]
The ratio \(r\) is the derivative-response ratio of the transformed cumulative captures. It is not the raw ratio \(A_R/A_L\).

## 3. Theorem architecture

### Theorem A — strict log-concavity

On the positive component \((0,t_*(\theta))\),
\[
\partial_t^2\log r(t,\theta)<0.
\]
The proof uses
\[
\partial_t^2\log r=-\Delta_{\rm rev}+\mathcal R,\qquad
\Delta_{\rm rev}=h_X'-h_T',
\]
with \(\Delta_{\rm rev}>0\) and \(\mathcal R<0\) on the required domains.

### Theorem B — Q1 at-most-two-crossings

For every \(\theta\in\mathcal Q_1\),
\[
\boxed{\#\{t>0:\Delta_{\rm cap}(t;\theta)=0\}\le2.}
\]
The Q1 certificates give
\[
P_L>0,\quad r(0+)=r(t_*)=0,\quad
r(t)<0\ (t>t_*),\quad
\partial_t^2\log r<0\ (0<t<t_*).
\]
Strict log-concavity makes the positive superlevel set \(\{r>\gamma(\theta)\}\) an interval, so \(r=\gamma(\theta)\) has at most two solutions. The two Rolle steps transfer this count through \(H\), \(J\), and \(e^{\lambda_1t}\Delta_{\rm cap}\) to the physical capture difference.

### Theorem C — exactly one crossing at the central benchmark

At
\[
\theta_0=\left(25,\frac14,1,\frac{25}{66},4,4\right),
\]
the branch resistances are equal, so \(\gamma(\theta_0)=1\). The weighted-average identity for
\[
S(t)=\frac{G_R(t)}{G_L(t)}
=\frac{\int_0^t r(u)G_L'(u)\,du}{\int_0^tG_L'(u)\,du}
\]
and the positive first modal coefficient show that \(S=1\) is crossed exactly once, from below. The physical capture difference therefore has exactly one simple positive-time zero, with certified bracket
\[
0.06411105444155<t_{\rm cross}<0.06411105444156.
\]

## 4. Q1 parameter box

The Q1 enclosure is the outward physical-coordinate box
\[
\begin{aligned}
D_1&\in[24.9999999975,25.0000000025],\\
D_2&\in[0.249999999975,0.250000000025],\\
D_3&\in[0.9999999999,1.0000000001],\\
z&\in[0.3787878787500000000,0.3787878788257575758],\\
\kappa_L&\in[3.9999999996,4.0000000004],\\
\kappa_R&\in[3.9999999931,4.0000000069].
\end{aligned}
\]
The widths are \(w_1=z\), \(w_2=1/2-z\), \(w_3=1/2\). The box contains the physical-coordinate image of the Q1 normal chart. The central point is the equal-resistance benchmark.

## 5. Claim-to-evidence ledger

| Manuscript claim | Quantitative evidence | Authoritative artifact |
|---|---|---|
| Half-spectrum ordering | \(L_1<\lambda_2<R_1\) uniformly on Q1 | q1_optical_constants_output.json |
| Left transformed derivative | \(P_L>0\) for all \(t>0\) | Q1_AT_MOST_TWO_CROSSINGS_THEOREM_2026-12-08.md; optical constants and CDF factorization |
| Optical endpoint | \((\ell_T^2-\ell_X^2)/4>0.03719008262258953167\) | q1_optical_constants_output.json; short-time certificate |
| Short-time curvature | Origin: \(\Delta_{\rm rev}>0.07436916972209/t^3\), \(\mathcal R<-60.2563602162\); 169/169 panels | Q1_SHORT_TIME_CURVATURE_CERTIFICATE.md; replay archive |
| Central response jet | 46 modes, 552 coefficient-derivative intervals, 276 eigenvalue-derivative intervals, 126 independent 90-digit derivative checks | Q1_MODAL_DERIVATIVE_CERTIFICATE_INDEX.md; q1_response_jet_output.json |
| Central curvature | \(-6384.6638358387<g_{tt}<-48.8045005362\) on \([0.025,0.070]\) | q1_response_jet_output.json |
| Moving threshold | \(0.10460<t_*(\theta)<0.10464\), with \(P_R'<0\) on the bracket | q1_response_jet_output.json; q1_late_time_curvature_output.json |
| Late compact curvature | 192 panels on \([0.070,0.10460]\), \(g_{tt}<-63.6508\) | Q1_LATE_TIME_CURVATURE_AND_THRESHOLD_CERTIFICATE.md |
| Reverse-hazard gap | 169 + 192 + 768 adjacent panels; 960-panel compact minimum lower bound \(13.0535615320362788\) | Q1_DELTA_GLOBAL_COMPACT_COVER_2026-12-08.md; q1_delta_global_compact_output.json |
| Late \(P_R\) sign | Mode-2 magnitude \(>0.03099733255369\); full higher-mode tail \(<0.00512442795335\); margin \(>0.02587290460034\) | Q1_POSTTHRESHOLD_MODAL_EDGE_SIGN_CERTIFICATE_2026-12-08.md; q1_postthreshold_modal_edge_sign_output.json |
| Global crossing count | 19/19 acceptance checks; zero failed checks | Q1_GLOBAL_AT_MOST_TWO_CROSSINGS_MANIFEST.json |
| Exact benchmark crossing | 112-mode interval bracket \(0.06411105444155<t_{\rm cross}<0.06411105444156\) | manuscript/robin_capture_crossings_supplement.tex, Section “Exact one-crossing refinement” |

## 6. Fixed numerical and provenance facts

- The Q1 central response-jet archive contains **126** independent 90-digit derivative checks, not 756. The paper uses the committed count.
- The 46-mode archive includes all continuous Q1 modal and eigenvalue derivative intervals; the differentiated infinite tail is below \(2.918\times10^{-16}\) on the central interval and below \(3.054\times10^{-16}\) on the threshold bracket.
- The 169-panel short-time ledger was independently reconstructed from ten native slices. Its aggregate JSON and gzip outputs were regenerated byte-for-byte.
- The optical-origin stage was rerun and its output matched byte-for-byte after the stale provenance hashes were corrected.
- The full native 192-panel pre-threshold reverse-hazard output is retained. The independent PR review performed a two-panel smoke replay of its driver, not a full 192-panel rerun; the manuscript must preserve that distinction.
- The full raw panel arrays are retained in the companion reproducibility bundle. The repository also contains compressed per-panel lower-bound ledgers and exact hashes.
- The full-path optical bounds \(W_0,\ldots,W_3\) are frozen outward inputs from the Q1 optical-transfer audit. The current replay verifies their logarithmic-jet consequences and signed endpoint jets; the generator source for those four bounds is not included in the replay bundle.
- No spectral roots or modal coefficients are recomputed for manuscript assembly.

Key SHA-256 identifiers:
- Q1 optical input: b1f1f2e779731e8e98cc6256b973232688172d4597fe54f438a43e59baca255f
- Q1 optical constants output: 23df23a74d62fbc3caa8fefed19429599e38f720a736cb9218375d4809b26a30
- 960-panel reverse-hazard ledger: 11eedced340e7f1710c1e22fd3ac8b99e6b521d634a2fdee117e4df7d20d7bbe
- Verified short-time replay archive: 2ca3ae4c72876204ce9db0d27bb9fa8c8230462bb513e126c4c6eefd9ebc7dff
- Native 46-mode modal data: 6f9aa6d6ac273dc7b3c50ec5b271d4106a437ceb108049d027d80613fc57b903

## 7. Literature and citation map

- The multilayer resolvent, transfer-matrix, and renewal framework is positioned against Bressloff's multilayer diffusion work and Frömberg--Höfling's partitioned-space first-passage framework.
- The boundary-local-time interpretation is positioned against Grebenkov's two-boundary and encounter-based work.
- The log-concavity background is positioned against Keilson and Saumard--Wellner.
- The DRHR convolution-closure step is cited to Marshall and Olkin (2007), Proposition F.9, with Shaked and Shanthikumar (1994), Corollary 1.B.33, retained as an alternative source.

The literature claim is deliberately narrow: the paper's new theorem concerns strict log-concavity of the exact transformed derivative-response ratio and the resulting zero count for the physical cumulative-capture difference.

## 8. Manuscript map

| Section | Role |
|---|---|
| Abstract and Introduction | Present exact benchmark result and Q1 robustness theorem |
| Model and benchmark | Define central model and six-dimensional Q1 enclosure |
| First-mode transformation | Establish \(G_L,G_R,J,r\) and the exact spectral factorization |
| Curvature and strict log-concavity | Prove the response-ratio shape theorem |
| Level-set and Rolle reduction | Derive the general two-zero mechanism |
| Q1 robustness theorem | Extend the two-zero bound uniformly over Q1 |
| Exact benchmark crossing count | Sharpen the central point to exactly one simple crossing |
| Supplementary Material | Full interval, spectral-tail, and provenance records |

## 9. Acceptance checklist for the paper draft

- [x] Exact benchmark model, resistance equality, and mass balance.
- [x] Exact first-mode transform and response-ratio factorization.
- [x] Strict log-concavity on the positive response-ratio interval.
- [x] General two-zero/Rolle argument.
- [x] Q1 six-parameter box and uniform at-most-two theorem.
- [x] Late-time sign of \(P_R\) from mode-2 dominance over the full infinite tail.
- [x] Exact-one benchmark refinement and certified crossing bracket.
- [x] Quantitative claims linked to archived outputs and provenance.
- [ ] Compile the revised LaTeX and inspect the PDF.
- [ ] Run a final notation, citation, and equation-reference audit.
- [ ] Freeze source, supplement, bibliography, PDF, and the companion reproducibility bundle.
