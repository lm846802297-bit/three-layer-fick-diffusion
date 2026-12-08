# Manuscript package

## Paper identity

Crossing Geometry and Late-Time Spectral Cancellation in Three-Layer Fick--Robin Diffusion.

This JPA manuscript integrates:
1. exactly one simple crossing at the equal-resistance central benchmark;
2. the six-dimensional Q1 at-most-two-zero theorem, including tangencies;
3. the static-resistance one--two crossing transition and logarithmic late-root escape;
4. a finite-time three-crossing benchmark;
5. an early crossing plus two arbitrarily late reversals;
6. three reversals all occurring after any prescribed cutoff;
7. the general spectral-cancellation theorem and the two-layer obstruction.

The submitted Journal of Statistical Physics manuscript remains independent and unchanged.

## Submission files

- robin_capture_crossings.tex: integrated main manuscript.
- robin_capture_crossings_supplement.tex: integrated Supplementary Material.
- robin_capture_crossings.bib: bibliography.
- ../research/UNIFIED_CAPTURE_REVERSAL_THEORY_MAP_2026-12-08.md: authoritative theorem/evidence map.
- ../research/UNIFIED_CAPTURE_REVERSAL_PROVENANCE_2026-12-08.json: source and output provenance ledger.

## Build

From this directory:

    latexmk -pdf -interaction=nonstopmode -halt-on-error robin_capture_crossings.tex
    latexmk -pdf -interaction=nonstopmode -halt-on-error robin_capture_crossings_supplement.tex

The GitHub Actions workflow builds both PDFs on pull requests targeting main.

## Provenance policy

Previously certified Q1 and exact-one results are reused without recomputing spectral roots or interval panels. Late-pair and late-triple source/helper/output hashes are recorded. The finite-triple proof note is retained, while its original executable driver package still needs recovery. Historical runtime details absent from old outputs are explicitly marked as missing rather than reconstructed by inference.

## Review status

This is an integrated research draft. Full LaTeX compilation, PDF visual inspection, final citation/reference audit, and provenance recovery are submission gates. PR #10 remains the earlier Q1-only draft; PR #9 remains the separate Q1 evidence PR.
