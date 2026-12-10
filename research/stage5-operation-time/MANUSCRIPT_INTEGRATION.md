# Stage 5 manuscript integration record

## Source lineage

- Base manuscript PR: #35 (`submission-readiness-review-2026-12-09`).
- Exact base commit: `e51382f96f8eb6b44032b49009b52cc1b181dd9d`.
- Stage 5 research/data commit: `7ce2c39b2f13ed22a13bf2a63ddfa26bbf9376aa`.
- Corrected manuscript integration commit: `f250555965638c703f71d53d757fa744fb0dc217`.
- Main TeX Git blob: `c3fcca884fb022d6772a9d5cc683ccf04e9811ca`.
- Main TeX SHA-256: `80d6804fd15a8feb30b83fc2f9bf70b53a373f3b87c55f308851597be88f3541`.

## Corrections made after review

1. Expanded the all-time Pareto proof: fixed the reflecting diffusion through its Neumann Dirichlet form; normalized endpoint local times by Revuz measures `delta_0` and `delta_1`; defined independent unit-exponential thresholds and Robin killing clocks; stated pathwise outcome monotonicity; and supplied positive-probability strictness events.
2. Corrected the capture-floor endpoint classification: the floor is active at both endpoints `t_1` and `t_2`, and is strictly slack only for `t > t_2`.
3. Reconciled provenance: removed unreliable local PDF byte counts, recorded current PDF hashes, and distinguished the pre-correction Central CI run from the current local build.

## Static checks

- 44 unique labels; no duplicates.
- All TeX environments balanced.
- Unescaped brace balance is zero.
- The theorem and table labels resolve.
- Stage 5 numerical entries remain tied to the archived native results; no Stage 5 calculations were rerun.

## Current local exact-source build: PASSED

- Environment: Debian GNU/Linux 13 (trixie); Linux 6.18.64; x86_64; AMD EPYC 9V74; five visible CPUs; 6,090,644 kB visible memory.
- Toolchain: latexmk 4.86; pdfTeX 1.40.26 (TeX Live 2025/dev); BibTeX 0.99d-x4.02.
- Commands: `latexmk -C robin_capture_crossings.tex robin_capture_crossings_supplement.tex`; then `latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error robin_capture_crossings_supplement.tex`; then `latexmk -pdf -bibtex -interaction=nonstopmode -halt-on-error -file-line-error robin_capture_crossings.tex`.
- Main PDF: 24 A4 pages; SHA-256 `7c48b944ca769a83d435fccbbd6818fb8ff7e2df7bef7cfa775961bece8d6fb6`.
- Supplement PDF: 48 A4 pages; SHA-256 `ac70c34147f07f6f2f1aac33a42f67ddbf5063d3017f4e53d6c9538d963ca5f4`.
- Main log SHA-256: `8bafcbd5a3060291b5697df6e5c71bb2f0b2f587ba3387c7939ab4ba3e56dbbc`.
- Supplement log SHA-256: `ca3cc4614b614667eee43013af8c1213b2c178230e103834f7e089ec71a0dd79`.
- Main TeX SHA-256: `80d6804fd15a8feb30b83fc2f9bf70b53a373f3b87c55f308851597be88f3541`.
- Supplement TeX SHA-256: `3e61c8c75a4dc75b39b533674f6fa37fbd597b65ca3d4017778efdc0a8729c49`.
- Bibliography SHA-256: `ba15e53075af1e84f90e4427779ff774656c16271dba002a4081f19dfc7ce83e`.
- Final main log: zero unresolved references/citations and zero layout warnings.
- Final supplementary log: zero unresolved references/citations; eight underfull/overfull box warnings and one existing hyperref bookmark warning.
- Extracted PDF text: zero `??` or `[?]` markers. All fonts embedded.
- Main manuscript pages 20--23 visually inspected; no clipping or table overflow.

## Central CI status

- Pre-correction Central CI run [48553038866](https://github.com/lm846802297-bit/high-energy-theory-research/actions/runs/48553038866) successfully built source commit `4a117d91c3d8c7df9cfd5de95cd4a4ac95bfd4a7` before the local-time proof expansion and endpoint correction.
- The current corrected commit is `f250555965638c703f71d53d757fa744fb0dc217`. A new Central CI run has not been triggered because PR #40 targets PR #35's branch, while the Central CI PR-signal workflow is configured for PRs targeting `main`.
- After PR #35 is merged and PR #40 is retargeted to `main`, the corrected exact source should receive a fresh Central CI run before merge.

The machine-readable record is `MANUSCRIPT_INTEGRATION_BUILD.json`.