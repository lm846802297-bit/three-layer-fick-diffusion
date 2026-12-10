# Stage 5 manuscript integration record

## Source lineage

- Base manuscript PR: #35 (`submission-readiness-review-2026-12-09`).
- Exact base commit: `e51382f96f8eb6b44032b49009b52cc1b181dd9d`.
- Stage 5 research/data commit: `7ce2c39b2f13ed22a13bf2a63ddfa26bbf9376aa`.
- Current corrected manuscript source commit: `04235295f47d149cd82b6cfdabf805775cc372e6`.
- Main TeX Git blob: `581f9c1ffe3492ce2e447e746a7acc8d403961f8` (matches the local source's `git hash-object`).
- Main TeX SHA-256: `fb5b3794a03b3576774902994ebd2db595f02284efa3341728819d330a0749cf`.

## Corrections made after review

1. Expanded the all-time Pareto proof: fixed the reflecting diffusion through its Neumann Dirichlet form; normalized endpoint local times by Revuz measures `delta_0` and `delta_1`; defined independent unit-exponential thresholds and Robin killing clocks; stated pathwise outcome monotonicity; and supplied positive-probability strictness events.
2. Corrected the capture-floor endpoint classification: the floor is active at both endpoints `t_1` and `t_2`, and is strictly slack only for `t > t_2`.
3. Reconciled provenance: removed unreliable local PDF byte counts, recorded current PDF hashes, and distinguished the pre-correction Central CI run from the current local build.
4. Clarified the interface operator statement: the form domain enforces continuity of the state, while the associated generator satisfies the diffusive-flux transmission condition.

## Static checks

- 44 unique labels; no duplicates.
- All TeX environments balanced.
- Unescaped brace balance is zero.
- The theorem and table labels resolve.
- Stage 5 numerical entries remain tied to the archived native results; no Stage 5 calculations were rerun.

## Current local exact-source build: PASSED

- The local main TeX Git blob SHA-1 exactly matches the GitHub source blob `581f9c1ffe3492ce2e447e746a7acc8d403961f8`.
- Environment: Debian GNU/Linux 13 (trixie); Linux 6.18.64; x86_64; AMD EPYC 9V74; five visible CPUs; 6,090,644 kB visible memory.
- Toolchain: latexmk 4.86; pdfTeX 1.40.26 (TeX Live 2025/dev); BibTeX 0.99d-x4.02.
- Main PDF: 25 A4 pages; SHA-256 `5fbb3c1f5fd3da62113b00fd6630fac40bee6f40e218b17532947234806c386e`.
- Supplement PDF: 48 A4 pages; SHA-256 `27fc9841648e700a8c25e5a2a9dc42bfefeb2792fcc04ca0dd9a11e4d257ee1b`.
- Main log SHA-256: `e0477c8156782e8e7a1b43039348dcf603a1aeb4025d9aff8e8881615510a5b1`.
- Supplement log SHA-256: `36e5f2d1e92dc0b8e073e0c978afa2e5518f9b9008b3ec53f00ec7f9bae4b11a`.
- Main TeX SHA-256: `fb5b3794a03b3576774902994ebd2db595f02284efa3341728819d330a0749cf`.
- Supplement TeX SHA-256: `3e61c8c75a4dc75b39b533674f6fa37fbd597b65ca3d4017778efdc0a8729c49`.
- Bibliography SHA-256: `ba15e53075af1e84f90e4427779ff774656c16271dba002a4081f19dfc7ce83e`.
- Final main log: zero unresolved references/citations and zero layout warnings.
- Final supplementary log: zero unresolved references/citations; eight underfull/overfull box warnings and one existing hyperref bookmark warning.
- Extracted PDF text: zero `??` or `[?]` markers. All fonts embedded.
- Main manuscript pages 20--25 visually inspected; no clipping or table overflow.

## Central CI status

- Pre-correction Central CI run [48553038866](https://github.com/lm846802297-bit/high-energy-theory-research/actions/runs/48553038866) successfully built source commit `4a117d91c3d8c7df9cfd5de95cd4a4ac95bfd4a7` before the local-time proof expansion and endpoint correction.
- The current corrected source commit is `04235295f47d149cd82b6cfdabf805775cc372e6`. A new Central CI run has not been triggered because PR #40 targets PR #35's branch, while the Central CI PR-signal workflow is configured for PRs targeting `main`.
- After PR #35 is merged and PR #40 is retargeted to `main`, the corrected exact source should receive a fresh Central CI run before merge.

The machine-readable record is `MANUSCRIPT_INTEGRATION_BUILD.json`.