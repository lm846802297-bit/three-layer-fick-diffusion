# Robin diffusion historical research archive

This directory tracks the 2026-12-10 historical research-stage migration under the central [Calculation-result archival policy](https://github.com/lm846802297-bit/high-energy-theory-research/blob/67e50b699859523b55ec512814e01118eeefee7d/docs/CALCULATION_RESULT_ARCHIVAL_POLICY.md).

## Stage index

| Stage | Local ZIP SHA-256 | ZIP files | Extracted files | Extracted bytes | GitHub state |
|---|---|---:|---:|---:|---|
| [Stage 1 — Physical observables](stage1-physical-observables/README.md) | `65121394069e95071854738767a43615f12491d8bf8f0fedce8c30e58ddc1759` | 16 | 16 | 1,567,614 | GITHUB_ARCHIVED_VERIFIED |
| [Stage 2 — Parameter sensitivity](stage2-parameter-sensitivity/README.md) | `263b86755819d85516bbf7b743dd1c50624a465a2ec39ab94ac50f63a417ddb9` | 14 | 14 | 291,620 | GITHUB_ARCHIVED_VERIFIED |
| [Stage 3A — HF/Duhamel](stage3-hf-duhamel/README.md) | `7f2330f0776d1a9f077664f2671fcbfb62bf62eb0e787c583b89484712de5509` | 10 | 10 | 172,489 | GITHUB_ARCHIVED_VERIFIED |
| [Stage 3B — Manuscript freeze](stage3-manuscript-freeze/README.md) | `4b6698b3e8902442121bd2e27041cb7010949f98d42a9a13c13c661207cd6482` | 18 | 18 | 2,053,086 | GITHUB_ARCHIVED_VERIFIED |
| [Stage 4 — Pareto design](stage4-pareto-design/README.md) | `4e6dd0eb48e09001e3a7f1469f4e66b3db8d2f331b0c6976e4dc10842c4a9c34` | 27 | 27 | 2,209,494 | GITHUB_ARCHIVED_VERIFIED |

## Migration totals

- Original generated ZIP bundles recovered locally: **5**.
- ZIP regular-file entries: **85**.
- Locally extracted files: **85**.
- Locally extracted bytes: **6,294,303**.
- Original ZIP bytes: **4,665,154**.
- All five ZIP integrity checks passed; archive entry paths match extracted relative paths.
- Stage-local SHA256SUMS files have been committed as inventories of the exact local extracted files.

[Read-back notes](UPLOAD_INSTRUCTIONS.md) describe how to check the archive.

## GitHub verification

All five original ZIPs and their 85 extracted files were independently fetched from GitHub and verified by SHA-256 at `a91ab1676d425ac0b972b36e24520cc18532224a`. Stage 3B reconciles two PDF entries against the unchanged ZIP; the earlier inventory is preserved in that stage. PR #38 was merged into `main` at `e13515d6332970cbd04044730e9d29a0cab04408` on 2026-12-10. The Stage 5 research PR #39 had previously merged at `a762a8bb42c16d83bd59501a6407cf4d5309e94b`.
