# Stage 5 manuscript integration record

## Source lineage

- Base manuscript PR: #35 (submission-readiness-review-2026-12-09).
- Exact base commit: e51382f96f8eb6b44032b49009b52cc1b181dd9d.
- Base main-manuscript Git blob: 57af4d74b88444428ca25093325525a1b5278159.
- Stage 5 research/data commit: 7ce2c39b2f13ed22a13bf2a63ddfa26bbf9376aa.
- Integrated main-manuscript Git blob: 6ec61c5a2029b079153a43e870ee37c5c2eb3ed3.
- Integrated branch commit built and checked: 4c7ba8cf861d171d39adf6979851d4e8bad263fe.

## Integrated content

The Stage 5 result is inserted as a subsubsection of Section 13, under the existing Finite-time observables and transport design discussion. The insertion adds:
- the all-positive-time Pareto frontier theorem for the fixed three-layer geometry and Robin-rate rectangle;
- the 40% total-capture-floor problem and its two active-constraint transition times;
- the 55% left-share-floor problem and five operation-time design points;
- the independent spatial-validation summary;
- the exact Stage 5 data/provenance commit reference.

The abstract and Introduction now mention the Pareto-design result. The manuscript structure and existing theorem sections are retained.

## Static source checks

- 44 unique label declarations; no duplicate labels.
- All begin/end environment counts balance.
- Unescaped brace balance is zero.
- New theorem and table labels are present.
- Stage 5 values and validation metrics are taken from the archived native outputs and validation records.

## Build status: PASSED

The exact integrated source was built locally and independently by Central CI.

### Local build

- Environment: Debian GNU/Linux 13.3; Linux 6.18.64; x86_64; AMD EPYC 9V74; five visible CPUs; 6,090,644 kB visible memory.
- Toolchain: latexmk 4.86; pdfTeX 1.40.26 (TeX Live 2025/dev); BibTeX-compatible bibtex8 0.99d-x4.02.
- Main PDF: 24 A4 pages, 373,837 bytes, SHA-256 fd8f6837437baf6f38cab1e9c0b8e3b06330d52cf5d94847e1678240aaac5a75.
- Supplement PDF: 48 A4 pages, 501,764 bytes, SHA-256 b4ca85d19e984df9ca534b7d6e56a7ea8d50a689a45a99e5d4b76517c611bfcd.

### Independent Central CI

- Run 48550364552 (success), exact source commit 4c7ba8cf861d171d39adf6979851d4e8bad263fe.
- Environment: Python 3.12.3; Linux 7.0.0-1020-azure; x86_64; latexmk 4.83; pdfTeX 1.40.25 (TeX Live 2023/Debian); BibTeX 0.99d.
- Main PDF: 24 pages, 373,827 bytes, SHA-256 4982a56dfffe697e69aaa59c81171e2bb5fea8f712de70669590380ceee447b0.
- Supplement PDF: 48 pages, 501,755 bytes, SHA-256 3114780539d4cd142bacb5560e730845060def6e34a823b0cb3ffa10058bcd8a.
- Artifact ZIP SHA-256: f97d726fc64eb381a514979e114445fd41ba426a998fb60e1c993c7c96089465.

### Acceptance checks

- Both build systems exit successfully.
- Final-pass main and supplementary logs have zero unresolved references/citations.
- Extracted main and supplementary PDF text contains zero ?? and zero [?] markers.
- All fonts are embedded in both PDFs.
- Main manuscript final log has no layout warnings.
- The unchanged Supplementary Material retains eight existing small underfull/overfull box warnings and one hyperref bookmark-string warning; these are outside the inserted Stage 5 section.
- Main manuscript pages 20--22 were rendered and visually inspected. The Pareto theorem, transition-time equations, and both design tables are legible, with no clipping or table overflow.

The machine-readable record is MANUSCRIPT_INTEGRATION_BUILD.json.