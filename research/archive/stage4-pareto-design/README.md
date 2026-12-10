# Stage 4 — Pareto material design

- **Archive state:** `PARTIALLY_ARCHIVED`
- **Bundle type:** generated research freeze bundle (not an original third-party archive)
- **Original ZIP filename:** `robin_stage4_pareto_full_freeze_2026-12-10.zip`
- **Original ZIP size:** 1683800 bytes
- **Original ZIP SHA-256:** `4e6dd0eb48e09001e3a7f1469f4e66b3db8d2f331b0c6976e4dc10842c4a9c34`
- **Local extracted file count:** 27
- **Local extracted bytes:** 2209494
- **Local extraction root:** `/mnt/data/robin_github_unpacked/stage4_pareto_full_freeze`
- **Local inventory:** [`SHA256SUMS`](SHA256SUMS) in the migration evidence record

## Scope

Robin-rate Pareto frontier, constrained designs, tolerance data, plotting output, full manuscript freeze and build evidence.

## Reproduction and provenance

The source ZIP was checked with `unzip -t`; all entries passed. The extracted file count and per-file SHA-256 values were computed from the local extracted tree. The ZIP entry paths were compared with extracted relative paths and matched exactly.

## GitHub migration status

The stage metadata is being committed to this migration branch. The original ZIP and all extracted file bytes have not yet been transferred into the GitHub repository. Therefore the stage remains `PARTIALLY_ARCHIVED`. Do not treat this README or the local inventory as proof of remote archival.

## Required remaining checks

- [ ] Commit the original generated ZIP to this stage directory.
- [ ] Commit every file under `extracted/`, preserving relative paths and bytes.
- [ ] Commit stage-local `SHA256SUMS` and complete `MANIFEST.json`.
- [ ] Read the ZIP and every extracted file back from GitHub and verify SHA-256.
