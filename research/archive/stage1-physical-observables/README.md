# Stage 1 — Physical observables

- **Archive state:** `PARTIALLY_ARCHIVED`
- **Bundle type:** generated research freeze bundle (not an original third-party archive)
- **Original ZIP filename:** `robin_physical_observables_stage1_2026-12-10.zip`
- **Original ZIP size:** 848614 bytes
- **Original ZIP SHA-256:** `65121394069e95071854738767a43615f12491d8bf8f0fedce8c30e58ddc1759`
- **Local extracted file count:** 16
- **Local extracted bytes:** 1567614
- **Local extraction root:** `/mnt/data/robin_github_unpacked/stage1_physical_observables`
- **Local inventory:** [`SHA256SUMS`](SHA256SUMS) in the migration evidence record

## Scope

Three-crossing, equal-resistance one-crossing, and late-triple physical observables; numerical tables, figures, plotting source, run output and audit.

## Reproduction and provenance

The source ZIP was checked with `unzip -t`; all entries passed. The extracted file count and per-file SHA-256 values were computed from the local extracted tree. The ZIP entry paths were compared with extracted relative paths and matched exactly.

## GitHub migration status

The stage metadata is being committed to this migration branch. The original ZIP and all extracted file bytes have not yet been transferred into the GitHub repository. Therefore the stage remains `PARTIALLY_ARCHIVED`. Do not treat this README or the local inventory as proof of remote archival.

## Required remaining checks

- [ ] Commit the original generated ZIP to this stage directory.
- [ ] Commit every file under `extracted/`, preserving relative paths and bytes.
- [ ] Commit stage-local `SHA256SUMS` and complete `MANIFEST.json`.
- [ ] Read the ZIP and every extracted file back from GitHub and verify SHA-256.
