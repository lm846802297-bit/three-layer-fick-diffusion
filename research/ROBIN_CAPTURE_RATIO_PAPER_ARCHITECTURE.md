> **Status update (2026-12-08):** This earlier architecture note predates the completed six-dimensional Q1 extension. The current manuscript scope and evidence ledger are maintained in [Q1_RESEARCH_SYNTHESIS_AND_PAPER_MAP_2026-12-08.md](Q1_RESEARCH_SYNTHESIS_AND_PAPER_MAP_2026-12-08.md). The paper now combines the exact-one central benchmark theorem with the Q1-uniform at-most-two-crossings theorem. Numerical acceptance is recorded in Q1_GLOBAL_AT_MOST_TWO_CROSSINGS_MANIFEST.json on the theory/parameter-sensitivity-theorems-2026-12-06 branch. This note is retained as historical design context.

# Paper architecture: at most two capture-order crossings in a three-layer Fick–Robin system

## 1. Paper scope and benchmark

**Working title:** *At Most Two Capture-Order Crossings in a Three-Layer Fick–Robin System*

The paper establishes a global crossing bound for the fixed equal-resistance three-layer Fick–Robin benchmark
\[
\kappa=4,\qquad
(w_1,w_2,w_3)=\left(\frac{25}{66},\frac4{33},\frac12\right),
\qquad
(D_1,D_2,D_3)=\left(25,\frac14,1\right),
\]
with midpoint release \(x_0=1/2\). The layer resistances agree:
\[
\frac{w_1}{D_1}+\frac{w_2}{D_2}
=\frac1{66}+\frac{32}{66}
=\frac12
=\frac{w_3}{D_3}.
\]

The target is the number of positive-time crossings of the physical cumulative-capture difference
\[
\Delta_{\rm cap}(t)=A_L(t)-A_R(t).
\]
The theorem will give \(N_{\rm cross}\le2\), counting distinct positive-time zeros and therefore also bounding strict sign-changing crossings.

This is the fixed \(\kappa=4\) response-ratio project. It remains separate from the \(\kappa=13/2\) late-triple construction and from the natural-scale Robin manuscript.

## 2. Physical responses and the exact derivative ratio

Normalize the cumulative capture responses by their eventual values:
\[
F_L(t)=\frac{A_L(t)}{A_L(\infty)},\qquad
F_R(t)=\frac{A_R(t)}{A_R(\infty)},
\qquad
\gamma=\frac{A_L(\infty)}{A_R(\infty)}>0.
\]
Define the first-mode transformed responses
\[
G_L(t)=F_L(t)+\frac{F_L'(t)}{\lambda_1},
\qquad
G_R(t)=F_R(t)+\frac{F_R'(t)}{\lambda_1}.
\]
Then
\[
J(t):=(\partial_t+\lambda_1)\Delta_{\rm cap}(t)
=\lambda_1 A_L(\infty)
\left(G_L(t)-\frac{G_R(t)}{\gamma}\right).
\]
The auxiliary ratio is
\[
\boxed{r(t)=\frac{G_R'(t)}{G_L'(t)}.}
\]
It is the derivative-response ratio of the transformed cumulative responses.

For the exact spectral factorization, set
\[
a=L_1,\qquad c=\lambda_2,\qquad b=R_1,
\qquad a<c<b,
\]
\[
\alpha=c-a,\qquad \beta=b-c.
\]
The product factors are
\[
K(s)=\prod_{i\ge2}\frac{1+s/R_i}{1+s/\lambda_{i+1}},
\qquad
\widehat\nu(s)=\prod_{i\ge2}\frac{1+s/L_i}{1+s/R_i}.
\]
Let
\[
M_X=K(-c),\qquad M_Z=\widehat\nu(-c),
\]
The min--max ordering \(\lambda_{i+1}\le R_i\) gives the normalized tilted product associated with \(K\) a probability-law representation. Denote the corresponding variable by \(X_c\), with CDF \(F_X\). The second product defines a normalized convolution kernel \(\nu_c\), with Laplace transform
\[
\widehat{\nu_c}(s)=\frac{\widehat\nu(s-c)}{M_Z}.
\]
Set \(F_T=F_X*\nu_c\), the normalized cumulative response associated with the right transformed derivative. Write \(F_X,F_T\) for the normalized cumulative-response functions, with derivatives \(f_X=F_X'\) and \(f_T=F_T'\), and define
\[
h_X=\frac{F_X'}{F_X},\qquad h_T=\frac{F_T'}{F_T}.
\]
The exact convolution identities are
\[
k(t)=M_Xe^{-ct}F_X(t),\qquad
(\nu*k)(t)=M_XM_Ze^{-ct}F_T(t),
\]
and
\[
G_L'(t)=\frac{c}{b}[k'(t)+bk(t)],
\qquad
G_R'(t)=\frac{c}{a}[(\nu*k)'(t)+a(\nu*k)(t)].
\]
Therefore
\[
\boxed{
r(t)=\frac{bM_Z}{a}
\frac{F_T(t)}{F_X(t)}
\frac{h_T(t)-\alpha}{h_X(t)+\beta}
=\frac{bM_Z}{a}
\frac{F_T'(t)-\alpha F_T(t)}
     {F_X'(t)+\beta F_X(t)}.
}
\]
In particular,
\[
G_L'(t)=\frac{cM_X}{b}e^{-ct}
\left(F_X'(t)+\beta F_X(t)\right)>0.
\]

The numerator factor \(h_T-\alpha\) has a unique zero because \(h_T\) is strictly decreasing:
\[
h_T(t_\star)=\alpha,\qquad
0.10462124<t_\star<0.10462125.
\]
Thus \(r>0\) on \((0,t_\star)\), \(r(t_\star)=0\), and \(r<0\) for \(t>t_\star\).

The optical endpoint asymptotics give
\[
F_T(t)\sim C_Tt^{-1/2}e^{-\beta_T/t},
\qquad
F_X(t)\sim C_Xt^{-1/2}e^{-\beta_X/t},
\]
where
\[
\beta_T=\frac1{16},\qquad
\beta_X=\frac{49}{1936},\qquad
\beta_T-\beta_X=\frac9{242}>0.
\]
The reverse-hazard quotient has a finite positive limit, while \(F_T/F_X\to0\). Hence
\[
\boxed{\lim_{t\downarrow0}r(t)=0.}
\]
The positive lobe of \(r\) therefore has zero limits at both ends of \((0,t_\star)\).

## 3. Main theorem: at most two positive-time capture-order crossings

**Theorem.** For the benchmark in Section 1, the physical cumulative-capture difference
\[
\Delta_{\rm cap}(t)=A_L(t)-A_R(t)
\]
has at most two distinct zeros on \(t>0\). In particular, the two walls can exchange their cumulative-capture ordering at most twice.

The proof has two steps.

### Step 1: strict log-concavity makes the derivative-ratio superlevel set an interval

The exact curvature decomposition is
\[
(\log r(t))''=-\Delta_{\rm rev}(t)+\mathcal R(t),
\qquad
\Delta_{\rm rev}(t)=h_X'(t)-h_T'(t),
\]
where
\[
\mathcal R=R_T+R_X,
\qquad
R_T=(\log(h_T-\alpha))'',
\qquad
R_X=-(\log(h_X+\beta))''.
\]
The complete interval and analytic certificates prove
\[
\boxed{\Delta_{\rm rev}(t)>0\quad(t>0),}
\qquad
\boxed{\mathcal R(t)<0\quad(0<t<t_\star).}
\]
Consequently,
\[
\boxed{(\log r(t))''<0\quad(0<t<t_\star).}
\]
For every \(\gamma>0\), strict log-concavity implies that
\[
\{t\in(0,t_\star):r(t)>\gamma\}
\]
is an interval (possibly empty). Together with \(r(0+)=r(t_\star)=0\) and \(r<0\) after \(t_\star\), the equation
\[
r(t)=\gamma
\]
has at most two distinct positive-time solutions. Equivalently, \(r-\gamma\) has at most two sign changes.

### Step 2: Rolle's theorem transfers the bound to the physical capture difference

Set
\[
H(t)=G_R(t)-\gamma G_L(t).
\]
The exact derivative-ratio identity gives
\[
\boxed{H'(t)=G_L'(t)\,[r(t)-\gamma].}
\]
Since \(G_L'(t)>0\), \(H'\) has the same sign changes as \(r-\gamma\), hence at most two. Therefore \(H\) has at most three distinct zeros on \([0,\infty)\) by Rolle's theorem. Since
\[
G_L(0)=G_R(0)=0,\qquad H(0)=0,
\]
it has at most two positive-time zeros.

The first-mode identity gives
\[
J(t)=(\partial_t+\lambda_1)\Delta_{\rm cap}(t)
=\lambda_1 A_L(\infty)
\left(G_L(t)-\frac{G_R(t)}{\gamma}\right)
=-\frac{\lambda_1 A_L(\infty)}{\gamma}H(t).
\]
Thus \(J\) has at most two distinct positive-time zeros. Finally,
\[
\frac{d}{dt}\left(e^{\lambda_1t}\Delta_{\rm cap}(t)\right)
=e^{\lambda_1t}J(t).
\]
If \(\Delta_{\rm cap}\) had three distinct positive-time zeros, then \(e^{\lambda_1t}\Delta_{\rm cap}\), together with its zero at \(t=0\), would have at least four distinct zeros. Rolle's theorem would force at least three distinct positive-time zeros of \(J\), a contradiction. Therefore
\[
\boxed{N_{\rm cross}\le2.}
\]

This argument counts all distinct positive-time zeros of \(\Delta_{\rm cap}\), including tangencies; the strict-crossing count is bounded by the same number.

## 4. Certified proof of strict log-concavity

The two sign theorems required in Step 1 are established on their full domains.

### 4.1 Reverse-hazard gap

| Time interval | Certificate | Certified lower bound |
|---|---|---:|
| \(0<t\le10^{-4}\) | Analytic optical expansion | \(0.0743758968884562/t^3\) |
| \([10^{-4},0.0015]\) | 273 geometric rational panels | \(2.0817709796\times10^7\) |
| \([0.0015,0.025]\) | 108 adaptive rational panels | \(4083.7186872\) |
| \([0.025,0.070]\) | 180 equal rational panels | \(121.1386367\) |
| \([0.070,\infty)\) | Late scalar comparison | \(\mathcal D(0.035)>16.6704063459\) |

These certificates prove \(\Delta_{\rm rev}>0\) for every \(t>0\).

### 4.2 Final-curvature component

| Time interval | Certificate | Result |
|---|---|---:|
| \(0<t\le1/6400\) | All-order optical-origin bound | \(\mathcal R<-798.56\) |
| \([1/6400,49/30976]\) | Signed double-optical bridge | \(\mathcal R<-256.1658530\) |
| \([49/30976,1/256]\) | Mixed optical/contour bridge | \(\mathcal R<-445.3382252\) |
| \([1/256,0.07]\) | 1,210-panel direct curvature cover | \(\mathcal R\le-76.0391598430\ldots\) |
| \([0.07,0.114]\) | 440-panel T-shape cover | \(H_2>832.2891234580\), \(\Xi_T>1666.5669358263\) |
| \([0.114,t_\star)\) | 64-panel threshold-neighborhood inequality | \(A_T>27.44\), \(A_{\max}<56.61\), \(H_{2,\max}<2054.24\) |

For the T-shape interval, define
\[
A_T=-h_T',\qquad H_2=h_T'',\qquad
g_T=h_T-\alpha,\qquad \Xi_T=A_T^2-g_TH_2.
\]
The exact identities
\[
A_T'=-H_2,\qquad \Xi_T'=-A_TH_2-g_TH_3,
\qquad
g_T(t)=\int_t^{t_\star}A_T(s)\,ds
\]
give \(g_T>0\) and
\[
R_T=-\frac{\Xi_T}{g_T^2}<0.
\]
The analytic X-score theorem gives \(R_X<0\) on the same interval. The threshold-neighborhood certificate closes the final interval up to \(t_\star\).

### 4.3 Independent alternative certificate

The interval \([0.07,0.114]\) also has a separate tail-average quadratic proof. It uses 440 rational panels and exact rational minimization:
\[
\min_j\min_{\delta\in I_{\delta,j}}P_j(\delta)
=0.7883126986454061\ldots>0.
\]
All 440 panels pass; 32 direct-cumulant midpoint checks confirm the identity independently. This is an alternative certificate for the T-shape interval and is retained as an independent reproducibility check.

## 5. Literature positioning

The paper should distinguish the present crossing theorem from adjacent established results.

| Reference | Reusable result or method | Relation to this theorem |
|---|---|---|
| Keilson (1971), DOI [10.1017/S0021900200035403](https://doi.org/10.1017/S0021900200035403) | Log-concavity/log-convexity and unimodality of selected passage-time densities | Classical diffusion shape-property context |
| Grebenkov (2020), DOI [10.1088/1742-5468/abb6e4](https://doi.org/10.1088/1742-5468/abb6e4) | Joint boundary local times and first-passage problems with multiple Robin targets | Probabilistic context for partially reactive boundaries |
| Bressloff (2023), DOI [10.1137/23M1545835](https://doi.org/10.1137/23M1545835) | Renewal equations and transfer matrices for multilayer single-particle diffusion | Reusable multilayer spectral/transfer framework |
| Saumard & Wellner (2014), DOI [10.1214/14-SS107](https://doi.org/10.1214/14-SS107) | Preservation of log-concavity under convolution, products and marginalization | General shape-theoretic background |
| Yu (2009), DOI [10.1239/jap/1238592127](https://doi.org/10.1239/jap/1238592127) | Relative log-concavity and hazard/reversed-hazard ordering | Stochastic-order context |
| El Barmi (2022), DOI [10.1007/s10463-022-00823-9](https://doi.org/10.1007/s10463-022-00823-9) | Monotone ratios of cumulative-incidence functions in discrete/grouped competing-risk models | Adjacent ratio-comparison problem |

The contribution is the certified strict log-concavity of the exact derivative-response ratio and the resulting two-crossing bound for the physical cumulative-capture difference in the specified multilayer Fick–Robin benchmark.

## 6. Manuscript structure

1. **Introduction:** finite-time capture ordering, the two-crossing question and the strict response-ratio shape theorem.
2. **Three-layer Fick–Robin model:** PDE, interface conditions, Robin walls, capture responses and benchmark.
3. **First-mode transformation:** normalized responses, \(G_L,G_R\), \(\gamma\), \(J\), and the exact convolution/spectral factorization.
4. **Derivative-response ratio:** derive \(r=G_R'/G_L'\), identify \(t_\star\), and state the strict log-concavity theorem.
5. **Full-domain curvature proof:** reverse-hazard gap and final-curvature component.
6. **At-most-two-crossings theorem:** superlevel-set geometry, \(H'\), \(J\), and the two Rolle steps.
7. **Conclusion:** physical meaning of the crossing bound and the certified benchmark.

### Appendices and supplementary artifacts

- **Appendix A:** spectral roots, residues, product identities and exact benchmark parameters.
- **Appendix B:** optical transfer expansion, reflected paths, alias/tail bounds and moment support.
- **Appendix C:** interval arithmetic, rational panel partitions, acceptance inequalities and weakest margins.
- **Appendix D:** runtime environment, exact source/input/output hashes, replay instructions and provenance.
- The tail-average quadratic certificate is an independent alternative proof and belongs in the computational appendix.

## 7. Fixed paper acceptance criteria

The manuscript is ready for submission-level review when:

1. \(A_L,A_R,F_L,F_R,G_L,G_R,\gamma,J\) are defined with one normalization convention.
2. The exact identity \(J=(\partial_t+\lambda_1)\Delta_{\rm cap}\) and the derivative-response factorization are shown algebraically.
3. \(G_L'>0\), \(r(0+)=0\), \(r(t_\star)=0\), and \(r<0\) for \(t>t_\star\) are established.
4. The two sign theorems \(\Delta_{\rm rev}>0\) and \(\mathcal R<0\) cover their full stated domains.
5. The two Rolle steps count distinct zeros consistently and include the initial zero \(\Delta_{\rm cap}(0)=0\).
6. Every numerical inequality points to an archived native output and provenance record.
7. The literature comparison distinguishes passage-density log-concavity, cumulative-incidence ratio ordering, and the present derivative-response curvature theorem.

The existing full-domain certificate, panel ledgers and provenance remain the authoritative numerical record. No spectral roots or residues are to be recomputed for manuscript assembly.


## 8. Literature audit and precise novelty boundary (2026-12-05)

The following source-level comparison was checked against the papers' abstracts and publication records.

| Source | What it establishes | What is reused here | Exact distinction from the present result |
|---|---|---|---|
| Keilson (1971), *Log-concavity and log-convexity in passage time densities of diffusion and birth-death processes*, Journal of Applied Probability 8, 391–398, DOI 10.2307/3211909 | Shape properties of passage-time densities for diffusion and birth-death processes | Classical diffusion shape-property context | The present object is a ratio of transformed cumulative boundary-capture responses; the theorem is strict log-concavity of that ratio and a zero-count bound for the physical capture difference. |
| Grebenkov (2020), *Joint distribution of multiple boundary local times and related first-passage time problems with multiple targets*, Journal of Statistical Mechanics 2020, 103205, DOI 10.1088/1742-5468/abbb6e4 | Joint boundary-local-time statistics and related first-passage problems for multiple targets | Probabilistic interpretation of partially reactive boundaries | It does not provide the derivative-response ratio curvature theorem or the two-crossing result. |
| Bressloff (2023), *Renewal Equations for Single-Particle Diffusion in Multilayered Media*, SIAM Journal on Applied Mathematics 83(4), 1518–1545, DOI 10.1137/23M1545835 | Renewal formulation and transfer-matrix solution for multilayer diffusion with semipermeable interfaces | Multilayer renewal/transfer-matrix methods as methodological context | The boundary model and target are different; the present paper studies equal Robin-reactive exterior walls and the temporal ordering of cumulative captures. |
| Saumard & Wellner (2014), *Log-Concavity and Strong Log-Concavity: A Review*, Statistics Surveys 8, 45–114, DOI 10.1214/14-SS107 | General preservation and structural properties of log-concavity, including convolution | General shape-theoretic context | The proof here establishes strict log-concavity for a specific nonlinear combination of CDFs and reverse hazards; it is not a direct application of convolution-preservation alone. |
| El Barmi (2022), *On comparing competing risks using the ratio of their cumulative incidence functions*, Annals of the Institute of Statistical Mathematics 74, 1067–1083, DOI 10.1007/s10463-022-00823-9 | Monotone-ratio constraints for discrete or grouped cumulative-incidence functions | Adjacent cumulative-incidence ratio-comparison literature | The present theorem concerns continuous-time diffusion, a transformed derivative-response ratio, strict log-concavity, and a two-zero theorem for the untransformed physical capture difference. |

The source checks support a focused positioning: the paper's contribution is not a new general theorem about log-concave passage-time densities, boundary local times, or multilayer transfer matrices. It is the exact response transformation plus the certified strict curvature of its derivative-response ratio, which transfers to a sharp finite crossing bound for the physical cumulative-capture difference.

The earlier Yu (2009) entry is retained as a candidate reference only. Its exact title, bibliographic record, and relevance to the particular reverse-hazard comparison have not yet been source-verified; do not cite it in the submission draft until that check is complete.

## 9. Final manuscript assembly plan

Use the following theorem order to keep the paper's logical dependency transparent:

1. **Model and benchmark definition.** State the PDE, interface continuity, equal Robin reactivities, midpoint release, layer widths, diffusivities and equal-resistance identity.
2. **Exact response transform.** Derive the normalized responses and first-mode differential transform; establish G_L'>0.
3. **Exact ratio representation.** Derive the tilted-CDF convolution identity for r=G_R'/G_L', including all positive prefactors and the threshold t_star.
4. **Curvature decomposition.** Prove the identity (log r)''=-Delta_rev+R, with definitions fixed once.
5. **Full-domain sign theorem.** Present the analytic optical-origin and bridge estimates, then the rational interval covers, then the threshold-neighborhood argument. The 440-panel tail-average calculation is an independent alternative certificate for [0.07,0.114], not a new domain extension.
6. **Crossing theorem.** State the strict-log-concavity superlevel lemma and prove the two Rolle transfers with the initial zero included at each stage.
7. **Physical interpretation.** Translate the theorem into the statement that the two cumulative wall-capture responses can exchange order at most twice for the specified benchmark.

The main text should contain the exact identities, the sign logic, the six-interval coverage table and the final zero-count theorem. Move per-panel CSVs, raw interval strings, chunk logs, moment quadrature details, hardware/runtime fingerprints and SHA-256 manifests to a reproducibility supplement. Keep the independent tail-average route in that supplement as a second verification path. Do not add a parameter-family theorem: the certified result currently concerns the fixed kappa=4, equal-resistance benchmark specified in Section 1.

## 10. Submission gate

The mathematical interval certificates and first-mode/Rolle reduction are complete for the fixed benchmark. The corrected threshold is \(0.10462124<t_\star<0.10462125\); the full reverse-hazard gap and full curvature-component certificates close the strict-log-concavity theorem, and two Rolle applications give the physical at-most-two-zeros result. The manuscript and supplement are present under \`manuscript/\`, and their exact-source LaTeX build has passed. The all-index comparison \(R_i\le L_i\) remains an optional stronger condition for a positive-probability interpretation of the second convolution factor; the current proof uses that factor as a normalized convolution kernel, so this comparison is not a dependency of the theorem.


## 11. Source-level benchmark audit

The repository source tree contains more than one three-layer benchmark. The paper's fixed \(\kappa=4\) benchmark must use the exact parameter tuple
\[
(w_1,w_2,w_3)=\left(\frac{25}{66},\frac4{33},\frac12\right),
\qquad
(D_1,D_2,D_3)=\left(25,\frac14,1\right),
\qquad \kappa=4.
\]
The exact transfer-matrix implementation in research/robin_spectral_base.py uses this tuple and constructs the characteristic functions
\[
\mathcal F(k)=p(k)+4y(k),\qquad
\mathcal R(k)=\cos(k/2)+4\sin(k/2)/k.
\]
It computes the global and right-half spectra, then constructs the shifted spectral rates and residue arrays used by the tilted-CDF reduction.

The file research/spectral.py is a different benchmark: it sets \(\kappa=6.5\), widths \((0.0868,0.4132,0.5)\), and diffusivities \((0.04,1.1,1)\). It belongs to the separate late-triple project and must not be used to populate the present paper's benchmark table, roots, residues, or numerical parameters.

The frozen \(\kappa=4\) theorem input and output independently record the intended benchmark and the strict-log-concavity result. The model-source audit therefore fixes robin_spectral_base.py as the source-level benchmark implementation and explicitly excludes spectral.py from this manuscript's computational provenance.

The source audit confirms that \`robin_spectral_base.py\` implements the fixed benchmark and the finite global/right-half root and residue construction. Its floating-point scan is diagnostic, not an interval root certificate. The current manuscript assigns a probability-law representation only to \(X_c\), whose product factors are justified by the min--max ordering \(\lambda_{i+1}\le R_i\). The second factor is written as a normalized convolution kernel \(\nu_c\) in \(F_T=F_X*\nu_c\). The stronger all-index inequality \(R_i\le L_i\) remains open for a positive-probability or positive-Lévy interpretation of \(\nu_c\); it is not used by the current CDF-moment proof. The archived high-mode ordering \`R_33 < L_21 < L_22 < R_34\` remains relevant to the shape of the spectral overlap count, but it does not affect the current theorem d## 12. Spectral-order status for the current proof

Let
\[
\eta_i=\lambda_{i+1}-c,\qquad
\rho_i=R_i-c,\qquad
\sigma_i=L_i-c,\qquad c=\lambda_2.
\]
The product for \(K\) is
\[
\widehat f_X(s)=\prod_{i\ge2}\frac{1+s/\rho_i}{1+s/\eta_i}.
\]
The min--max inequality \(\lambda_{i+1}\le R_i\) follows by extending the first left-half Robin--Dirichlet eigenfunction and the first \(i\) right-half Robin--Dirichlet eigenfunctions by zero across the midpoint. Since \(L_1<R_1\le R_i\), the resulting \((i+1)\)-dimensional trial subspace has Rayleigh quotients at most \(R_i\). Thus \(0<\eta_i\le\rho_i\), and
\[
\frac{1+s/\rho_i}{1+s/\eta_i}
=\frac{\eta_i}{\rho_i}
+\left(1-\frac{\eta_i}{\rho_i}\right)\frac{\eta_i}{s+\eta_i}.
\]
Every factor is a zero-inflated exponential Laplace transform. This is the probability-law representation used for \(X_c\) and for the DRHR convolution-closure step.

The second product is
\[
\widehat\nu(s)=\prod_{i\ge2}\frac{1+s/L_i}{1+s/R_i}.
\]
The additional comparison \(R_i\le L_i\) would give a zero-inflated exponential representation for its normalized tilt. The current manuscript does not invoke that representation: it defines the normalized convolution kernel \(\nu_c\) by \(\widehat{\nu_c}(s)=\widehat\nu(s-c)/M_Z\) and uses \(F_T=F_X*\nu_c\). The corrected CDF-contour interval certificates evaluate \(F_T\) directly. Accordingly, the all-index \(R_i\le L_i\) comparison remains a separate spectral-shape question and is not a dependency of the strict-log-concavity or crossing-count theorem.

The archived high-mode ordering
\[
\sqrt{R_{33}}<\sqrt{L_{21}}<\sqrt{L_{22}}<\sqrt{R_{34}}
\]
shows that the overlap-count profile need not be bell-shaped. No bell-shape property of that profile is used in the current proof.
