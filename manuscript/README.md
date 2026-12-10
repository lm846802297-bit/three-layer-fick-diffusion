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

The Discussion includes a physical interpretation and finite-time design subsection for two-sided reactive layered slabs and porous catalytic layers. It defines finite-time allocation fractions and total capture yield, gives the identities C'=j_L+j_R and Delta_cap'=j_L-j_R, converts the certified crossing time to physical units, and cites Tran, Meldon, and Sontag (2021) as related bilayer membrane transient-diffusion context. The same subsection now also contains the all-positive-time Pareto frontier for the fixed three-layer benchmark, together with complementary minimum-yield and minimum-left-share design rules and their operation-time thresholds. The submitted Journal of Statistical Physics manuscript remains independent and unchanged.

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
- S18: certified one-dimensional right-wall reactivity slice and one--two crossing transition.
- S19: numerical verification summary and certificate index.

The main article imports supplementary labels through `\externaldocument[S-]{robin_capture_crossings_supplement}`. Compile the Supplementary Material first so its `.aux` file exists, then compile the main article. The one-dimensional right-wall reactivity proof is included as S18; its exact input, six source programs, six native outputs, and provenance are archived under `research/`.

## Submission files

- robin_capture_crossings.tex: integrated main manuscript.
- robin_capture_crossings_supplement.tex: integrated Supplementary Material, including parameter sensitivity and provenance.
- robin_capture_crossings.bib: bibliography.
- ../research/ROBIN_PROOF_CLOSURE_LOCAL_BUILD_MANIFEST_2026-12-09.json: exact local TeX environment, source fingerprints, PDF hashes, and acceptance results.
- ../research/ROBIN_KAPPA_R_EXPLICIT_LOCAL_STABILITY_CERTIFICATE.md and ../research/ROBIN_KAPPA_R_EXPLICIT_SLICE_PROVENANCE.json: the one-dimensional slice proof and exact provenance.
- ../research/UNIFIED_CAPTURE_REVERSAL_THEORY_MAP_2026-12-08.md: authoritative theorem/evidence map.
- ../research/UNIFIED_CAPTURE_REVERSAL_PROVENANCE_2026-12-08.json: source and output provenance ledger.
- ../research/UNIFIED_CAPTURE_REVERSAL_MATH_AUDIT_2026-12-08.md: targeted proof-consistency audit.
- ../research/UNIFIED_CAPTURE_REVERSAL_EXTERNAL_REVIEW_CHECKLIST_2026-12-08.md: theorem-by-theorem independent review checklist.
- ../research/PR34_TARGETED_PROOF_REVIEW_2026-12-09.md: author-side audit of S10--S12 and the S18 zero-multiplicity proof.

## Build

From this directory:

    latexmk -pdf -interaction=nonstopmode -halt-on-error robin_capture_crossings_supplement.tex
    latexmk -pdf -bibtex -interaction=nonstopmode -halt-on-error robin_capture_crossings.tex

The exact GitHub source snapshot `7db0620b556d76577dcf9b38aa341c70c111f9d5` was restored and compiled locally. All three source Git blob hashes match the branch exactly. The main manuscript builds to 20 A4 pages (SHA-256 `d2e9226f37b8b2e8a0d14427e3fdc06c8675a16fc45dab325791a4098b80b7f7`); the Supplementary Material builds to 36 A4 pages (SHA-256 `10d50a65689968473dd085e42ebb853dbf4fccc24db7c68ebe90614d69b0f590`). Both logs have zero LaTeX errors and zero unresolved references/citations. The main log has no layout warnings; the Supplementary warnings are confined to the guide and earlier S-sections, with none in S5, the revised S18 multiplicity argument, or S19. The S5 derivation, S18 pages 32--36, and main pages 13--14 and 17 were visually inspected. Exact source/runtime/PDF fingerprints are recorded in `../research/ROBIN_PROOF_CLOSURE_LOCAL_BUILD_MANIFEST_2026-12-09.json`. The Stage 5-integrated source was rebuilt locally after the coupling-proof and endpoint corrections. The exact current-source build record is ../research/stage5-operation-time/MANUSCRIPT_INTEGRATION_BUILD.json; the earlier Central CI run is retained separately as a pre-correction build reference.


### Stage 5 integrated manuscript build (corrected exact source, 2026-12-10)

Current exact source commit: `04235295f47d149cd82b6cfdabf805775cc372e6` (main TeX Git blob `581f9c1ffe3492ce2e447e746a7acc8d403961f8`). The local source was verified byte-for-byte by matching its Git blob SHA-1 to the GitHub blob.

Local exact-source build:
- Debian GNU/Linux 13 (trixie); Linux 6.18.64; x86_64; AMD EPYC 9V74; five visible CPUs; 6,090,644 kB visible memory.
- latexmk 4.86; pdfTeX 1.40.26 (TeX Live 2025/dev); BibTeX 0.99d-x4.02.
- Main manuscript: 25 A4 pages; SHA-256 `5fbb3c1f5fd3da62113b00fd6630fac40bee6f40e218b17532947234806c386e`.
- Supplementary Material: 48 A4 pages; SHA-256 `27fc9841648e700a8c25e5a2a9dc42bfefeb2792fcc04ca0dd9a11e4d257ee1b`.
- Main TeX SHA-256: `fb5b3794a03b3576774902994ebd2db595f02284efa3341728819d330a0749cf`; supplement TeX SHA-256: `3e61c8c75a4dc75b39b533674f6fa37fbd597b65ca3d4017778efdc0a8729c49`; bibliography SHA-256: `ba15e53075af1e84f90e4427779ff774656c16271dba002a4081f19dfc7ce83e`.
- Main final log SHA-256: `e0477c8156782e8e7a1b43039348dcf603a1aeb4025d9aff8e8881615510a5b1`; supplementary final log SHA-256: `36e5f2d1e92dc0b8e073e0c978afa2e5518f9b9008b3ec53f00ec7f9bae4b11a`.
- Both PDFs have zero unresolved citations/references and zero unresolved text markers; all fonts are embedded.
- Main final log has zero layout warnings. Supplementary Material retains eight underfull/overfull box warnings and one existing hyperref bookmark warning.
- Main manuscript pages 20--25 were rendered and visually inspected. The local-time setup, theorem, endpoint classification, both design tables, and references are legible; no clipping or table overflow was found.

Central CI provenance:
- The latest independent Central CI before the coupling-proof correction is run [48553038866](https://github.com/lm846802297-bit/high-energy-theory-research/actions/runs/48553038866), which successfully built earlier source commit `4a117d91c3d8c7df9cfd5de95cd4a4ac95bfd4a7`.
- That pre-correction run produced a 24-page main PDF (SHA-256 `aba46e2e8c56641ebc38a0bdbe89aa0699c1ac050e50b407f32209b7c2d28664`) and a 48-page supplement (SHA-256 `4dc47f89f83b581c6ead5539d20f48c89b2f08c3c6ca691e6efdf1d9c6d571ce`).
- The current PR #40 is stacked on PR #35 rather than targeting `main`; the repository's Central CI PR-signal workflow is configured only for PRs targeting `main`. Therefore the corrected source has a successful local exact-source build; a fresh Central CI run is deferred until PR #35 is merged and PR #40 targets `main`.

The current local hashes, logs, environment, and exact source lineage are recorded in `../research/stage5-operation-time/MANUSCRIPT_INTEGRATION_BUILD.json`.

## Provenance policy

The proof-closure revision reuses the existing Q1, exact-one, and one-dimensional slice certificates without rerunning their interval panels. The \\(\\kappa_R\\) slice is archived with its exact input JSON, six source programs, six native outputs, and reconciled SHA-1/SHA-256 fingerprints. The local-time Taylor/root-stability theorem and its provenance are included alongside the slice archive. Reused certificates remain pinned to their original commits and blob hashes.

## Review status

- Historical PDF build: GitHub Actions run 48036800134 on source commit `c164b0b634dfa57755a03dc4ffb67d2fbc0b3019` succeeded; it predates the current proof-closure source.
- Historical PDF visual inspection and text extraction passed for the earlier artifact. That inspection is a layout baseline only, not acceptance of the current proof-closure PDFs.
- Main and Supplementary citation keys: all resolve in the bibliography; no duplicate bibliography keys.
- General spectral-cancellation theorem: C1 coefficient-map rank, local Lipschitz eigenvalue dependence, uniform gaps through the first uncancelled mode, and polynomial spectral-tail bounds are explicit; necessity, sufficiency, and the P_m upper bound are proved in the Supplementary Material.
- Two-layer obstruction: the characteristic derivative, scaled transfer matrices, modal coefficient mixed-derivative estimate, and uniform tail comparison are included in the Supplementary Material.
- Static source checks: braces and environments are balanced, bibliography keys resolve, and the S18 cross-document label is defined.
- Exact-source local LaTeX compilation: PASS. Main manuscript 20 pages; Supplementary Material 36 pages. All three Git blob fingerprints match the PR source commit. Both documents have zero LaTeX errors and zero unresolved references/citations. The S18 proof now bounds total zero multiplicity, closing the simplicity/tangency step. S5, S18--S19, and main Theorem 8.2 were visually inspected. The exact build manifest records source hashes, environment, PDF hashes, page counts, and warning locations.
- Remaining submission work: obtain independent review of the integrated proof chain. Historical runtime details for the older late-pair and late-triple runs remain absent; the finite-three replay has a complete current environment record.

PR #34 carries the current proof-closure revision. Earlier PRs remain untouched.


## Frozen JPA submission package
The package recorded in [JPA_SUBMISSION_PACKAGE_FREEZE_2026-12-08.md]
