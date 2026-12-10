# Stage 5 manuscript integration record

## Source lineage

- Base manuscript PR: #35 (submission-readiness-review-2026-12-09).
- Exact base commit: e51382f96f8eb6b44032b49009b52cc1b181dd9d.
- Base main-manuscript Git blob: 57af4d74b88444428ca25093325525a1b5278159.
- Stage 5 research/data commit: 7ce2c39b2f13ed22a13bf2a63ddfa26bbf9376aa.
- Integrated main-manuscript Git blob: 6ec61c5a2029b079153a43e870ee37c5c2eb3ed3.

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

## Build status

The previous 21-page / 47-page build fingerprints in PR #35 refer to the pre-integration manuscript source. They do not validate this integrated source.

A fresh exact-source LaTeX build, PDF text/reference checks, page inspection, environment capture, and PDF SHA-256 records remain pending. This integration is not marked build-verified until those checks are recorded.