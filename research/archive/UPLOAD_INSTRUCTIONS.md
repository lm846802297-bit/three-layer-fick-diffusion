# Completing the historical archive binary transfer

The five stage inventories and metadata are committed on this branch. The original ZIP payloads and extracted file payloads are still awaiting transfer.

## Required local inputs

Download the five ZIP files listed below from the ChatGPT conversation and place them in one directory:

- `robin_physical_observables_stage1_2026-12-10.zip`
- `robin_stage2_parameter_sensitivity_2026-12-10.zip`
- `robin_hf_duhamel_stage3_2026-12-10.zip`
- `robin_hf_duhamel_full_manuscript_freeze_2026-12-10.zip`
- `robin_stage4_pareto_full_freeze_2026-12-10.zip`

## Upload procedure

1. Clone the project repository or use an existing clean clone.
2. Ensure GitHub authentication is configured with Git Credential Manager or GitHub CLI.
3. Download the companion `upload_robin_archive.py` script from the task handoff.
4. Run from PowerShell or a terminal with Python 3.10+:

```powershell
python upload_robin_archive.py --repo-dir C:\path\to\three-layer-fick-diffusion --bundle-dir C:\path\to\downloaded-zips
```

The script checks all five ZIP SHA-256 values, ZIP integrity, archive paths, file counts, and every extracted-file SHA-256 against the committed stage inventories. It extracts into the stage directories, commits both each ZIP and the complete extracted tree, pushes only to `archive-historical-stages-2026-12-10`, fetches the branch back from GitHub, and verifies the remote objects with `git show` plus SHA-256 recomputation. It updates the stage and master manifests to `GITHUB_ARCHIVED_VERIFIED` only after remote read-back passes.

The script refuses to run on a dirty working tree or a branch other than the dedicated archive migration branch. It does not modify `main` or merge PR #38.

## Expected final inventory

- 5 generated ZIP bundles
- 85 extracted files
- 6,426,256 extracted bytes
- 4,665,154 ZIP bytes

The current repository state remains `PARTIALLY_ARCHIVED` until the script completes and PR #38 is reviewed.
