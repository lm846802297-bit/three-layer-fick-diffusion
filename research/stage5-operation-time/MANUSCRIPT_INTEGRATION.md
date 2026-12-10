# Stage 5 manuscript integration record

## Source lineage

- Base manuscript PR: #35 (`submission-readiness-review-2026-12-09`).
- Base manuscript head before this correction: `7f21fe91832ed71da94fc122004ff445a4cc29a6`.
- Stage 5 research/data commit: `7ce2c39b2f13ed22a13bf2a63ddfa26bbf9376aa`.
- Verified archive-restoration commit: `2a3620d687a689556b78e0d7ae98808e84b90e8d`.
- Corrected manuscript source commit: `00e6e6a3a808c5453986c565468d5bd8edb74178`.
- Main TeX Git blob: `1674df92271e6daed4d297eb1eb96efed107f2fe` (matches local `git hash-object`).
- Main TeX SHA-256: `73e2b97ba0afb4dd6908abe86a59ad0518729cf1e2689374e8d4d7efc187b42c`.

## Corrections made after review

1. **Strictness statement corrected.** The left-endpoint event is used to prove strict increases only for `A_L` and total capture `C` under increasing `kappa_L`; `A_R` is stated as nonincreasing. The right-endpoint event proves strict increases of `A_R` and `C` under increasing `kappa_R`; `A_L` is stated as nonincreasing. The strict monotonicity of the corresponding allocation shares follows.
2. **Pareto proof completed.** Added the projection contradiction: if an interior point dominated an edge point, its projection to `kappa_L=13` would also dominate that edge point, contradicting the strict trade-off along the edge.
3. **Threshold precision corrected.** The 40% capture-floor transition times are defined by the exact endpoint equations and reported as numerical estimates `t_1 ≈ 0.09299`, `t_2 ≈ 0.11560`. The equality case `t=t_2` remains in the active regime; the floor is strictly slack only for `t>t_2`.
4. **Archive references updated.** The manuscript links the recovered original 55% archive and the corrected v2 archive at the archive-restoration commit. The v2 package is identified as the canonical reproduction reference; the original is retained for historical provenance.

## Static checks

- 44 unique labels; no duplicates.
- All TeX environments balanced.
- Unescaped brace balance is zero.
- Theorem, table, and bibliography references resolve.
- Stage 5 numerical results and validation metrics are unchanged; no calculations were rerun.

## Current local exact-source build: PASSED

- Local main TeX Git blob SHA-1 exactly matches GitHub blob `1674df92271e6daed4d297eb1eb96efed107f2fe`.
- Environment: Debian GNU/Linux 13 (trixie); Linux 6.18.64; x86_64; AMD EPYC 9V74; five visible CPUs; 6,090,644 kB visible memory.
- Toolchain: latexmk 4.86; pdfTeX 1.40.26 (TeX Live 2025/dev); Big BibTeX 0.99d-x4.02.
- Main PDF: 25 A4 pages, 380,145 bytes; SHA-256 `8e4c8b5387a1736a5787b734b1f18d51d4b0d3b418be151db47ea2ad6719bfee`.
- Supplement PDF: 48 A4 pages, 501,764 bytes; SHA-256 `8bb0733a0f9b100e4c75251291b5706523ce6e78fbb9f26623ec0cb5e0fc7f9b`.
- Main log SHA-256: `30296d4294c3216f902b8ed383a1568cdc087e9c51044e225cd74717515fcb62`.
- Supplement log SHA-256: `3e38603e5b5b803f59ecfd736fbf85192ec8fb8fc93d1b6430048c83322b8f95`.
- Supplement TeX SHA-256: `3e61c8c75a4dc75b39b533674f6fa37fbd597b65ca3d4017778efdc0a8729c49`.
- Bibliography SHA-256: `ba15e53075af1e84f90e4427779ff774656c16271dba002a4081f19dfc7ce83e`.
- Final main log: zero unresolved references/citations and zero layout warnings.
- Final supplementary log: zero unresolved references/citations; eight underfull/overfull box warnings and one existing hyperref bookmark warning.
- Extracted PDF text: zero `??` or `[?]` markers. All fonts embedded.
- Main manuscript pages 20–22 visually inspected; no clipping or table overflow.

## Central CI status

- Prior Central CI run [48567997850](https://github.com/lm846802297-bit/high-energy-theory-research/actions/runs/48567997850) succeeded on prior PR #35 head `7f21fe91832ed71da94fc122004ff445a4cc29a6`, before the current proof and citation corrections.
- The corrected source commit is `00e6e6a3a808c5453986c565468d5bd8edb74178`. A new Central CI run is pending merge of this stacked PR into PR #35; the updated PR #35 head will then be validated.

The machine-readable record is `MANUSCRIPT_INTEGRATION_BUILD.json`.