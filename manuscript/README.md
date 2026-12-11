# Manuscript package

## Paper identity

Target journal: **Journal of Statistical Physics**. Current manuscript copy: anonymous submission format.

Cumulative-Capture Reversals in Diffusive Transport: Shape Constraints, Spectral Cancellation, and a Three-Layer Application.

The paper is organized as motivation, general mathematical-physical framework, three-layer Fick--Robin application, all-time Pareto design, and physical interpretation. Section 2 states the filtered-response zero-count criterion and develops the general spectral-cancellation theorem before Section 3 introduces the three-layer realization. Section 13 proves the all-time Pareto frontier for arbitrary positive piecewise-constant layered profiles and compact positive Robin-rate rectangles, then applies it to the three-layer benchmark. Section 14 discusses the physical implications and model transfer; Section 15 concludes.

### Narrative sequence
1. **Motivation and research need:** finite-time capture competition and the zero structure of cumulative outputs.
2. **Method:** filtered-response geometry, strict log-concavity and Rolle reduction; then the general spectral-cancellation theorem.
3. **Application:** the three-layer Fick--Robin realization, its exact and parameter-uniform results, multiple-crossing constructions, and two-layer comparison.
4. **Transfer:** physical observables and analytical criteria for extending the framework to other transport operators.

The abstract, Introduction, and Discussion foreground six mathematical contributions: (i) strict-log-concavity/Rolle zero counting for the physical cumulative observable; (ii) the exact-one benchmark and six-dimensional at-most-two theorem with static-balance transition; (iii) certified finite and arbitrarily late multiple-crossing constructions; (iv) a general rank-and-spectral-gap cancellation theorem; (v) the two-layer obstruction establishing the three-layer minimum in the stated class; and (vi) an all-time Pareto-frontier theorem for total capture and directional allocation.

This manuscript integrates:
1. exactly one simple crossing at the equal-resistance central benchmark;
2. the six-dimensional-box at-most-two-zero theorem, including tangencies;
3. the static-resistance one--two crossing transition and logarithmic late-root escape;
4. a finite-time three-crossing benchmark;
5. an early crossing plus two arbitrarily late reversals;
6. three reversals all occurring after any prescribed cutoff;
7. the general spectral-cancellation theorem and the two-layer obstruction;
8. Robin local-time sensitivity, root-motion, principal-eigenvalue, and Duhamel interface/diffusivity identities.
9. The all-time Pareto frontier and the benchmark's yield-floor and allocation-floor design rules.

Section 13 establishes the general all-time Pareto frontier using a common reflected diffusion and two boundary-local-time clocks, then gives the fixed three-layer benchmark's yield-floor and left-share-floor design rules with independent numerical checks. The Discussion interprets finite-time allocation and total yield for two-sided reactive slabs and porous catalytic layers, gives C'=j_L+j_R and Delta_cap'=j_L-j_R, converts the certified crossing time to physical units, and cites Tran, Meldon, and Sontag (2021) as related bilayer membrane transient-diffusion context.

## Relationship between the main article and Supplementary Material

The main article is the self-contained scientific narrative: motivation, general mathematical framework, statement of the principal propositions and theorems, the three-layer application, physical interpretation, and transfer criteria. It contains the arguments needed to understand the logical structure and significance of every main result.

The Supplementary Material is the proof-and-certification companion. It expands technical derivations, supplies the interval and spectral certificates, records parameter-sensitivity identities, and preserves the provenance of the numerical constructions. It is not a second paper and does not introduce a separate research narrative.

The Supplementary Material uses S-section numbering and begins with a roadmap:
- S1--S2: half-interval spectra, Green function, resolvent/Wronskian normalization, exact response factorization.
- S3--S7: curvature identities, reverse-hazard estimates, exact-one refinement, and interval-arithmetic foundations.
- S8: six-dimensional-box robustness certificate.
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

The exact GitHub source snapshot `7db0620b556d76577dcf9b38aa341c70c111f9d5` was restored and compiled locally. All three source Git blob hashes match the branch exactly. The main manuscript builds to 20 A4 pages (SHA-256 `d2e9226f37b8b2e8a0d14427e3fdc06c8675a16fc45dab325791a4098b80b7f7`); the Supplementary Material builds to 36 A4 pages (SHA-256 `10d50a65689968473dd085e42ebb853dbf4fccc24db7c68ebe90614d69b0f590`). Both logs have zero LaTeX errors and zero unresolved references/citations. The main log has no layout warnings; the Supplementary warnings are confined to the guide and earlier S-sections, with none in S5, the revised S18 multiplicity argument, or S19. The S5 derivation, S18 pages 32--36, and main pages 13--14 and 17 were visually inspected. Exact source/runtime/PDF fingerprints are recorded in `../research/ROBIN_PROOF_CLOSURE_LOCAL_BUILD_MANIFEST_2026-12-09.json`. The Stage 5-integrated source was rebuilt locally again after the strictness, Pareto-projection, threshold-precision, and archive-reference corrections. The exact current-source build record is `../research/stage5-operation-time/MANUSCRIPT_INTEGRATION_BUILD.json`; Central CI is rerun on the updated PR #35 head after this stacked correction PR merges.


### Stage 5 integrated manuscript build (review-corrected exact source, 2026-12-10)

Current exact source commit: `00e6e6a3a808c5453986c565468d5bd8edb74178` (main TeX Git blob `1674df92271e6daed4d297eb1eb96efed107f2fe`). The local source was verified byte-for-byte by matching its Git blob SHA-1 to the GitHub blob.

Local exact-source build:
- Debian GNU/Linux 13 (trixie); Linux 6.18.64; x86_64; AMD EPYC 9V74; five visible CPUs; 6,090,644 kB visible memory.
- latexmk 4.86; pdfTeX 1.40.26 (TeX Live 2025/dev); Big BibTeX 0.99d-x4.02.
- Main manuscript: 25 A4 pages, 380,145 bytes; SHA-256 `8e4c8b5387a1736a5787b734b1f18d51d4b0d3b418be151db47ea2ad6719bfee`.
- Supplementary Material: 48 A4 pages, 501,764 bytes; SHA-256 `8bb0733a0f9b100e4c75251291b5706523ce6e78fbb9f26623ec0cb5e0fc7f9b`.
- Main TeX SHA-256: `73e2b97ba0afb4dd6908abe86a59ad0518729cf1e2689374e8d4d7efc187b42c`; supplement TeX SHA-256: `3e61c8c75a4dc75b39b533674f6fa37fbd597b65ca3d4017778efdc0a8729c49`; bibliography SHA-256: `ba15e53075af1e84f90e4427779ff774656c16271dba002a4081f19dfc7ce83e`.
- Main final log SHA-256: `30296d4294c3216f902b8ed383a1568cdc087e9c51044e225cd74717515fcb62`; supplementary final log SHA-256: `3e38603e5b5b803f59ecfd736fbf85192ec8fb8fc93d1b6430048c83322b8f95`.
- Both PDFs have zero unresolved citations/references and zero unresolved text markers; all fonts are embedded.
- Main final log has zero layout warnings. Supplementary Material retains eight existing underfull/overfull box warnings and one existing hyperref bookmark warning.
- Main manuscript pages 20–22 were rendered and visually inspected. The corrected monotonicity proof, Pareto projection argument, threshold estimates, both design tables, and archive links are legible, with no clipping or table overflow.

Central CI exact-source verification:
- Central CI run [48586439812](https://github.com/lm846802297-bit/high-energy-theory-research/actions/runs/48586439812) completed successfully for PR #35 source head `e8e83ecbb95af0950a50d49928a658af92d6e9d4`, containing the exact TeX blob above.
- The Central CI artifact reports a 25-page main PDF (SHA-256 `c38f764a71d2a970b1752ed9d0cfa75e03ec614a8882a18070e5ca73ccae7057`) and a 48-page Supplementary Material PDF (SHA-256 `36e29be4fa90496e67c8d6f849cf1582b2e301c5b67f09f02452d51ee1a023a2`). Both PDFs have embedded fonts and zero unresolved text markers.
- All three Central CI jobs (`validate`, `run`, `report`) passed. The final LaTeX passes resolve all references and citations; the Supplementary Material retains its pre-existing minor box and bookmark warnings.
- Artifact ZIP SHA-256: `e0554aaae33645e43312bac87da45263b6043d825437ef44d916d7a51847c6ab`.
The current exact-source hashes, logs, environment, and source lineage are recorded in `../research/stage5-operation-time/MANUSCRIPT_INTEGRATION_BUILD.json`.

## Provenance policy

The proof-closure revision reuses the existing six-dimensional-box, exact-one, and one-dimensional slice certificates without rerunning their interval panels. The \\(\\kappa_R\\) slice is archived with its exact input JSON, six source programs, six native outputs, and reconciled SHA-1/SHA-256 fingerprints. The local-time Taylor/root-stability theorem and its provenance are included alongside the slice archive. Reused certificates remain pinned to their original commits and blob hashes.

## Review status

- Historical PDF build: GitHub Actions run 48036800134 on source commit `c164b0b634dfa57755a03dc4ffb67d2fbc0b3019` succeeded; it predates the current proof-closure source.
- Historical PDF visual inspection and text extraction passed for the earlier artifact. That inspection is a layout baseline only, not acceptance of the current proof-closure PDFs.
- Main and Supplementary citation keys: all resolve in the bibliography; no duplicate bibliography keys.
- General spectral-cancellation theorem: C1 coefficient-map rank, local Lipschitz eigenvalue dependence, uniform gaps through the first uncancelled mode, and polynomial spectral-tail bounds are explicit; necessity, sufficiency, and the P_m upper bound are proved in the Supplementary Material.
- Two-layer obstruction: the characteristic derivative, scaled transfer matrices, modal coefficient mixed-derivative estimate, and uniform tail comparison are included in the Supplementary Material.
- Static source checks: braces and environments are balanced, bibliography keys resolve, and the S18 cross-document label is defined.
- Exact-source local LaTeX compilation: PASS. Main manuscript 20 pages; Supplementary Material 36 pages. All three Git blob fingerprints match the PR source commit. Both documents have zero LaTeX errors and zero unresolved references/citations. The S18 proof now bounds total zero multiplicity, closing the simplicity/tangency step. S5, S18--S19, and main Theorem 8.2 were visually inspected. The exact build manifest records source hashes, environment, PDF hashes, page counts, and warning locations.
- Remaining submission work: obtain independent review of the integrated proof chain. Historical runtime details for the older late-pair and late-triple runs remain absent; the finite-three replay has a complete current environment record.

The proof-closure revision is merged into main; this README tracks the current Journal of Statistical Physics manuscript and its companion Supplementary Material.


## Historical frozen JPA submission package (2026-12-08)
The package recorded in [JPA_SUBMISSION_PACKAGE_FREEZE_2026-12-08.md]
