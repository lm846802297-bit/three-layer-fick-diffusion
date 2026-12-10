# Stage 3B — Full manuscript freeze

- **Archive state:** `PARTIALLY_ARCHIVED`
- **Bundle type:** generated research freeze bundle (not an original third-party archive)
- **Original ZIP filename:** `robin_hf_duhamel_full_manuscript_freeze_2026-12-10.zip`
- **Original ZIP size:** 1776120 bytes
- **Original ZIP SHA-256:** `4b6698b3e8902442121bd2e27041cb7010949f98d42a9a13c13c661207cd6482`
- **Local extracted file count:** 18
- **Local extracted bytes:** 2185039
- **Local extraction root:** `/mnt/data/robin_github_unpacked/stage3_full_manuscript_freeze`
- **Local inventory:** `LOCAL_SHA256SUMS_STAGE3_MANUSCRIPT` in the migration evidence record

## Scope

Frozen main and supplementary PDFs, exact TeX/BibTeX sources, build logs, visual checks, build manifest and source export.

## Reproduction and provenance

The source ZIP was checked with `unzip -t`; all entries passed. The extracted file count and per-file SHA-256 values were computed from the local extracted tree. The ZIP entry paths were compared with extracted relative paths and matched exactly.

## GitHub migration status

The stage metadata is being committed to this migration branch. The original ZIP and all extracted file bytes have not yet been transferred into the GitHub repository. Therefore the stage remains `PARTIALLY_ARCHIVED`. Do not treat this README or the local inventory as proof of remote archival.

## Required remaining checks

- [ ] Commit the original generated ZIP to this stage directory.
- [ ] Commit every file under `extracted/`, preserving relative paths and bytes.
- [ ] Commit stage-local `SHA256SUMS` and complete `MANIFEST.json`.
- [ ] Read the ZIP and every extracted file back from GitHub and verify SHA-256.
