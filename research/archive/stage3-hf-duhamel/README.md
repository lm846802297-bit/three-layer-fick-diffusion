# Stage 3A — Hellmann–Feynman and Duhamel

- **Archive state:** `PARTIALLY_ARCHIVED`
- **Bundle type:** generated research freeze bundle (not an original third-party archive)
- **Original ZIP filename:** `robin_hf_duhamel_stage3_2026-12-10.zip`
- **Original ZIP size:** 136565 bytes
- **Original ZIP SHA-256:** `7f2330f0776d1a9f077664f2671fcbfb62bf62eb0e787c583b89484712de5509`
- **Local extracted file count:** 10
- **Local extracted bytes:** 172489
- **Local extraction root:** `/mnt/data/robin_github_unpacked/stage3_hf_duhamel`
- **Local inventory:** `LOCAL_SHA256SUMS_STAGE3_HF` in the migration evidence record

## Scope

HF spectral derivatives, Duhamel finite-time response, independent numerical checks, source, input, native JSON and TeX test.

## Reproduction and provenance

The source ZIP was checked with `unzip -t`; all entries passed. The extracted file count and per-file SHA-256 values were computed from the local extracted tree. The ZIP entry paths were compared with extracted relative paths and matched exactly.

## GitHub migration status

The stage metadata is being committed to this migration branch. The original ZIP and all extracted file bytes have not yet been transferred into the GitHub repository. Therefore the stage remains `PARTIALLY_ARCHIVED`. Do not treat this README or the local inventory as proof of remote archival.

## Required remaining checks

- [ ] Commit the original generated ZIP to this stage directory.
- [ ] Commit every file under `extracted/`, preserving relative paths and bytes.
- [ ] Commit stage-local `SHA256SUMS` and complete `MANIFEST.json`.
- [ ] Read the ZIP and every extracted file back from GitHub and verify SHA-256.
