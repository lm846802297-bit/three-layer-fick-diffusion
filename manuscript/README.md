# Manuscript package

## Paper identity

Cumulative-Capture Reversals in Diffusive Transport: Shape Constraints, Spectral Cancellation, and a Three-Layer Application.

The paper is organized as motivation, general mathematical-physical framework, three-layer Fick--Robin application, and transfer to other transport models. Section 2 states the filtered-response zero-count criterion as a proposition and develops the general spectral-cancellation theorem before Section 3 introduces the three-layer realization. The Discussion closes with model-transfer criteria.

### Narrative sequence
1. **Motivation and research need:** finite-time capture competition and the zero structure of cumulative outputs.
2. **Method:** filtered-response geometry, strict log-concavity and Rolle reduction; then the general spectral-cancellation theorem.
3. **Application:** the three-layer Fick--Robin realization, its exact and parameter-uniform results, multiple-crossing constructions, and two-layer comparison.
4. **Transfer:** physical observables and analytical criteria for extending the framework to other transport operators.

The abstract, Introduction, and Discussion explicitly foreground five mathematical contributions: (i) strict-log-concavity/Rolle zero counting for the physical cumulative observable; (ii) the exact-one benchmark and six-dimensional at-most-two theorem with static-balance transition; (iii) certified finite and arbitrarily late multiple-crossing constructions; (iv) a general rank-and-spectral-gap cancellation theorem; and (v) the two-layer obstruction establishing the three-layer minimum in the stated class.

This JPA manuscript integrates:
1. exactly one simple crossing at the equal-resistance central benchmark;
2. the six-dimensional Q1 at-most-two-zero theorem, including tangencies;
3. the static-resistance one--two crossing transition and logarithmic late-root escape;
4. a finite-time three-crossing benchmark;
5. an early crossing plus two arbitrarily late reversals;
6. three reversals all occurring after any prescribed cutoff;
7. the general spectral-cancellation theorem and the two-layer obstruction;
8. Robin local-time sensitivity, root-motion, principal-eigenvalue, and Duhamel interface/diffusivity identities.

The Discussion includes a physical interpretation and finite-time design subsection for two-sided reactive layered slabs and porous catalytic layers. It defines finite-time allocation fractions and total capture yield, gives the identities C'=j_L+j_R and Delta_cap'=j_L-j_R, converts the certified crossing time to physical units, and cites Tran, Meldon, and Sontag (2021) as related bilayer membrane transient-diffusion context. The submitted Journal of Statistical Physics manuscript remains independent and unchanged.

## Relationship between the main article and Supplementary Material

The main article is the self-contained scientific narrative: motivation, general mathematical framework, statement of the principal propositions and theorems, the three-layer application, physical interpretation, and transfer criteria. It contains the arguments needed to understand the logical structure and significance of every main result.

The Supplementary Material is the proof-and-certification companion. It expands technical derivations, supplies the interval and spectral certificates, records parameter-sensitivity identities, and preserves the provenance of the numerical constructions. It is not a second paper and does not introduce a separate research narrative.

The Supplementary Material uses S-section numbering and begins with a roadmap:
- S1--S2: half-interval spectra, Green function, resolvent/Wronskian normalization, exact response factorization.
- S3--S7: curvature identities, reverse-hazard estimates, exact-one refinement, and interval-arithmetic foundations.
- S8: six-dimensional Q1 robustness certificate.
- S9--S11: finite-three, late-pair, and late-triple certificates.
- S12: full proof of the general spectral-cancellation theorem (main Theorem 2.2).
- S13: two-layer obstruction and three-layer minimum (main Theorem 12.1).
- S14--S17: physical/auxiliary zero distinction, parameter sensitivity, static-tie geometry, and spectral sensitivities.
- S18: integrated provenance ledger.

The main article now points directly to the relevant S-sections instead of using generic references to the Supplementary Material. Because the main article and Supplementary Material are separate LaTeX documents, these are explicit S-section numbers rather than cross-document `\\ref` commands; this prevents unresolved `??` references in the main PDF.

## Submission files

- robin_capture_crossings.tex: integrated main manuscript.
- robin_capture_crossings_supplement.tex: integrated Supplementary Material, including parameter sensitivity and provenance.
- robin_capture_crossings.bib: bibliography.
- ../research/UNIFIED_CAPTURE_REVERSAL_THEORY_MAP_2026-12-08.md: authoritative theorem/evidence map.
- ../research/UNIFIED_CAPTURE_REVERSAL_PROVENANCE_2026-12-08.json: source and output provenance ledger.
- ../research/UNIFIED_CAPTURE_REVERSAL_MATH_AUDIT_2026-12-08.md: targeted proof-consistency audit.
- ../research/UNIFIED_CAPTURE_REVERSAL_EXTERNAL_REVIEW_CHECKLIST_2026-12-08.md: theorem-by-theorem independent review checklist.

## Build

From this directory:

    latexmk -pdf -interaction=nonstopmode -halt-on-error robin_capture_crossings.tex
    latexmk -pdf -interaction=nonstopmode -halt-on-error robin_capture_crossings_supplement.tex

The GitHub Actions workflow builds both PDFs on manuscript-branch pushes and when a pull request is opened or reopened against main or the submission branch. Pushes provide the per-commit validation for subsequent PR updates, avoiding duplicate synchronize builds. Latest successful build: Actions #241 (run ID 48023422011), source 7e470f2259f5a46627da167d74c5f77a88eca451; main PDF 20 pages, Supplementary Material 29 pages. Artifact SHA-256 7dd3d1da50738add551fe7477aedfb21ac9664ada87da37cbcedf8b892641fad. Both PDFs were downloaded, text-extracted, and visually inspected; all 14 main-to-supplement links resolve and S1-S18 numbering is complete. Full build metadata is recorded in research/UNIFIED_CAPTURE_REVERSAL_PROVENANCE_2026-12-08.json.

## Provenance policy

Previously certified Q1 and exact-one results are reused without recomputing spectral roots or interval panels. Late-pair and late-triple source/helper/output hashes are recorded. The finite-triple proof note, four executable source files, input specification, local replay outputs, and runtime environment are archived. Historical runtime details absent from old outputs are explicitly marked as missing rather than reconstructed by inference.

## Review status

- LaTeX builds for the main manuscript and Supplementary Material: passed in GitHub Actions run 48011619432 (17-page main, 28-page Supplementary Material).
- PDF visual inspection and text extraction: passed; main-manuscript pages 15-17 and Supplementary Material pages 18-21 and 27 were inspected. The new finite-time yield/allocation section and the expanded spectral-cancellation and two-layer proofs are legible.
- Main-manuscript citation keys: all 11 resolve in the bibliography; no duplicate bibliography keys.
- General spectral-cancellation theorem: C1 coefficient-map rank, local Lipschitz eigenvalue dependence, uniform gaps through the first uncancelled mode, and polynomial spectral-tail bounds are explicit; necessity, sufficiency, and the P_m upper bound are proved in the Supplementary Material.
- Two-layer obstruction: the characteristic derivative, scaled transfer matrices, modal coefficient mixed-derivative estimate, and uniform tail comparison are included in the Supplementary Material.
- Static label/reference/environment/brace checks: passed.
- Local compilation was not run because the ChatGPT container could not retrieve the GitHub source; the successful GitHub Actions build is the current build record.
- Remaining submission work: obtain independent review of the integrated proof chain. Historical runtime details for the older late-pair and late-triple runs remain absent; the finite-three replay has a complete current environment record.

PR #12 remains a Draft. PR #9 and PR #10 are preserved.


## Frozen JPA submission package
The final main manuscript and Supplementary Material PDFs are frozen together. The exact source SHAs, build ID, PDF SHA-256 hashes, page counts, and acceptance checks are recorded in [JPA_SUBMISSION_PACKAGE_FREEZE_2026-12-08.md](../research/JPA_SUBMISSION_PACKAGE_FREEZE_2026-12-08.md). The final package contains a 20-page main manuscript and a 29-page Supplementary Material PDF; all 14 cross-document links resolve to their S-section destinations.
