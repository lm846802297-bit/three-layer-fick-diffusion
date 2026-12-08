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

The preceding sentence records the earlier run #244 freeze and is superseded by the run #246 proof-integration freeze below.


## Superseding proof-integration freeze — run #246 (2026-12-08)

The earlier source freeze at commit `da03fbba74372da2bddb70ffe3fed3ececeaa476` and build run #244 is superseded by this proof-integration build. The main manuscript source remains unchanged; the Supplementary Material now contains the completed author-side derivations in S4, S8, S10 and S11.

**Compiled source commit:** `ed158637bcb8bff37adb8fb396afcca86a8ab518`

| Source | Git blob SHA |
|---|---|
| `manuscript/robin_capture_crossings.tex` | `ca19be29cfc226cb64552b0800eb2c505c497b8b` |
| `manuscript/robin_capture_crossings_supplement.tex` | `1398419578119ca06232f2f9aa03e5782b57c9c7` |
| `manuscript/robin_capture_crossings.bib` | `966fba352d5738ea1038c97e45936e8e7234e01a` |

### Build and PDF fingerprints

- GitHub Actions run: **#246**, ID `48037741518`
- Conclusion: **success**
- Artifact ID: `16155494552`
- Artifact ZIP SHA-256: `fc833ae0f242a06799fac11e4fb36dcb81631f20fff2e55b21f08aeddf1f99e5`

| Document | Pages | SHA-256 |
|---|---:|---|
| Main manuscript | 20 | `ff84f6467cd85eb6d789db37d2e23dd70cea2e726f885321a7400383725c0944` |
| Supplementary Material | 33 | `67402844b6fff9386bafd95d3f0ec560e20fa39a78458cc5bac45d7c3a94ec98` |

Both PDFs are A4. The 18-section S1–S18 structure is preserved.

### Mathematical and document acceptance checks

- [x] S4 contains the analytic identity for \(h_Xh_X''-(h_X')^2\) and the deduction \(R_X<0\).
- [x] S8 contains the Q1-specific moving-threshold endpoint estimate, including the \(P_R''\) bound and the logarithmic-curvature bound for \(P_L\).
- [x] S10 derives \((\partial_t+\lambda_1)\partial_t\Delta_{\rm cap}<0\) from the weighted second-mode tail inequality and obtains the two-zero Rolle bound.
- [x] S11 derives \(\operatorname{rank}D(d_\infty,c_1,c_2)=3\) from the Krawczyk system and writes the exact sign of the weighted three-mode operator.
- [x] Supplementary section headings are S1–S18 in order.
- [x] All **14/14** main-to-supplement remote-GoTo links resolve to their matching named section destinations.
- [x] No unresolved `??` markers occur in either PDF.
- [x] The revised proof pages 7–8, 14–15, 18–22 and representative later sections 23, 25, 27, 30 and 32–33 were visually inspected; no clipping or overflow was found.
- [x] Downloaded artifact SHA-256 matches the GitHub Actions artifact digest.

### Review status

The author-side proof integration and build acceptance are complete. PR #12 remains open for independent mathematical review; no merge to `main` is performed by this revision. The Journal of Statistical Physics manuscript remains separate and unchanged.

The provenance update following this freeze records the exact run #246 artifact and PDF fingerprints. It changes only research metadata; the compiled manuscript and supplement sources remain those of commit `ed158637bcb8bff37adb8fb396afcca86a8ab518`.


## Superseding concise manuscript-style build — run #248 (2026-12-08)

This build supersedes the run #246 PDF package after the requested writing-style revision. The mathematical statements and certified numerical results are unchanged. The main manuscript source is unchanged; the Supplementary Material now presents S18 as a concise numerical-verification summary and keeps program inventories, hashes, and machine/runtime records in the research archive rather than in the paper.

**Compiled source commit:** \`ccadba92325a3a9be85535f6093d3b9b9ec0870e\`

| Source | Git blob SHA |
|---|---|
| \`manuscript/robin_capture_crossings.tex\` | \`ca19be29cfc226cb64552b0800eb2c505c497b8b\` |
| \`manuscript/robin_capture_crossings_supplement.tex\` | \`cf6413d7ffe17da1cb1e2182b6f9ca7892cdfc53\` |
| \`manuscript/robin_capture_crossings.bib\` | \`966fba352d5738ea1038c97e45936e8e7234e01a\` |

### Build and PDF fingerprints

- GitHub Actions run: **#248**, ID \`48041683709\`
- Conclusion: **success**
- Artifact ID: \`16158983454\`
- Artifact ZIP SHA-256: \`473709bd0682ff6ebb164fed1cd97ba8430b337637c8e041473ec41fc307ab0a\`

| Document | Pages | SHA-256 |
|---|---:|---|
| Main manuscript | 20 | \`9b0920280eac95b44a0e823778476f4f9fd74192035657be5dc54bc32638655d\` |
| Supplementary Material | 31 | \`add761e927ec42fbac640ebfa174ea9af5aff8eade9a9cc845401e2787bcde2b\` |

Both PDFs are A4. The S1–S18 structure is preserved.

### Acceptance checks

- [x] S18 is a concise numerical-verification summary, without source-hash lists or runtime logs.
- [x] S9 retains the benchmark parameters, interval sign partition, all three root brackets and the late-time spectral bound.
- [x] Repository-specific source inventories, commit hashes and machine/runtime descriptions have been removed from the mathematical exposition; the underlying files remain in the research archive.
- [x] Main manuscript: 20 pages; Supplementary Material: 31 pages.
- [x] All S1–S18 headings are present and ordered.
- [x] All **14/14** main-to-supplement remote-GoTo links resolve to their matching named destinations.
- [x] No unresolved \`??\` markers occur in either PDF.
- [x] Supplementary page 16 (S9) and page 30 (S18) were visually inspected; no clipping or overflow was found.
- [x] Downloaded artifact SHA-256 matches the GitHub Actions artifact digest.

### Review status

The writing-style revision and build acceptance are complete. PR #12 remains open for independent mathematical review; no merge to \`main\` is performed by this revision. The Journal of Statistical Physics manuscript remains separate and unchanged.

The detailed source hashes, executable programs, input data, native outputs and environment records remain preserved in the repository research archive.


## Final manuscript-style build — run #250 (2026-12-08)

This build supersedes run #248 after the final removal of executable filenames and driver-style wording from the late-pair proof. The mathematical estimates and conclusions are unchanged.

**Compiled source commit:** \`0ba4a40aa6ff9431645905e295aa19ea5ea3452f\`

| Source | Git blob SHA |
|---|---|
| \`manuscript/robin_capture_crossings.tex\` | \`ca19be29cfc226cb64552b0800eb2c505c497b8b\` |
| \`manuscript/robin_capture_crossings_supplement.tex\` | \`24db59884f7aedd4d1af85c69c202069249179b6\` |
| \`manuscript/robin_capture_crossings.bib\` | \`966fba352d5738ea1038c97e45936e8e7234e01a\` |

### Build and PDF fingerprints

- GitHub Actions run: **#250**, ID \`48043082064\`
- Conclusion: **success**
- Artifact ID: \`16160380162\`
- Artifact ZIP SHA-256: \`55d48ee3dd1cae4c2b6216379332f0037d4ae5fa4a8b324a7dfa54ef66de42e9\`

| Document | Pages | SHA-256 |
|---|---:|---|
| Main manuscript | 20 | \`8a0ade68e726f3042cdd5f7b46d684ffb48285a143870f87b42fdcdf3172f0f4\` |
| Supplementary Material | 31 | \`b4b16fe54d99bdc521852840d3445783e3420f0b2dff5e530b82597eae957c8d\` |

Both PDFs are A4.

### Final acceptance checks

- [x] S18 is a concise numerical-verification summary.
- [x] S9 retains the mathematical sign partition, three root brackets and late-time tail estimate.
- [x] S10 describes spectral isolation and the weighted tail argument mathematically, without executable filenames or output-chain inventories.
- [x] No source hashes, repository paths, machine/runtime descriptions or program filenames remain in the supplementary mathematical exposition.
- [x] Detailed executable programs, input/output data, hashes and native logs remain preserved in the research archive.
- [x] Main manuscript: 20 pages; Supplementary Material: 31 pages.
- [x] All S1–S18 headings are present and ordered.
- [x] All **14/14** main-to-supplement remote-GoTo links resolve to their named destinations.
- [x] No unresolved \`??\` markers occur in either PDF.
- [x] Supplementary pages 17 (S10) and 30 (S18) were visually inspected; no clipping or overflow was found.
- [x] Downloaded artifact SHA-256 matches the GitHub Actions artifact digest.

### Review status

The manuscript-style revision and build acceptance are complete. PR #12 remains open for independent mathematical review; no merge to \`main\` is performed by this revision. The Journal of Statistical Physics manuscript remains separate and unchanged.


## Literature-led introduction and final archive-language audit — run #252 (2026-12-08)

This build supersedes run #250. The abstract and Introduction now begin with the literature on transient layered diffusion, partitioned-space first-passage, multiple boundary local times, and competitive splitting probabilities. They identify the open mathematical question as the zero structure of the finite-time cumulative-capture difference, then introduce the two methods developed in the paper: first-mode filtered-response log-concavity and rank-controlled spectral cancellation.

The bibliography adds Dolgushev et al. (2025), *Science Advances* **11**(12), eadp2386, DOI \`10.1126/sciadv.adp2386\`, and corrects the Grebenkov (2020) DOI to \`10.1088/1742-5468/abb6e4\`. Both records were checked against Crossref.

A source and PDF text scan of the main manuscript and Supplementary Material found **zero** remaining GitHub/repository/archive/provenance/hash/runtime/driver/source-file references. The computational programs and full provenance remain in the research archive and are kept outside the manuscript.

**Compiled source commit:** \`cc022972cf7d2c3632a397a541451d57a709d076\`

| Source | Git blob SHA |
|---|---|
| \`manuscript/robin_capture_crossings.tex\` | \`3e164652caf8f9b553d637bc53335c9c9b5eae18\` |
| \`manuscript/robin_capture_crossings_supplement.tex\` | \`9f9015fa20028054875440610d129486c5a8d4ea\` |
| \`manuscript/robin_capture_crossings.bib\` | \`79f8f80b9cce902b437e4f0c44e92317d6c4dd3b\` |

### Build and PDF fingerprints

- GitHub Actions run: **#252**, ID \`48047186571\`
- Conclusion: **success**
- Artifact ID: \`16162190443\`
- Artifact ZIP SHA-256: \`5d343d56c47b7dad7ff2b47500f1f29b0aa541fc91890557dcbafc5803fd92d2\`

| Document | Pages | SHA-256 |
|---|---:|---|
| Main manuscript | 20 | \`b37ba666e4b8a8960cd7dd153914496e7a044b700b1d59c506354cb2a7b81cc8\` |
| Supplementary Material | 31 | \`42f24aca07e1734dd8ec64fdfe4ff2c43224f8f5dadf9bfc2f7c1775f0dbe831\` |

Both PDFs are A4. All S1–S18 headings are present in order.

### Acceptance checks

- [x] Abstract poses the cumulative-capture reversal question and identifies the zero-structure gap.
- [x] Introduction connects prior literature to the precise unresolved problem and then develops the two methods used to solve it.
- [x] Dolgushev et al. (2025) and the corrected Grebenkov (2020) DOI are present in the bibliography.
- [x] No GitHub/repository/archive/provenance/hash/runtime/program-inventory text remains in the main manuscript or Supplementary Material.
- [x] S18 remains a concise numerical-verification table.
- [x] Main manuscript: 20 pages; Supplementary Material: 31 pages.
- [x] All **14/14** external-document launch links target the companion PDF and their named section destinations exist in its destination name tree.
- [x] No unresolved \`??\` markers occur in either PDF.
- [x] The new abstract and literature-led Introduction were visually inspected.

### Review status

The literature framing, archive-language cleanup, and build acceptance are complete. PR #12 remains open for independent mathematical review; no merge to \`main\` is performed by this revision.


## Physical problem framing and transport interpretation — run #253 (2026-12-08)

This build supersedes run #252 after the requested physical-physics revision. The abstract and Introduction now begin with two-sided capture in a layered diffusive slab and distinguish the eventual splitting probabilities from the finite-time cumulative allocation. The literature discussion proceeds from transient layered diffusion, partitioned-space first passage, multilayer renewal methods, and multiple-target local-time/splitting-probability studies to the specific open question of the zero structure of the cumulative-capture difference.

The Discussion now explains the physical content of the mathematical results:
- the sign and slope of the cumulative-capture difference identify the accumulated lead and the instantaneous faster collector at a reversal;
- the static resistance imbalance determines the eventual split and organizes the one--two transition in \(\mathcal Q_1\);
- the finite three-crossing benchmark shows that the final split does not determine the transient capture history;
- cancellation of the static and low spectral modes explains the arbitrarily late pair and triple constructions;
- the full-rank parameter map and two-layer obstruction connect the number of independently tunable slow modes to the three-layer minimum in the stated class;
- the finite-time allocation and total capture yield give operating-window observables.

**Compiled source commit:** \`d3579a9f444dacf859550aa9b632a74c1de6735f\`

| Source | Git blob SHA |
|---|---|
| \`manuscript/robin_capture_crossings.tex\` | \`31760b40609280928965603f1f709ab02ac97a5c\` |
| \`manuscript/robin_capture_crossings_supplement.tex\` | \`9f9015fa20028054875440610d129486c5a8d4ea\` |
| \`manuscript/robin_capture_crossings.bib\` | \`79f8f80b9cce902b437e4f0c44e92317d6c4dd3b\` |

### Build and PDF fingerprints

- GitHub Actions run: **#253**, ID \`48049313686\`
- Conclusion: **success**
- Artifact ID: \`16161768317\`
- Artifact ZIP SHA-256: \`f86e16931afae7a4012305f075af8c776c411912a2de5d976846a053386db27d\`

| Document | Pages | SHA-256 |
|---|---:|---|
| Main manuscript | 20 | \`43ccf5e8cd48c33e1271dbe8ca95668ceb5f497ac91b3c7ccd0c1c1753ccf135\` |
| Supplementary Material | 31 | \`76d0f1e01482d087fbec1977a76030967a1bd3080c82c2595f683050183ecb32\` |

Both PDFs are A4.

### Acceptance checks

- [x] Abstract opens with the physical competition between two partially reactive boundaries in a layered slab.
- [x] Introduction connects prior literature to the finite-time cumulative-allocation question, states the open zero-structure problem, and then introduces the two mathematical methods.
- [x] Discussion explains the physical meaning of crossings, the static-resistance transition, multi-modal transient reversals, late spectral cancellation, and finite-time collection observables.
- [x] Main and Supplementary Material contain no GitHub/repository/archive/provenance/hash/runtime/program-inventory text.
- [x] Main manuscript: 20 pages; Supplementary Material: 31 pages.
- [x] All S1–S18 headings are present and ordered.
- [x] All **14/14** external-document launch links target the companion PDF and resolve to existing named destinations; all 18 section anchors are present.
- [x] No unresolved \`??\` markers occur in either PDF.
- [x] Main PDF pages 1–2 and 16–17 were visually inspected; equations and text have no clipping or overflow.
- [x] Downloaded artifact SHA-256 matches the GitHub artifact digest.

### Review status

The physical problem framing and transport interpretation are complete. PR #12 remains open for independent mathematical review; no merge to \`main\` is performed by this revision.
