# Robin Diffusion Research Archive Standard

**Status: adopted project-wide standard**  
**Effective date: 2026-12-10**  
**Applies to:** all future calculations, numerical studies, manuscript revisions, figures, and submission freezes in this repository.

## 1. Required archive structure

Each completed research stage must have a dedicated, human-readable directory:

- \`research/physical-sensitivity/stage1-physical-observables/\`
- \`research/physical-sensitivity/stage2-parameter-sensitivity/\`
- \`research/physical-sensitivity/stage3-hf-duhamel/\`
- \`research/physical-sensitivity/stage3-manuscript-freeze/\`
- \`research/physical-sensitivity/stage4-pareto-design/\`

New stages follow the same pattern: \`stageN-short-description/\`.

Each stage directory must contain the **unpacked original files** and the original ZIP archive. Preserve the archive's internal directory structure. Do not replace the unpacked tree with a ZIP-only upload, a report-only upload, or a summary-only upload.

## 2. Required content

Preserve, when produced:

1. Exact source code used for the run.
2. Exact input files and parameter configuration.
3. Native numerical outputs (JSON, CSV, HDF5, NPZ, binary solver output, etc.).
4. Plotting source and generated figures (PNG, SVG, PDF).
5. Human-readable audit/report and run logs.
6. Runtime environment, hardware, package versions, and numerical settings.
7. Source revision and input/output fingerprints.
8. Original ZIP archive and its SHA-256.
9. A stage-local \`MANIFEST.json\` and \`SHA256SUMS\`.

Do not regenerate or silently replace native outputs when the original result is available. Preserve original files byte-for-byte. Any corrected or rerun result receives a new versioned file or a new stage record; retain the historical result and explain the relationship.

## 3. Mandatory verification before marking a stage archived

A stage is **GitHub-archived** only after all checks pass:

- [ ] Original ZIP exists in the repository.
- [ ] Every file in the ZIP has been extracted into the matching stage directory.
- [ ] Archive entry count and extracted file count agree (directory entries are not counted as files).
- [ ] Every extracted file has been compared byte-for-byte or by SHA-256 against its source.
- [ ] The archive ZIP SHA-256 is recorded.
- [ ] Stage-local manifest records source commit, inputs, environment, hardware, parameters, outputs, and hashes.
- [ ] GitHub tree listing confirms every expected path exists.
- [ ] Selected files have been read back from GitHub and their hashes verified.
- [ ] A top-level index links to the stage and its manifest.

A local extraction, a GitHub Actions artifact, a workflow log, or a local ZIP is **not** a GitHub repository archive. Never report one as such.

## 4. Repository index

Maintain these top-level files under \`research/physical-sensitivity/\`:

- \`ARCHIVE_STANDARD.md\`: this policy.
- \`MASTER_MANIFEST.json\`: stage index, archive state, source revisions, counts, and checksums.
- \`README.md\`: navigation links and current research status.

Every stage has its own \`README.md\`, \`MANIFEST.json\`, and \`SHA256SUMS\`.

The master manifest must distinguish at least these states:

- \`LOCAL_ONLY\`: material exists in the working environment but not in the repository.
- \`PARTIALLY_ARCHIVED\`: some files are in GitHub, but one or more required files or verification checks are missing.
- \`GITHUB_ARCHIVED_UNVERIFIED\`: all expected paths are present but read-back hash verification is incomplete.
- \`GITHUB_ARCHIVED_VERIFIED\`: every mandatory check above has passed.

## 5. Git and manuscript workflow

- Archive research on a dedicated branch; do not write directly to \`main\`.
- Keep manuscript TeX, data, plotting source, and generated presentation outputs as distinct layers.
- When a research result is accepted, update the manuscript source and rebuild the complete manuscript before calling the paper update complete.
- Preserve each completed manuscript freeze with exact source, PDF, logs, visual checks, and hashes.
- Open or update a PR for review. Merge into \`main\` only after review and required checks pass.
- Before starting new work, search the repository and master manifest for existing inputs, source fingerprints, and results to prevent duplicate computation.

## 6. File size and binary assets

Prefer ordinary Git files for source, text, JSON, CSV, and small figures. For large binary data, use Git LFS or a repository-supported upload workflow that stores the actual binary object and leaves a verifiable pointer in Git. A pointer alone is not a complete archive: verify that the binary can be downloaded and its SHA-256 matches the manifest.

If the available upload route cannot transfer the binary bytes, record the precise gap as \`PARTIALLY_ARCHIVED\`; do not downgrade the verification criteria.

## 7. Completion rule

The word **archived** without qualification means \`GITHUB_ARCHIVED_VERIFIED\`. If any required item is missing, state exactly what remains and keep the stage open. Do not begin the next computational stage when the previous stage's required archive transfer is still outstanding, unless the user explicitly changes priority.
