# Verify the historical archive from GitHub

Transfer completed on the `archive-historical-stages-2026-12-10` branch. Fetch payload commit `a91ab1676d425ac0b972b36e24520cc18532224a` from GitHub. Each stage stores the unchanged, named original as `source-bundle.zip` and the exact archive-relative files under `extracted/`.

Use [MASTER_MANIFEST.json](MASTER_MANIFEST.json) and the stage manifests to compare ZIP SHA-256 values and run `sha256sum -c ../SHA256SUMS` inside each stage's `extracted/` directory. Verify ZIP integrity with `unzip -t ../source-bundle.zip` from that directory.

Five ZIPs and 85 extracted files were verified. The Stage 3B draft recorded two different PDFs; its original inventory is retained, and the new inventory reflects the exact ZIP contents. This verifies archival integrity, not the underlying scientific calculations.


## Final repository state

The historical archive was merged into `main` by PR #38 at commit `e13515d6332970cbd04044730e9d29a0cab04408` on 2026-12-10. Stage 5 research PR #39 had previously merged at `a762a8bb42c16d83bd59501a6407cf4d5309e94b`. The five original ZIPs, 85 extracted files, stage manifests, and SHA256SUMS inventories are now available from the default branch. The original ZIP payloads and their recorded hashes are unchanged.
