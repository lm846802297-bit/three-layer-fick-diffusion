# JPA submission package freeze — 2026-12-08

## Frozen manuscript identity

**Title:** Cumulative-Capture Reversals in Diffusive Transport: Shape Constraints, Spectral Cancellation, and a Three-Layer Application

**Repository:** `lm846802297-bit/three-layer-fick-diffusion`  
**Branch:** `manuscript/unified-capture-reversals-2026-12-08`  
**Compiled source commit:** `da03fbba74372da2bddb70ffe3fed3ececeaa476`  
**PR:** [#12](https://github.com/lm846802297-bit/three-layer-fick-diffusion/pull/12)  
**PR target:** `submission/jpa-language-edit-2026-12-06`

## Frozen source files

| File | Git blob SHA |
|---|---|
| `manuscript/robin_capture_crossings.tex` | `ca19be29cfc226cb64552b0800eb2c505c497b8b` |
| `manuscript/robin_capture_crossings_supplement.tex` | `fa4909c72e0079f27a2489c8a8ddd7d19eb0064d` |
| `manuscript/robin_capture_crossings.bib` | `966fba352d5738ea1038c97e45936e8e7234e01a` |
| `.github/workflows/latex-build.yml` | `d956222dfbf85a91dd9ae84e3fcf73b012f7cd0a` |

The final source correction replaces the four unavailable lowercase `\mathscr r` glyphs with `\mathsf{r}`. No mathematical statement, parameter, certificate, or proof was changed.

## Build record

- GitHub Actions run: **#244**, ID `48026399881`
- Conclusion: **success**
- Compiled source commit: `da03fbba74372da2bddb70ffe3fed3ececeaa476`
- Artifact ID: `16151478789`
- Artifact ZIP SHA-256: `89cd2b54152fb8d4e98a6c20795ba88571c6622a00174c4940500fa4854921e1`
- Runner: GitHub-hosted Ubuntu 26.04.1, runner image `ubuntu-26.04`
- Typesetting: TeX Live 2026, pdfTeX 1.40.29, Latexmk 4.88
- LaTeX container image digest: `sha256:c06416ebbc69c8e90e07d1f1a6f7a3f9b334e773daa3543ce879ea533317c3a7`

## Frozen PDFs

| Document | Pages | SHA-256 |
|---|---:|---|
| Main manuscript | 20 | `c124e94345a8efca780f9c2250d5c57c9095092eddb93e02186f9f2092d6ecde` |
| Supplementary Material | 29 | `ee52ae00fdee83a60e52807625a57190926eafcb04866880532e6258790562a5` |

Both PDFs are A4. The Supplementary Material contains the guide and all 18 numbered sections S1–S18.

## Acceptance checks

- [x] Supplementary Material compiled before the main manuscript.
- [x] Both PDFs open and text extraction completes.
- [x] Main manuscript: 20 pages; Supplementary Material: 29 pages.
- [x] S1–S18 headings and named destinations are present and ordered.
- [x] All **14/14** main-to-supplement annotations use PDF remote-GoTo actions (`/GoToR`).
- [x] Every remote destination resolves in the Supplementary Material name tree and lands at its matching S-section heading.
- [x] Every remote link targets `robin_capture_crossings_supplement.pdf`.
- [x] No unresolved `??` markers in either PDF.
- [x] No missing `rsfs10` lowercase-r glyphs remain; the corrected static-imbalance formula was visually inspected on main PDF page 13.
- [x] Supplementary guide and S12 spectral-cancellation proof were visually inspected in the final artifact.
- [x] Bibliography and internal equation references resolve in the final LaTeX pass after BibTeX.
- [x] Downloaded artifact SHA-256 matches the GitHub Actions artifact digest.

The final log retains non-blocking layout/bookmark notices in the Supplementary Material; they do not alter page count, body text, the section destinations, or cross-document links.

## Relationship between the two documents

The main manuscript is the self-contained research narrative and statement of the principal results. The Supplementary Material is its proof-and-certification companion, containing detailed derivations, interval enclosures, parameter estimates, and provenance. The two PDFs form one submission package and are frozen together.

## Review status

This package is frozen for independent mathematical review. PR #12 remains open and is not merged to `main`. Independent reviewer sign-off remains the merge gate. The submitted Journal of Statistical Physics manuscript remains separate and unchanged.

The manifest update is a post-build provenance commit only. No manuscript, supplement, bibliography, or workflow source changes after compiled commit `da03fbba74372da2bddb70ffe3fed3ececeaa476`.
