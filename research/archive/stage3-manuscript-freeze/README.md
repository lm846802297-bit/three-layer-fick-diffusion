# Stage 3B — Full manuscript freeze

- **Archive state:** `GITHUB_ARCHIVED_VERIFIED`
- **Bundle type:** generated research freeze bundle (not an original third-party archive)
- **Original ZIP filename:** `robin_hf_duhamel_full_manuscript_freeze_2026-12-10.zip`
- **Original ZIP size:** 1776120 bytes
- **Original ZIP SHA-256:** `4b6698b3e8902442121bd2e27041cb7010949f98d42a9a13c13c661207cd6482`
- **Local extracted file count:** 18
- **Archive member bytes:** 2053086
- **Local extraction root:** `/mnt/data/robin_github_unpacked/stage3_full_manuscript_freeze`
- **Local inventory:** [`SHA256SUMS`](SHA256SUMS) in the migration evidence record

## Scope

Frozen main and supplementary PDFs, exact TeX/BibTeX sources, build logs, visual checks, build manifest and source export.

## Reproduction and provenance

The source ZIP was checked with `unzip -t`; all entries passed. The extracted file count and per-file SHA-256 values were computed from the local extracted tree. The ZIP entry paths were compared with extracted relative paths and matched exactly.

## GitHub migration status

The [original ZIP](source-bundle.zip) and all 18 [extracted files](extracted/) were fetched back from GitHub and matched by SHA-256 at payload commit `a91ab1676d425ac0b972b36e24520cc18532224a`. See [MANIFEST.json](MANIFEST.json) for the per-file records.

The earlier draft inventory is preserved as [SHA256SUMS.pre-migration](SHA256SUMS.pre-migration). Two PDF hashes and the byte count were corrected using the unchanged ZIP and its internal SHA256SUMS.
