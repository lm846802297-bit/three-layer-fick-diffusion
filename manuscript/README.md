# Manuscript package

## Scope

This manuscript combines:
1. exactly one simple capture-order reversal at the equal-resistance central benchmark;
2. an at-most-two-crossings theorem uniform over the explicit six-dimensional Q1 parameter enclosure.

It is the three-layer Fick--Robin paper prepared for *Journal of Physics A: Mathematical and Theoretical*. It is separate from the submitted Journal of Statistical Physics manuscript.

## Source files

- robin_capture_crossings.tex — main manuscript.
- robin_capture_crossings_supplement.tex — spectral derivations, interval certificates, Q1 robustness proof, and provenance.
- robin_capture_crossings.bib — bibliography.
- ../research/Q1_RESEARCH_SYNTHESIS_AND_PAPER_MAP_2026-12-08.md — research map and claim-to-evidence ledger.

## Build

From this directory, with a TeX Live installation containing amsmath, amssymb, mathtools, natbib, booktabs, array, mathrsfs, hyperref, and microtype:

\`\`\`sh
latexmk -pdf -interaction=nonstopmode -halt-on-error robin_capture_crossings.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error robin_capture_crossings_supplement.tex
\`\`\`

The bibliography is handled by latexmk/BibTeX. The main manuscript and Supplementary Material are separate PDF targets.

## Reproducibility

The Q1 raw panel arrays and short-time replay archive are retained in the companion research reproducibility bundle. The research synthesis file records all fixed numerical claims, source/input/output hashes, and the independent-review replay status.

The manuscript source has been assembled and structurally checked for balanced environments, braces, duplicate labels, unresolved equation references, and missing bibliography keys. A complete local TeX compilation and PDF inspection remain to be run before submission freeze.
