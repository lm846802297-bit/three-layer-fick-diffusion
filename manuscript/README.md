# Manuscript package

## Paper identity

**Target journal:** Journal of Statistical Physics  
**Manuscript format:** anonymous submission copy

**Title:** *Cumulative-Capture Reversals in Diffusive Transport: Shape Constraints, Spectral Cancellation, and a Three-Layer Application*

## Scientific scope and principal results

The paper asks how often the cumulative capture ordering at two partially reactive boundaries can reverse during diffusion, and how the reversal count is controlled by material parameters and spectral structure.

The manuscript contains the following completed results:

1. A filtered-response and strict-log-concavity criterion that bounds distinct positive-time zeros of the physical cumulative-capture difference.
2. An exactly-one simple crossing at the equal-resistance three-layer benchmark, with the certified bracket
   \[
   0.06411105444155<t_{\rm cross}<0.06411105444156.
   \]
3. A continuous six-dimensional parameter-box theorem giving at most two distinct positive-time zeros, including tangencies.
4. A certified one--two crossing transition on a one-dimensional right-wall reactivity slice, with the dividing value \(\kappa_R=4\); the second crossing exists for \(\kappa_R<4\).
5. A finite three-crossing benchmark, an early crossing with an arbitrarily late pair, and constructions with three reversals beyond any prescribed time.
6. A rank-controlled spectral-cancellation theorem and a two-layer obstruction establishing three-layer minimality for arbitrarily late triple reversals in the stated midpoint-source, equal-Robin class.
7. Physical parameter sensitivities, local-time root-motion identities, principal-eigenvalue sensitivities, and Duhamel/interface-shape derivatives.
8. An all-positive-time Pareto-frontier theorem for total capture and directional allocation, together with constrained design examples for the three-layer benchmark.

The auxiliary transformed-response zero \(t_\star\in(0.10462124,0.10462125)\) belongs to the Q1 reverse-hazard factorization. It is a time threshold, distinct from the one--two crossing transition parameter \(\kappa_R=4\).

The theorem domains are stated individually in the article. The six-dimensional crossing-count theorem is a certified result on its specified box; the manuscript does not claim an unrestricted crossing-count bound over the entire positive six-dimensional parameter space.

## Manuscript structure

- **Section 1:** physical question and motivation.
- **Section 2:** filtered-response zero-count criterion and general spectral-cancellation theorem.
- **Section 3:** three-layer Fick--Robin model.
- **Sections 4--7:** first-mode transformation, strict log-concavity, Rolle reduction, and exact-one benchmark.
- **Section 8:** static-resistance transition and its certified one-dimensional realization.
- **Sections 9--11:** finite and arbitrarily late multiple-crossing constructions.
- **Section 12:** two-layer obstruction and three-layer minimum.
- **Section 13:** all-time Pareto frontier and constrained design applications.
- **Section 14:** physical interpretation and transfer to other transport models.
- **Section 15:** conclusions.

## Relationship between the main article and Supplementary Material

The main article presents the scientific questions, theorem statements, proof architecture, principal results, and physical interpretation. The Supplementary Material supplies the detailed derivations, interval certificates, spectral estimates, sensitivity formulas, and numerical provenance.

The Supplementary Material is organized as follows:

- **S1--S2:** half-interval spectra, Green function, Wronskian normalization, and exact response factorization.
- **S3--S7:** curvature identities, reverse-hazard estimates, exact-one refinement, and interval-arithmetic foundations.
- **S8:** six-dimensional-box robustness certificate.
- **S9--S11:** finite-three, late-pair, and late-triple certificates.
- **S12:** proof of the general spectral-cancellation theorem.
- **S13:** two-layer obstruction and three-layer minimality.
- **S14--S17:** physical/auxiliary zero distinction, parameter sensitivity, static-tie geometry, and spectral sensitivities.
- **S18:** certified one-dimensional right-wall reactivity slice and one--two crossing transition.
- **S18.1:** independent two-wall parameter-box extension.
- **S19:** numerical verification summary and certificate index, including the finite-three physical-sensitivity data.

The main article imports supplementary labels with
\`\\externaldocument[S-]{robin_capture_crossings_supplement}\`.
Build the supplement first, then build the main article with BibTeX.

## Source files

- \`robin_capture_crossings.tex\`: main manuscript.
- \`robin_capture_crossings_supplement.tex\`: Supplementary Material.
- \`robin_capture_crossings.bib\`: bibliography.

Build commands, from this directory:

\`\`\`bash
latexmk -pdf -interaction=nonstopmode -halt-on-error robin_capture_crossings_supplement.tex
latexmk -pdf -bibtex -interaction=nonstopmode -halt-on-error robin_capture_crossings.tex
\`\`\`

## Current exact-source build

**Source repository:** \`lm846802297-bit/three-layer-fick-diffusion\`  
**Source commit:** \`b21812409ed047e791a2bf2263154af58836f6b4\`

| Source | Git blob SHA-1 |
|---|---|
| Main TeX | \`645eec8a9139093aed9a1c6281ae092e26a0f94c\` |
| Supplement TeX | \`017ff589e17329c8b2f4022ec6e391ae615ea56a\` |
| BibTeX | \`3dfd0712f892a535828f02b8a2f9b74f58eba42a\` |

**Central CI:** [run 48726524644](https://github.com/lm846802297-bit/high-energy-theory-research/actions/runs/48726524644), built against the exact source commit above. All three jobs (\`validate\`, \`run\`, \`report\`) passed.

| Output | Pages | SHA-256 |
|---|---:|---|
| Main PDF | 28 | \`09af8faeb605c95e6bf19bcd5c80ced7957c8d9d80716becd05df5cdf37dafba\` |
| Supplement PDF | 49 | \`d0cabee8387bef4a1e5b8c686d22b01edeedf979f433e379b573c1c35b6c3fee\` |

The final compilation passes resolve the bibliography and cross-document references. Earlier LaTeX passes report temporary unresolved references/citations while the supplement auxiliary file and BibTeX output are being generated; these are resolved by the final passes. The PDFs were produced on A4 paper.

**Build environment recorded in the CI log:** Ubuntu GitHub runner; pdfTeX 1.40.25 (TeX Live 2023/Debian); latexmk 4.83; BibTeX 0.99d.

The CI artifact is available at [central-ci-48726524644](https://github.com/lm846802297-bit/high-energy-theory-research/actions/runs/48726524644/artifacts/16492433019). It is a build artifact, not a replacement for the repository's source/data archive.

## Research archive

The complete five-stage historical research archive is already committed under [research/archive](../research/archive/README.md). Its authoritative record is [research/archive/MASTER_MANIFEST.json](../research/archive/MASTER_MANIFEST.json).

PR #38 merged all five original ZIP bundles and their 85 extracted files into main. The canonical archive records 5/5 ZIP integrity checks, 85/85 per-file SHA-256 checks, and remote read-back verification of all 90 objects (five ZIPs plus 85 extracted files). The payload commit is a91ab1676d425ac0b972b36e24520cc18532224a; the final verification commit is c279eae582ec02d306d8a999b554be5099824ea5; PR #38 merged at e13515d6332970cbd04044730e9d29a0cab04408.

The 30 physical-sensitivity and 4 physical-observables source mirrors added by PR #55 are supplementary records. All 34 paths match their source-branch Git blob IDs. Their index now points to the canonical archive rather than treating the selected mirror directory as the full stage archive.

The current runtime also restored the original five ZIPs from the persistent ChatGPT file library and independently verified their SHA-256 values and all 85 extracted-file checksums. The two superseded Stage 3 PDF digests in the earlier global inventory are reconciled in the canonical archive's stage-local checksum records and master-manifest inventory reconciliation.

The theorem-by-theorem independent-review checklist is retained in research/UNIFIED_CAPTURE_REVERSAL_EXTERNAL_REVIEW_CHECKLIST_2026-12-08.md; the author-side targeted proof audit is research/PR34_TARGETED_PROOF_REVIEW_2026-12-09.md. The current manuscript build is complete; any additional external review should be recorded as a separate review stage rather than reopening already-passed numerical certificates without a concrete issue.

## Manuscript completion audit

The manuscript completion and archive reconciliation are summarized in [ROBIN_MANUSCRIPT_COMPLETION_AUDIT_2026-12-11.md](../research/ROBIN_MANUSCRIPT_COMPLETION_AUDIT_2026-12-11.md).
