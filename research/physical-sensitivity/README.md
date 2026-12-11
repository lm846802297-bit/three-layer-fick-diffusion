# Robin Diffusion: Research Archive

This directory stores the physical-observables and physical-sensitivity source mirrors, reports, summary tables, and reconstruction manifests for the three-layer Fick--Robin project.

## Canonical historical archive

The complete five-stage archive is stored in **[research/archive](../archive/README.md)**. Its authoritative index is [research/archive/MASTER_MANIFEST.json](../archive/MASTER_MANIFEST.json).

**Status: GITHUB_ARCHIVED_VERIFIED**

PR #38 merged the five original ZIP bundles and all 85 extracted files into main. The canonical archive records:

- 5/5 original ZIP SHA-256 values matched.
- 5/5 ZIP integrity and archive/extraction path checks passed.
- 85/85 extracted-file SHA-256 records passed.
- 90/90 GitHub objects (five ZIPs plus 85 extracted files) passed remote read-back.
- Payload commit: a91ab1676d425ac0b972b36e24520cc18532224a.
- Final verification commit: c279eae582ec02d306d8a999b554be5099824ea5.
- PR #38 merge commit: e13515d6332970cbd04044730e9d29a0cab04408.

The original archives are retained unchanged. The Stage 3 manuscript-freeze archive preserves the earlier checksum inventory and the reconciled inventory; the two differing PDF digests are documented in the canonical master manifest.

## Contents of this directory

The physical-sensitivity reconstruction branch contributes 30 selected files: source scripts, audit reports, input/output summaries, CSV tables, stage manifests, and checksum records. The physical-observables reconstruction branch contributes 4 selected files. All 34 mirror paths were compared with their source-branch Git blob IDs and matched with zero mismatches.

These selected source mirrors complement the canonical archive; they do not replace or duplicate its full extracted trees.

## Archive policy

Read [ARCHIVE_STANDARD.md](ARCHIVE_STANDARD.md). The project-wide policy requires exact source and input fingerprints, native numerical outputs, runtime and hardware metadata, stage-local manifests, SHA-256 ledgers, and remote read-back verification.

## Current source branches

- physical-sensitivity-reconstruction-2026-12-10: selected physical-sensitivity source and audit records.
- physical-observables-reconstruction-2026-12-10: physical-observables reconstruction.
- integration/physical-sensitivity-archive-2026-12-11: integrated source-mirror and manuscript-freeze documentation, subsequently merged through PR #55.

The manuscript source remains separately frozen in manuscript/. The canonical historical research archive is under research/archive/.
