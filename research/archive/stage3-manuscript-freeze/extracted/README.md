# Robin diffusion — HF/Duhamel integrated manuscript build

Exact source revision: `4bd93312764d35f7ff0b9a6cf3b1e0d24bb19b29`
Branch: `physical-sensitivity-reconstruction-2026-12-10`
Repository: https://github.com/lm846802297-bit/three-layer-fick-diffusion

## Contents

- `source/`: exact main TeX, supplementary TeX, bibliography, and the source-export SHA-256 ledger.
- `robin_capture_crossings.pdf`: rebuilt main manuscript.
- `robin_capture_crossings_supplement.pdf`: rebuilt supplementary material.
- `build-logs/`: exact build logs, including the separate BibTeX invocation.
- `visual-checks/`: inspected manuscript and supplementary pages.
- `BUILD_MANIFEST.json`: source commit, blob IDs, build environment, validation results, and output hashes.
- `SHA256SUMS`: integrity ledger for all files in this package other than this ledger and the outer ZIP.

## Reproduction

Run in this order from `source/`:

1. `latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error robin_capture_crossings_supplement.tex`
2. `pdflatex -interaction=nonstopmode -halt-on-error -file-line-error robin_capture_crossings.tex`
3. `bibtex.original robin_capture_crossings.aux` (or a working BibTeX 0.99d executable)
4. `latexmk -pdf -nobibtex -interaction=nonstopmode -halt-on-error -file-line-error robin_capture_crossings.tex`

The supplement is built first so the main paper's `xr-hyper` references resolve against its `.aux` file.

## Acceptance result

- Main manuscript: 22 A4 pages; 0 unresolved citations/references; no LaTeX errors.
- Supplement: 50 A4 pages; 0 unresolved references; no LaTeX errors.
- All PDF fonts embedded.
- Main log: no warnings in the final `.log`.
- Supplement log: one existing `hyperref` PDF-string Unicode warning; five overfull and three underfull boxes.
- New moving-interface Duhamel matrix element is explicit: `V_mn^(z)=q_m(z)q_n(z)(1/D_2-1/D_1)`.

The build is local on Debian 13 / x86_64. The research branch and `main` remain separate; this package does not merge or modify the submission PR.
