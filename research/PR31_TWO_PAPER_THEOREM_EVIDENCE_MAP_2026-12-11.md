# PR #31: two-paper research split and theorem–proof–evidence inventory

**Snapshot:** 2026-12-11  
**Source:** PR #31, merged as 3e7a3ba580645797474641a18ec8538937e05cd8  
**Current manuscript baseline:** main at b21812409ed047e791a2bf2263154af58836f6b4  
**Scope:** research organization only. This document does not edit the frozen manuscript, supplementary material, bibliography, numerical inputs, or submission PDFs.

## Executive decision

PR #31 should be developed as **two papers**, because it contains two different scientific questions and two different levels of generality.

1. **Paper I — the general structural theorem:** how two conditional Robin capture-time laws share a common random delay, even when the left and right conditional spectra cross.
2. **Paper II — residual spectral variation and benchmark crossing:** how spectral interlacing controls the residual signed measure, and how a benchmark-specific infinite sequence of zero-inflated exponential factors preserves exactly one physical capture-order reversal.

The split is mathematical, not merely editorial. Paper I establishes the common-kernel representation and its order-two variation-diminishing consequence. Paper II studies the finer sign geometry of the residual laws and proves a benchmark-specific one-crossing theorem by a factorwise induction. The second paper uses the first paper's factorization as its starting structure.

The 113 files are retained in the repository. They are not all equal-status evidence: some contain theorem proofs, some are rigorous certificates, and some are finite-truncation diagnostics or counterexamples that delimit the available proof methods.

---

# Part A. Paper I

## A1. Proposed identity

**Working title:** Spectral-Minimum Common Kernels for Two-Sided Robin Diffusion

**Central question:** Can the two conditional capture-time distributions of a one-dimensional diffusion be represented as a common random delay plus two different residual delays, without requiring a global ordering of the left and right conditional spectra?

**Recommended scope:** regular one-dimensional diffusion in natural scale, positive bounded speed density, an interior source, and two positive Robin capture rates. Include piecewise-constant Fick media through the resistance-coordinate transformation.

## A2. Theorem inventory

### Theorem I.1 — common spectral-minimum factorization

Let λ_n be the full Robin–Robin spectrum and ℓ_n,r_n the left Robin–Dirichlet and right Dirichlet–Robin spectra. The min–max comparison gives

\[
\lambda_n\leq \ell_n,\qquad \lambda_n\leq r_n.
\]

Set

\[
\mu_n=\min\{\ell_n,r_n\}.
\]

The two conditional capture-time transforms factor as

\[
\mathbb E(e^{-pT_L}\mid L)
=\prod_{n\geq1}\frac{1+p/r_n}{1+p/\lambda_n},
\qquad
\mathbb E(e^{-pT_R}\mid R)
=\prod_{n\geq1}\frac{1+p/\ell_n}{1+p/\lambda_n}.
\]

For each mode, the factors can be split at μ_n into three zero-inflated exponential laws. Under the Sturm–Liouville eigenvalue growth λ_n,ℓ_n,r_n asymptotic to n², the associated independent delay sums converge almost surely and yield

\[
T_L\overset d=Z+H_L,\qquad
T_R\overset d=Z+H_R.
\]

**Proof route:** canonical-product representations of the endpoint resolvents; min–max comparison by zero extension of a Robin–Dirichlet eigenfunction; exact Laplace-factor decomposition; summability of the mean delays.

**Evidence status:** analytic proof recorded in the common-kernel note, Sections 1–2. The numerical package is a benchmark cross-check, not the proof of the factorization.

### Theorem I.2 — common CDF kernel is log-concave and TP2

Let K(t)=Pr(Z≤t). Each modal common-delay factor has a log-concave CDF. Closure of log-concave CDFs under convolution and passage to the almost-sure infinite-sum limit give

\[
K(t)\ \text{log-concave}.
\]

Consequently, the translation kernel

\[
\mathcal K(t,s)=K(t-s)
\]

is TP2.

For an interior source, Weyl asymptotics imply

\[
\frac{\lambda_n}{\mu_n}\longrightarrow
\left(
\frac{\max\{\mathcal L_L,\mathcal L_R\}}
{\mathcal L_L+\mathcal L_R}
\right)^2<1,
\]

so the common delay has no atom at zero.

**Proof route:** explicit one-mode CDF curvature; convolution closure; weak/pointwise limit of the CDFs; log-concavity-to-TP2 implication; optical-length Weyl asymptotics.

**Evidence status:** analytic theorem in the common-kernel note, Section 3.

### Theorem I.3 — order-two variation diminution

Write

\[
\sigma=P_R\rho_R-P_L\rho_L,
\]

where ρ_L,ρ_R are the residual delay laws. The physical cumulative-capture difference has the common-kernel representation

\[
\Delta(t)=A_R(t)-A_L(t)=(K*\sigma)(t).
\]

Since K(t-s) is TP2, if σ has at most one sign change, then Δ has at most one sign change.

**Scope:** this is an order-two theorem. It is not a two-sign-change input theorem and does not provide a TP3 result.

**Evidence status:** analytic consequence in the common-kernel note, Section 4.

### Theorem I.4 — transfer to Fick diffusion

For

\[
\partial_t p=\partial_x(D(x)p_x),
\]

the resistance coordinate

\[
\xi(x)=\int_0^x\frac{du}{D(u)}
\]

transforms the equation to natural scale with speed density m(ξ)=D(x(ξ)). The Robin boundary parameters retain their form. Thus the common-kernel theorem applies to positive piecewise-constant Fick media, including asymmetric layered media.

**Evidence status:** analytic coordinate transformation in Section 5 of the common-kernel note.

## A3. Paper I proof and evidence map

| Claim | Primary proof/evidence | Status | Paper treatment |
|---|---|---|---|
| Canonical products for conditional capture-time transforms | COMMON_TP2_KERNEL_ASYMMETRIC_ROBIN_2026-12-08.md, Sec. 1 | Analytic derivation recorded | Main text |
| λ_n≤ℓ_n,r_n | Same note, Sec. 2; min–max zero-extension argument | Analytic proof | Main text |
| Spectral-minimum decomposition | Same note, Sec. 2 | Analytic proof | Main theorem |
| Almost-sure convergence of common and residual delays | Same note, Sec. 2; sum 1/λ_n finite | Analytic proof | Main text |
| Log-concavity of common CDF | Same note, Sec. 3 | Analytic proof | Main theorem |
| TP2 and one-sign-change variation diminution | Same note, Sec. 4 | Analytic theorem | Main theorem |
| Fick-to-natural-scale transformation | Same note, Sec. 5 | Exact coordinate calculation | Main text |
| Three-layer spectrum and optical lengths | research/common-kernel/ | Transfer-matrix computation plus independent P1 FEM refinement | Application/example; label FEM as convergence cross-check |
| General TP3 | research/common-kernel-tp3-diagnostic/ | Not proved; finite-N determinant diagnostic only | Limitations/brief outlook only |
| Common-delay density TP2/PF2 | research/common-kernel-density-shape/ | Not established; finite-mode curvature diagnostic only | Do not state as theorem |

## A4. Recommended Paper I structure

1. Physical question and conditional capture-time laws.
2. Endpoint resolvents and the three Sturm–Liouville spectra.
3. Spectral-minimum construction.
4. Common random-delay decomposition.
5. Log-concavity of the common CDF and TP2.
6. Variation-diminishing theorem.
7. Resistance-coordinate application to asymmetric Fick media.
8. Three-layer numerical illustration and convergence check.
9. Discussion: what TP2 controls and what higher-order variation would require.

**Keep out of Paper I's main theorem chain:** the benchmark-specific tilted Lévy analysis, the 100-mode Sturm–Prüfer certificate, the T1/T2 factor induction, and the current manuscript's first-mode strict-log-concavity proof. These belong to Paper II or to the existing three-layer manuscript.

---

# Part B. Paper II

## B1. Proposed identity

**Working title:** Residual Spectral Variation and Infinite-Factor Single-Crossing Theorems for Robin Diffusion

**Central question:** Once the common delay has been factored out, how does the relative ordering of the two conditional spectra control the sign variation of the residual laws, and when can the common delay be shown to preserve a single physical crossing?

**Recommended scope:** two levels must be kept distinct:

- general spectral-variation theorems for the residual Lévy densities and Laplace-transform ratio;
- the fully certified one-crossing theorem for the specified asymmetric three-layer Robin benchmark.

Do not promote the benchmark proof to a general arbitrary-m theorem.

## B2. Theorem inventory

### Theorem II.1 — spectral crossing controls residual Lévy-density variation

Define

\[
\mu_n=\min\{\ell_n,r_n\},\qquad
\nu_n=\max\{\ell_n,r_n\},
\]

and the oriented spectral-interval measure

\[
\eta(dx)=\sum_{n\geq1}
\operatorname{sgn}(\ell_n-r_n)
\mathbf 1_{(\mu_n,\nu_n)}(x)\,dx.
\]

If the sequence (ℓ_n−r_n) has m sign changes, the monotonicity of both conditional spectra implies separation of intervals at every orientation switch. Hence

\[
S^-(\eta)\leq m.
\]

Using

\[
\pi_R(t)-\pi_L(t)
=\int_0^\infty e^{-xt}\eta(dx),
\]

and the variation-diminishing property of the Laplace kernel gives

\[
\boxed{
S^-(\pi_R-\pi_L)
\leq S^-((\ell_n-r_n))=m.
}
\]

**Status:** analytic theorem recorded in the residual-measure note, Sections 2–3.

### Theorem II.2 — transform-space oscillation bound

For

\[
Q(p)=\frac{\widehat\rho_R(p)}{\widehat\rho_L(p)},
\]

the logarithmic derivative has the representation

\[
\frac{d}{dp}\log Q(p)
=-\int_0^\infty\frac{\eta(dx)}{(p+x)^2}.
\]

The generalized Cauchy kernel is strictly totally positive. Therefore

\[
S^-\!\left(\frac{d}{dp}\log Q\right)\leq m.
\]

Consequently Q has at most m+1 monotonicity intervals, and every positive level equation Q(p)=c has at most m+1 distinct positive solutions.

**Status:** analytic transform-space theorem. It bounds positive real zeros of the transform ratio; it is not a time-domain sign-variation theorem for σ.

### Theorem II.3 — benchmark residual signed-measure bound

For the three-layer benchmark, the global conditional spectral ordering is

\[
\ell_1<r_1,\qquad r_n<\ell_n\quad(n\geq2).
\]

After exponential tilting of the right residual law, its Lévy density is k(t)/t, where

\[
k(t)=\sum_{n\geq2}
\left[
e^{-(r_n-\ell_1)t}
-e^{-(\ell_n-\ell_1)t}
\right].
\]

The proof establishes

\[
k'(t)<0\qquad(t>0).
\]

Thus the tilted right residual law is self-decomposable and has a unimodal density. Comparing it with the tilted single-exponential left residual component gives

\[
\boxed{S^-(\sigma)\leq2.}
\]

**Proof route:** differentiated Weyl counting-function estimate for short times; 100-mode outward interval enclosure on the compact interval; logarithmic-mean threshold ordering for the infinite tail; interval Prüfer/Sturm mode indexing for the low-mode spectral order; self-decomposability and unimodality.

**Status:** benchmark-specific analytic theorem with computational certificates. The general m-dependent time-domain bound remains open.

### Lemma II.4 — residual CDF difference has at most one sign change

For equal branch probabilities in the benchmark, define

\[
G(t)=F_L(t)-F_R(t).
\]

The residual signed-measure structure gives G' the pattern +,−,+, with G(0+)>0 and G(∞)=0. Therefore

\[
S^-(G)\leq1.
\]

This is the sharper input for the physical convolution problem.

**Status:** analytic lemma in the residual-measure note, Section 15.

### Theorem II.5 — infinite spectral-factor induction preserves one crossing

The common delay is a sum of independent Bernoulli–exponential delays. Its modal convolution factors are

\[
T_nf(t)=
\frac{\lambda_n}{\mu_n}f(t)
+\left(1-\frac{\lambda_n}{\mu_n}\right)
\lambda_n\int_0^t e^{-\lambda_n(t-s)}f(s)\,ds.
\]

The first factor T_1G has exactly one positive-to-negative crossing. Its proof uses two certified residual-CDF signs and an interval-certified infinite-tail bound.

For the second factor, the global logarithmic-decay estimate is

\[
-\frac{d}{dt}\log[-T_1G(t)]
<77.219839605580
<\mu_2=103.5096693904745\ldots.
\]

This forces every zero of T_2T_1G to be a strict downward crossing. The same decay-rate inequality propagates inductively through all higher factors. Passing to the infinite-spectrum limit and using the established short- and long-time endpoint signs yields

\[
\boxed{S^-(K' * G)=1.}
\]

Since the physical capture difference is Δ=−P(K'*G), the benchmark has exactly one negative-to-positive physical capture-order reversal.

**Status:** analytic benchmark theorem, supported by the first-factor, second-factor, and infinite-induction proof packages. The infinite-spectrum crossing count is proved; the crossing location of the common-kernel route remains a numerical estimate. The existing manuscript's interval crossing bracket remains the authoritative certified location.

## B3. Paper II proof and evidence map

| Claim | Primary evidence | Status | Paper treatment |
|---|---|---|---|
| Residual factors are infinitely divisible delay laws | Residual-measure note, Sec. 2 | Analytic derivation | Main text |
| Spectral sign changes control Lévy-density sign changes | Same note, Sec. 3 | Analytic theorem | Main text |
| Transform ratio has at most m+1 monotonicity intervals | Same note, Sec. 4 | Analytic theorem | Main text |
| General m-bound for S^-(σ) | Residual-measure note, Sections 7 and 12–13 | Open in general | Explicit open problem |
| Benchmark spectral ordering | research/sturm-prufer-index/ and counting-function proof, residual note Sec. 13 | Analytic high-mode proof plus interval low-mode indexing | Main proof |
| k'(t)<0 for all t>0 | Residual note Sec. 13; research/robin-kprime-compact/ | Analytic short/long regions plus compact interval certificate | Main proof |
| S^-(σ)≤2 | Residual note Sec. 13; research/robin-tilted-selfdecomp/ | Benchmark theorem | Main proof |
| First-factor one crossing | research/common-kernel-density-shape/first-factor-T1/ | Certified count/direction; location estimate only | Main proof plus numerical supplement |
| Second-factor one crossing | research/common-kernel-density-shape/second-factor-T2/ | Analytic theorem with interval bounds | Main proof |
| All finite factors and infinite limit | research/common-kernel-density-shape/INFINITE_SPECTRAL_FACTOR_INDUCTION_2026-12-09.md | Analytic induction and convergence proof | Main theorem |
| Common CDF TP3 | research/common-kernel-tp3-diagnostic/ | Finite-N negative minor only; no infinite-tail enclosure | Do not claim as theorem |
| Actual derivative-kernel TP2/RR2 | research/robin-derivative-kernel/ | Finite-N mixed minors only | Obstruction/diagnostic |
| Generic derivative-kernel TP2/RR2 | research/derivative-kernel-counterexamples/ | Exact finite-mixture counterexamples to broad generic claims | Short methodological obstruction |
| Residue coefficient sign pattern | research/residue-overlap/ | Exact finite-N algebra and numerical roots | Supplement/diagnostic, not infinite theorem |
| Common-delay density log-curvature | research/common-kernel-density-shape/ | Finite-mode diagnostic | Supplement/limitations only |
| Arbitrary one-crossing preservation by each factor | SPECIAL_SHAPE_SINGLE_FACTOR_OBSTRUCTION_2026-12-09.md | Exact counterexample; unrestricted claim false | Include to delimit the theorem's special hypotheses |

## B4. Recommended Paper II structure

1. Common-kernel factorization and residual delay laws (state the necessary result from Paper I, with a concise proof or a self-contained proposition).
2. Residual Lévy measures and oriented spectral intervals.
3. Transform-space oscillation theorem.
4. Why transform-space variation does not automatically imply time-domain variation.
5. Benchmark spectral interlacing and exponential tilting.
6. Global proof of k'(t)<0.
7. Residual signed-measure bound S^-(σ)≤2.
8. Residual CDF shape S^-(G)≤1.
9. First-factor and second-factor certificates.
10. Infinite spectral-factor induction.
11. Physical one-crossing theorem and comparison with the first-mode proof.
12. Limitations and higher-order variation problems.

---

# Part C. Evidence classification and 113-file disposition

## C1. Evidence classes

- **A — analytic proof:** a derivation or theorem in a proof note. It can enter the manuscript after normal mathematical peer review and notation consolidation.
- **B — rigorous numerical certificate:** interval arithmetic, mode indexing, outward bounds, explicit infinite-tail control, and provenance. It can support a quantitative lemma or theorem.
- **C — independent numerical cross-check:** convergence or an independent algorithm validates a calculation but is not itself a proof.
- **D — exploratory diagnostic or obstruction:** finite truncation, sampled values, or a counterexample to an overbroad method. It is useful for research direction and limitations, but must not be promoted to an infinite-spectrum theorem.

## C2. Folder-level disposition

| Package | Files | Assigned paper | Evidence class and disposition |
|---|---:|---|---|
| research/ top-level common-kernel and residual notes | 2 | I and II | A; principal theorem sources |
| research/common-kernel/ | 5 | I | C; transfer-matrix/P1 FEM cross-check and provenance; rerun the archived cleaned script before treating script/results as one immutable run |
| research/common-kernel-density-shape/ | 7 | II | D plus analytic counterexample note; finite density-shape diagnostic and special-input obstruction |
| research/common-kernel-density-shape/first-factor-T1/ | 26 | II | A+B+C; 3200-mode and compact 100-mode proof/certificate chain; crossing location remains numerical |
| research/common-kernel-density-shape/first-factor-T1/cdf-sign-certificate-100-mode/ | 19 | II | B; 100-mode interval spectrum, outward CDF recurrence, Chernoff tail, independent check and hashes |
| research/common-kernel-density-shape/second-factor-T2/ | 14 | II | A+B+C; global decay-rate bound, interval results and independent quadrature |
| research/common-kernel-tp3-diagnostic/ | 5 | I/II limitations | D; finite-N negative minor, no infinite-spectrum determinant tail proof |
| research/derivative-kernel-counterexamples/ | 5 | II limitations | D; exact counterexamples to generic derivative-kernel TP2/RR2 claims |
| research/residual-sign-variation/ | 5 | II | D; finite-mode FFT/transform diagnostics; analytical theorem is in the proof note |
| research/residue-overlap/ | 5 | II | D; exact finite-N residue algebra and numerical roots, no infinite-spectrum zero theorem |
| research/robin-derivative-kernel/ | 5 | II limitations | D; actual Robin finite-N mixed minors, no rigorous inverse-Laplace tail enclosure |
| research/robin-kprime-compact/ | 5 | II | B; 2000-cell compact interval enclosure, used with analytic endpoint and tail arguments |
| research/robin-tilted-selfdecomp/ | 5 | II | D as a standalone script diagnostic; its rigorous theorem is supported by the proof note's separate analytic/interval chain |
| research/sturm-prufer-index/ | 5 | II | B; interval Prüfer mode-index certificate for first 100 left/right roots |

Total: **113 files**.

## C3. Full file inventory

The following is the exact 113-file set introduced by PR #31, grouped by its archived directory. The assignment above applies to each file in its package.

### research — 2 files

- research/COMMON_TP2_KERNEL_ASYMMETRIC_ROBIN_2026-12-08.md
- research/RESIDUAL_MEASURE_SIGN_VARIATION_STAGE1_2026-12-08.md

### research/common-kernel-density-shape — 7 files

- research/common-kernel-density-shape/INFINITE_SPECTRAL_FACTOR_INDUCTION_2026-12-09.md
- research/common-kernel-density-shape/README.md
- research/common-kernel-density-shape/SHA256SUMS.txt
- research/common-kernel-density-shape/SPECIAL_SHAPE_SINGLE_FACTOR_OBSTRUCTION_2026-12-09.md
- research/common-kernel-density-shape/input.json
- research/common-kernel-density-shape/results.json
- research/common-kernel-density-shape/verify_common_density_shape.py

### research/common-kernel-density-shape/first-factor-T1 — 26 files

- research/common-kernel-density-shape/first-factor-T1/CERTIFICATE_FILE_INDEX.md
- research/common-kernel-density-shape/first-factor-T1/FIRST_FACTOR_T1_INTERVAL_CERTIFICATE_2026-12-09.md
- research/common-kernel-density-shape/first-factor-T1/ONE_CROSSING_REDUCTION_2026-12-09.md
- research/common-kernel-density-shape/first-factor-T1/README.md
- research/common-kernel-density-shape/first-factor-T1/cdf_coupling_bounds.json
- research/common-kernel-density-shape/first-factor-T1/cdf_grid_longdouble_output.txt
- research/common-kernel-density-shape/first-factor-T1/cdf_longdouble_3200.cpp
- research/common-kernel-density-shape/first-factor-T1/cdf_sign_certificate_3200.json
- research/common-kernel-density-shape/first-factor-T1/certify_first_factor_cdf_signs.py
- research/common-kernel-density-shape/first-factor-T1/compute_first_factor.py
- research/common-kernel-density-shape/first-factor-T1/compute_tail_mean.py
- research/common-kernel-density-shape/first-factor-T1/convergence.csv
- research/common-kernel-density-shape/first-factor-T1/convergence_qgrid.py
- research/common-kernel-density-shape/first-factor-T1/first_factor_numerics.py
- research/common-kernel-density-shape/first-factor-T1/input.json
- research/common-kernel-density-shape/first-factor-T1/interval_bounds_input.json
- research/common-kernel-density-shape/first-factor-T1/interval_bounds_results.json
- research/common-kernel-density-shape/first-factor-T1/make_compact_root_intervals.py
- research/common-kernel-density-shape/first-factor-T1/make_manifest.py
- research/common-kernel-density-shape/first-factor-T1/numerical_results_summary.json
- research/common-kernel-density-shape/first-factor-T1/run_metadata.json
- research/common-kernel-density-shape/first-factor-T1/spectrum_interval_config.json
- research/common-kernel-density-shape/first-factor-T1/spectrum_intervals_3200_summary.json
- research/common-kernel-density-shape/first-factor-T1/verify_first_factor_3200_spectrum.py
- research/common-kernel-density-shape/first-factor-T1/verify_grid_longdouble.cpp
- research/common-kernel-density-shape/first-factor-T1/verify_interval_bounds.py

### research/common-kernel-density-shape/first-factor-T1/cdf-sign-certificate-100-mode — 19 files

- research/common-kernel-density-shape/first-factor-T1/cdf-sign-certificate-100-mode/CERTIFIED_FIRST_FACTOR_ONE_CROSSING_2026-12-09.md
- research/common-kernel-density-shape/first-factor-T1/cdf-sign-certificate-100-mode/README.md
- research/common-kernel-density-shape/first-factor-T1/cdf-sign-certificate-100-mode/SHA256SUMS_ARCHIVE.txt
- research/common-kernel-density-shape/first-factor-T1/cdf-sign-certificate-100-mode/archive_manifest.py
- research/common-kernel-density-shape/first-factor-T1/cdf-sign-certificate-100-mode/cdf_100_interval_results.json
- research/common-kernel-density-shape/first-factor-T1/cdf-sign-certificate-100-mode/certify_modes.py
- research/common-kernel-density-shape/first-factor-T1/cdf-sign-certificate-100-mode/coefficients_provenance.json
- research/common-kernel-density-shape/first-factor-T1/cdf-sign-certificate-100-mode/final_bounds.py
- research/common-kernel-density-shape/first-factor-T1/cdf-sign-certificate-100-mode/grid_cdf_bounds.txt
- research/common-kernel-density-shape/first-factor-T1/cdf-sign-certificate-100-mode/independent_check.json
- research/common-kernel-density-shape/first-factor-T1/cdf-sign-certificate-100-mode/independent_check.py
- research/common-kernel-density-shape/first-factor-T1/cdf-sign-certificate-100-mode/make_coefficients.py
- research/common-kernel-density-shape/first-factor-T1/cdf-sign-certificate-100-mode/make_manifest.py
- research/common-kernel-density-shape/first-factor-T1/cdf-sign-certificate-100-mode/mode_input.json
- research/common-kernel-density-shape/first-factor-T1/cdf-sign-certificate-100-mode/mode_intervals_100_compact.csv
- research/common-kernel-density-shape/first-factor-T1/cdf-sign-certificate-100-mode/run_all.sh
- research/common-kernel-density-shape/first-factor-T1/cdf-sign-certificate-100-mode/run_metadata.json
- research/common-kernel-density-shape/first-factor-T1/cdf-sign-certificate-100-mode/runtime.txt
- research/common-kernel-density-shape/first-factor-T1/cdf-sign-certificate-100-mode/verify_grid_interval.cpp

### research/common-kernel-density-shape/second-factor-T2 — 14 files

- research/common-kernel-density-shape/second-factor-T2/README.md
- research/common-kernel-density-shape/second-factor-T2/certify_full_lambda_modes.py
- research/common-kernel-density-shape/second-factor-T2/check_T2_quadrature.py
- research/common-kernel-density-shape/second-factor-T2/decay_bound_input.json
- research/common-kernel-density-shape/second-factor-T2/decay_bound_results.json
- research/common-kernel-density-shape/second-factor-T2/diagnose_T2_convergence.py
- research/common-kernel-density-shape/second-factor-T2/full_robin_modes_check.json
- research/common-kernel-density-shape/second-factor-T2/independent_check.json
- research/common-kernel-density-shape/second-factor-T2/input.json
- research/common-kernel-density-shape/second-factor-T2/make_manifest.py
- research/common-kernel-density-shape/second-factor-T2/results.json
- research/common-kernel-density-shape/second-factor-T2/run_all.sh
- research/common-kernel-density-shape/second-factor-T2/run_metadata.json
- research/common-kernel-density-shape/second-factor-T2/verify_T2_decay_bound.py

### research/common-kernel-tp3-diagnostic — 5 files

- research/common-kernel-tp3-diagnostic/README.md
- research/common-kernel-tp3-diagnostic/SHA256SUMS.txt
- research/common-kernel-tp3-diagnostic/check_common_kernel_tp3.py
- research/common-kernel-tp3-diagnostic/input.json
- research/common-kernel-tp3-diagnostic/results.json

### research/common-kernel — 5 files

- research/common-kernel/README.md
- research/common-kernel/SHA256SUMS.txt
- research/common-kernel/input.json
- research/common-kernel/results.json
- research/common-kernel/verify_common_kernel_spectral_min.py

### research/derivative-kernel-counterexamples — 5 files

- research/derivative-kernel-counterexamples/README.md
- research/derivative-kernel-counterexamples/SHA256SUMS.txt
- research/derivative-kernel-counterexamples/input.json
- research/derivative-kernel-counterexamples/results.json
- research/derivative-kernel-counterexamples/verify_derivative_kernel_minors.py

### research/residual-sign-variation — 5 files

- research/residual-sign-variation/README.md
- research/residual-sign-variation/SHA256SUMS.txt
- research/residual-sign-variation/input.json
- research/residual-sign-variation/results.json
- research/residual-sign-variation/verify_residual_sign_variation.py

### research/residue-overlap — 5 files

- research/residue-overlap/README.md
- research/residue-overlap/SHA256SUMS.txt
- research/residue-overlap/input.json
- research/residue-overlap/residue_overlap.py
- research/residue-overlap/results.json

### research/robin-derivative-kernel — 5 files

- research/robin-derivative-kernel/README.md
- research/robin-derivative-kernel/SHA256SUMS.txt
- research/robin-derivative-kernel/convergence_minors_20_100.py
- research/robin-derivative-kernel/convergence_results.json
- research/robin-derivative-kernel/input.json

### research/robin-kprime-compact — 5 files

- research/robin-kprime-compact/README.md
- research/robin-kprime-compact/SHA256SUMS.txt
- research/robin-kprime-compact/compact_kprime_input.json
- research/robin-kprime-compact/compact_kprime_results.json
- research/robin-kprime-compact/interval_compact_kprime.py

### research/robin-tilted-selfdecomp — 5 files

- research/robin-tilted-selfdecomp/README.md
- research/robin-tilted-selfdecomp/SHA256SUMS.txt
- research/robin-tilted-selfdecomp/input.json
- research/robin-tilted-selfdecomp/results.json
- research/robin-tilted-selfdecomp/verify_tilted_levy_monotonicity.py

### research/sturm-prufer-index — 5 files

- research/sturm-prufer-index/README.md
- research/sturm-prufer-index/SHA256SUMS.txt
- research/sturm-prufer-index/input.json
- research/sturm-prufer-index/results.json
- research/sturm-prufer-index/verify_sturm_prufer_indices.py

---

# Part D. What must not be claimed

1. **TP2 is not TP3.** The common CDF kernel's TP2 property proves one-sign-change variation diminution. It does not establish two-sign-change variation diminution.
2. **The finite-N TP3 diagnostic is not an infinite-spectrum counterexample.** A uniform tail enclosure for the determinant is still absent.
3. **The general m-dependent time-domain bound is open.** The Lévy-density and transform-space bounds are proved; the arbitrary-m bound for the residual probability-law difference is not.
4. **The benchmark residual bound is not the physical crossing theorem by itself.** S^-(σ)≤2 does not by itself imply a two-crossing bound for K*σ.
5. **The infinite factor induction is benchmark-specific.** Its base-case decay-rate certificate and spectral ordering are tied to the stated three-layer Robin benchmark.
6. **The common-kernel crossing location is not an interval-certified output.** Use the existing manuscript's 112-mode certified crossing bracket for the reported physical crossing location.
7. **FEM refinement is a cross-check, not an interval certificate.** Do not label the FEM table as rigorous eigenvalue enclosures.
8. **Finite-mode residue and derivative-kernel plots are diagnostics.** Keep their truncation status explicit.

# Part E. Reproducibility and no-recomputation policy

Before drafting, preserve the existing evidence as immutable inputs:

- exact benchmark input files;
- source files and their SHA-256 fingerprints;
- native JSON/CSV/text outputs;
- runtime metadata and environment;
- SHA256SUMS or archive manifests;
- interval root brackets, endpoint signs, Prüfer zero counts, and tail bounds.

Do not rerun the 3200-mode or 100-mode certificates merely to reproduce already recorded values. First verify the committed manifest against the archived files. Recompute only if a hash mismatch, missing artifact, source change, or concrete mathematical inconsistency is found.

The research/common-kernel/README.md records one specific provenance caveat: its archived cleaned verification script and original exploratory results.json came from different script revisions. Re-run that small independent FEM cross-check before publishing its exact numerical table as a single source/result run. This does not affect the analytic common-kernel theorem.

# Part F. Publication boundary and next actions

## F1. Keep the current manuscript frozen

The existing three-layer Fick–Robin manuscript remains on main at its current submission baseline. Neither proposed paper should be merged into the manuscript source or alter its PDFs.

## F2. Paper I first drafting gate

- Consolidate the general natural-scale assumptions and endpoint resolvent conventions.
- Write complete proofs of Theorems I.1–I.3 in one notation system.
- Verify the Fick resistance-coordinate transformation and boundary normalization.
- Re-run only the small FEM cross-check after resolving its source/results provenance mismatch.
- Perform a focused novelty/literature review of spectral-minimum decompositions and log-concave-CDF/TP2 closure.

## F3. Paper II first drafting gate

- Freeze the benchmark parameter and spectral conventions.
- Consolidate the residual Lévy/transform-space proofs.
- Link every interval number to its input, source, output, environment, and SHA-256 manifest.
- Reconcile the 3200-mode and compact 100-mode first-factor certificates; state exactly which outputs certify signs and which only estimate the crossing location.
- Present the short-time, compact-interval, and long-time proof of k'<0 as one theorem.
- Present the T1/T2 base cases and the all-N induction as one continuous proof.
- Compare the common-kernel proof with the already submitted manuscript proof without changing the latter.

## F4. Immediate recommendation

Draft Paper I and Paper II as separate manuscripts from this evidence map. Paper I should be written first because it supplies the common structural language and the exact factorization used by Paper II. Paper II can then cite Paper I or include a compact self-contained statement of its common-kernel theorem.

The first formal deliverable should be a theorem–proof–evidence matrix for each paper, followed by a clean manuscript skeleton. No new large numerical computation is required to begin either draft.
