# Project-local archive profile: three-layer Fick diffusion

This file maps the central [Calculation-result archival policy](https://github.com/lm846802297-bit/high-energy-theory-research/blob/67e50b699859523b55ec512814e01118eeefee7d/docs/CALCULATION_RESULT_ARCHIVAL_POLICY.zh-CN.md) to this repository's research layout. The central policy is authoritative for shared minimum requirements; this profile defines only project-local paths and handling.

## Canonical locations

- Research-stage source, inputs, native outputs, logs, and audit records: \`research/<topic>/<stage-id>/\`.
- Manuscript source: \`manuscript/\`.
- Stage entry point: \`research/<topic>/<stage-id>/README.md\`.
- Stage manifest: \`research/<topic>/<stage-id>/MANIFEST.json\`.
- Per-file hashes: \`research/<topic>/<stage-id>/SHA256SUMS\`.
- Original received archive: \`research/<topic>/<stage-id>/source-bundle.zip\`.
- Extracted contents: \`research/<topic>/<stage-id>/extracted/\`.
- Project-level index: \`research/INDEX.md\` or the relevant topic-level README.

Existing project paths may remain canonical where they already contain complete and traceable records. New work must use the stage layout or provide an equivalent explicit mapping in its manifest.

## Original archive versus generated freeze bundle

Historical ZIPs produced by a research workflow or assembled from already existing files are **generated freeze bundles**, not original received archives. Record their kind accurately in the manifest. Do not relabel them as original source archives.

For future handoffs received as ZIP/TAR, preserve the exact received bytes and hash, then extract the complete file tree without altering file bytes. Commit both the received archive and extracted files when storage and licensing permit. If the exact original archive is no longer available, record that fact and the best available source provenance; do not manufacture an original-archive identity.

## Project-specific content to retain

Each stage should preserve, as applicable:

- transfer-matrix or spectral calculation source;
- exact benchmark/input parameters and source-data hashes;
- native numerical outputs in JSON/CSV or tool-native formats;
- plotting source, configuration, and frozen figures when they are manuscript deliverables;
- logs, convergence studies, error estimates, independent checks, and physical interpretation;
- manuscript TeX/PDF snapshot and build logs for a frozen manuscript stage;
- environment, CPU/hardware, runtime, package versions, command lines, and source commit.

Do not replace native data or source with a PDF-only or ZIP-only bundle. Keep scientific validation status separate from archival status.

## Acceptance rule

Use the four central archive states exactly:

- \`LOCAL_ONLY\`
- \`PARTIALLY_ARCHIVED\`
- \`GITHUB_ARCHIVED_UNVERIFIED\`
- \`GITHUB_ARCHIVED_VERIFIED\`

Only the last state may be reported as unqualified “archived”. A stage becomes verified only after the expected tree is present in GitHub and the archive and extracted-file hashes have been checked from remote retrieval.

## Historical project migration

When migrating historical stage bundles into the repository, preserve existing stage identities and source commits. Reuse already committed native source/results where their hashes match; do not duplicate or recompute them merely to satisfy the new directory layout. Add a navigation record mapping old canonical paths to the new stage index. Keep every historical result immutable.
