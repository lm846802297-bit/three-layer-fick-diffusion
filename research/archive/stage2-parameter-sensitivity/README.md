# Stage 2 — Physical parameter sensitivity

- **Archive state:** `PARTIALLY_ARCHIVED`
- **Bundle type:** generated research freeze bundle (not an original third-party archive)
- **Original ZIP filename:** `robin_stage2_parameter_sensitivity_2026-12-10.zip`
- **Original ZIP size:** 220055 bytes
- **Original ZIP SHA-256:** `263b86755819d85516bbf7b743dd1c50624a465a2ec39ab94ac50f63a417ddb9`
- **Local extracted file count:** 14
- **Local extracted bytes:** 291620
- **Local extraction root:** `/mnt/data/robin_github_unpacked/stage2_parameter_sensitivity`
- **Local inventory:** [`SHA256SUMS`](SHA256SUMS) in the migration evidence record

## Scope

Six-parameter finite-time and crossing-time elasticities, implicit-root cross-check, native results, plots, source and audit.

## Reproduction and provenance

The source ZIP was checked with `unzip -t`; all entries passed. The extracted file count and per-file SHA-256 values were computed from the local extracted tree. The ZIP entry paths were compared with extracted relative paths and matched exactly.

## GitHub migration status

The stage metadata is being committed to this migration branch. The original ZIP and all extracted file bytes have not yet been transferred into the GitHub repository. Therefore the stage remains `PARTIALLY_ARCHIVED`. Do not treat this README or the local inventory as proof of remote archival.

## Required remaining checks

- [ ] Commit the original generated ZIP to this stage directory.
- [ ] Commit every file under `extracted/`, preserving relative paths and bytes.
- [ ] Commit stage-local `SHA256SUMS` and complete `MANIFEST.json`.
- [ ] Read the ZIP and every extracted file back from GitHub and verify SHA-256.
