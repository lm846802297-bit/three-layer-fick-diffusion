# Stage 5 manuscript integration record

## Source lineage

- Base manuscript PR: #35 (`submission-readiness-review-2026-12-09`).
- Base manuscript head before this correction: `7f21fe91832ed71da94fc122004ff445a4cc29a6`.
- Stage 5 research/data commit: `7ce2c39b2f13ed22a13bf2a63ddfa26bbf9376aa`.
- Verified archive-restoration commit: `2a3620d687a689556b78e0d7ae98808e84b90e8d`.
- Corrected manuscript source commit: `00e6e6a3a808c5453986c565468d5bd8edb74178`.
- PR #35 head validated by Central CI: `e8e83ecbb95af0950a50d49928a658af92d6e9d4`.
- Main TeX Git blob: `1674df92271e6daed4d297eb1eb96efed107f2fe` (matches local `git hash-object`).
- Main TeX SHA-256: `73e2b97ba0afb4dd6908abe86a59ad0518729cf1e2689374e8d4d7efc187b42c`.

## Corrections made after review

1. **Strictness statement corrected.** The left-endpoint event proves strict increases only for `A_L` and total capture `C` under increasing `kappa_L`; `A_R` is nonincreasing. The right-endpoint event proves strict increases of `A_R` and `C` under increasing `kappa_R`; `A_L` is nonincreasing. The allocation shares are strictly monotone.
2. **Pareto proof completed.** Added the projection contradiction excluding an interior point dominating a Pareto-edge point.
3. **Threshold precision corrected.** The 40% capture-floor transition times are defined by the exact endpoint equations and reported as numerical estimates `t_1 ≈ 0.09299`, `t_2 ≈ 0.11560`. The equality case `t=t_2` remains active; the floor is strictly slack only for `t>t_2`.
4. **Archive references updated.** The manuscript links the recovered original 55% archive and corrected v2 archive at the archive-restoration commit. V2 is the canonical reproduction reference; the original remains for historical provenance.

## Static checks

- 44 unique labels; no duplicates.
- All TeX environments balanced.
- Unescaped brace balance is zero.
- Theorem, table, and bibliography references resolve.
- Stage 5 numerical results and validation metrics are unchanged; no calculations were rerun.

## Local exact-source build: PASSED

- Local main TeX Git blob SHA-1 exactly matches GitHub blob `1674df92271e6daed4d297eb1eb96efed107f2fe`.
- Environment: Debian GNU/Linux 13 (trixie); Linux 6.18.64; x86_64; AMD EPYC 9V74; five visible CPUs; 6,090,644 kB visible memory.
- Toolchain: latexmk 4.86; pdfTeX 1.40.26 (TeX Live 2025/dev); Big BibTeX 0.99d-x4.02.
- Main PDF: 25 A4 pages, 380,145 bytes; SHA-256 `8e4c8b5387a1736a5787b734b1f18d51d4b0d3b418be151db47ea2ad6719bfee`.
- Supplement PDF: 48 A4 pages, 501,764 bytes; SHA-256 `8bb0733a0f9b100e4c75251291b5706523ce6e78fbb9f26623ec0cb5e0fc7f9b`.
- Main log SHA-256: `30296d4294c3216f902b8ed383a1568cdc087e9c51044e225cd74717515fcb62`.
- Supplement log SHA-256: `3e38603e5b5b803f59ecfd736fbf85192ec8fb8fc93d1b6430048c83322b8f95`.
- Main final log: zero unresolved references/citations and zero layout warnings.
- Supplement final log: zero unresolved references/citations; eight existing underfull/overfull box warnings and one existing hyperref bookmark warning.
- Extracted PDF text: zero `??` or `[?]` markers. All fonts embedded.
- Main manuscript pages 20–22 visually inspected; no clipping or table overflow.

## Independent Central CI: PASSED

- Run [48586439812](https://github.com/lm846802297-bit/high-energy-theory-research/actions/runs/48586439812) completed successfully for source head `e8e83ecbb95af0950a50d49928a658af92d6e9d4`.
- All three jobs (`validate`, `run`, `report`) passed; total run duration 77.037 seconds.
- CI environment: Python 3.12.3; Linux 7.0.0-1020-azure; x86_64.
- Main PDF: 25 pages, 380,137 bytes; SHA-256 `c38f764a71d2a970b1752ed9d0cfa75e03ec614a8882a18070e5ca73ccae7057`.
- Supplement PDF: 48 pages, 501,755 bytes; SHA-256 `36e29be4fa90496e67c8d6f849cf1582b2e301c5b67f09f02452d51ee1a023a2`.
- CI artifact ZIP SHA-256: `e0554aaae33645e43312bac87da45263b6043d825437ef44d916d7a51847c6ab`.
- Both CI PDFs have embedded fonts and no unresolved text markers. Final LaTeX passes resolve all references and citations. The Supplementary Material retains its existing minor layout and bookmark warnings.

The machine-readable record is `MANUSCRIPT_INTEGRATION_BUILD.json`.