# JPA submission package freeze — 2026-12-08

## Frozen manuscript identity

**Title:** Cumulative-Capture Reversals in Diffusive Transport: Shape Constraints, Spectral Cancellation, and a Three-Layer Application

**Repository:** `lm846802297-bit/three-layer-fick-diffusion`  
**Branch:** `manuscript/unified-capture-reversals-2026-12-08`  
**Compiled source commit:** `7e470f2259f5a46627da167d74c5f77a88eca451`  
**PR:** [#12](https://github.com/lm846802297-bit/three-layer-fick-diffusion/pull/12)  
**PR target:** `submission/jpa-language-edit-2026-12-06`

## Frozen source files

| File | Git blob SHA |
|---|---|
| `manuscript/robin_capture_crossings.tex` | `f559cb9e9a344297471aef4015e89445e070098a` |
| `manuscript/robin_capture_crossings_supplement.tex` | `fa4909c72e0079f27a2489c8a8ddd7d19eb0064d` |
| `manuscript/robin_capture_crossings.bib` | `966fba352d5738ea1038c97e45936e8e7234e01a` |
| `.github/workflows/latex-build.yml` | `d956222dfbf85a91dd9ae84e3fcf73b012f7cd0a` |

## Build record

- GitHub Actions run: **#241**, ID `48023422011`
- Conclusion: **success**
- Artifact ID: `16150387928`
- Artifact ZIP SHA-256: `7dd3d1da50738add551fe7477aedfb21ac9664ada87da37cbcedf8b892641fad`

## Frozen PDFs

| Document | Pages | SHA-256 |
|---|---:|---|
| Main manuscript | 20 | `676a5c58bd7625dd17a0dd11dcafcf8c796bf3ec4e99193a97ff59334889b7eb` |
| Supplementary Material | 29 | `c13de803fb9a0ee1cf5150c507430336ca10ea3721e257a3724685254f7e18e1` |

Both PDFs are A4. The Supplementary Material contains the guide and all 18 numbered sections S1–S18.

## Acceptance checks

- [x] Supplementary Material compiled before the main manuscript.
- [x] S1–S18 headings are present and ordered.
- [x] Main-to-supplement cross-references are true external PDF links.
- [x] All 14 cross-document links resolve to the matching named S-section destination.
- [x] No unresolved `??` markers in either PDF.
- [x] PDF text extraction completed.
- [x] Visual inspection completed for the title/motivation, method and theorem pages, application, transfer discussion, Supplementary guide, spectral-cancellation proof, two-layer obstruction, and final references.
- [x] The downloaded artifact SHA-256 matches the GitHub Actions artifact digest.

## Relationship between the two documents

The main manuscript is the self-contained research narrative and statement of the principal results. The Supplementary Material is its proof-and-certification companion, containing detailed derivations, interval certificates, parameter estimates, and provenance. The two PDFs form one submission package and are frozen together.

## Review status

This package is frozen for independent mathematical review. PR #12 remains open and is not merged to `main`. Independent reviewer sign-off remains the merge gate. The submitted Journal of Statistical Physics manuscript remains separate and unchanged.
