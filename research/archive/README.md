# Robin diffusion historical research archive

This directory tracks the 2026-12-10 historical research-stage migration under the central [Calculation-result archival policy](https://github.com/lm846802297-bit/high-energy-theory-research/blob/67e50b699859523b55ec512814e01118eeefee7d/docs/CALCULATION_RESULT_ARCHIVAL_POLICY.md).

## Stage index

| Stage | Local ZIP SHA-256 | ZIP files | Extracted files | Extracted bytes | GitHub state |
|---|---|---:|---:|---:|---|
| [Stage 1 — Physical observables](stage1-physical-observables/README.md) | `65121394069e95071854738767a43615f12491d8bf8f0fedce8c30e58ddc1759` | 16 | 16 | 1,567,614 | PARTIALLY_ARCHIVED |
| [Stage 2 — Parameter sensitivity](stage2-parameter-sensitivity/README.md) | `263b86755819d85516bbf7b743dd1c50624a465a2ec39ab94ac50f63a417ddb9` | 14 | 14 | 291,620 | PARTIALLY_ARCHIVED |
| [Stage 3A — HF/Duhamel](stage3-hf-duhamel/README.md) | `7f2330f0776d1a9f077664f2671fcbfb62bf62eb0e787c583b89484712de5509` | 10 | 10 | 172,489 | PARTIALLY_ARCHIVED |
| [Stage 3B — Manuscript freeze](stage3-manuscript-freeze/README.md) | `4b6698b3e8902442121bd2e27041cb7010949f98d42a9a13c13c661207cd6482` | 18 | 18 | 2,185,039 | PARTIALLY_ARCHIVED |
| [Stage 4 — Pareto design](stage4-pareto-design/README.md) | `4e6dd0eb48e09001e3a7f1469f4e66b3db8d2f331b0c6976e4dc10842c4a9c34` | 27 | 27 | 2,209,494 | PARTIALLY_ARCHIVED |

## Migration totals

- Original generated ZIP bundles recovered locally: **5**.
- ZIP regular-file entries: **85**.
- Locally extracted files: **85**.
- Locally extracted bytes: **6,426,256**.
- Original ZIP bytes: **4,665,154**.
- All five ZIP integrity checks passed; archive entry paths match extracted relative paths.
- Stage-local SHA256SUMS files have been committed as inventories of the exact local extracted files.

[Binary transfer instructions](UPLOAD_INSTRUCTIONS.md) explain how to upload the exact ZIPs and extracted files from an authenticated local Git clone.

## Current state and outstanding transfer

**Overall state: PARTIALLY_ARCHIVED.** This branch currently contains the five stage READMEs, stage MANIFEST files, and stage SHA256SUMS inventories. The original ZIP bytes and the 85 extracted file contents have not yet all been committed to GitHub. Local hashes and an inventory document are not substitutes for the remote objects.

For each stage, the remaining actions are to upload its ZIP and every extracted file, then fetch the remote objects and verify their SHA-256 values. No stage is marked `GITHUB_ARCHIVED_VERIFIED`.

## Branch

`archive-historical-stages-2026-12-10`

This migration branch is based on the project main commit that already adopted the central archive standard. It does not alter the submission PR or main.
