# Three-layer Fick–Robin manuscript completion audit

**Audit date:** 2026-12-11  
**Manuscript:** *Cumulative-Capture Reversals in Diffusive Transport: Shape Constraints, Spectral Cancellation, and a Three-Layer Application*  
**Target:** Journal of Statistical Physics  
**Frozen source baseline:** \`main\` at \`b21812409ed047e791a2bf2263154af58836f6b4\`

## 1. Completion decision

The scientific manuscript source and its exact-source Central CI build are complete at the frozen baseline. The main TeX, Supplementary Material, and bibliography are integrated; the theorem hierarchy and design section are present; the final Central CI run passed all three jobs and produced the current 28-page main PDF and 49-page Supplementary Material PDF.

The remaining closeout work is repository-level provenance archival for five recovered physical-sensitivity/observables stages. Those archives are still partial because their original ZIP bundles and the complete 85-file extracted trees are not present in the repository. This archive gap is tracked separately and is not evidence of a missing theorem in the current manuscript.

## 2. Repository integration check

The following work is already part of the current main lineage:

- PR #35: Stage 5 manuscript integration and related corrections.
- PR #40: Pareto/design integration, merged into its stacked submission-readiness base; the resulting branch is an ancestor of the current main lineage.
- PR #47 and PR #51: proof closure and final editorial terminology cleanup.
- PR #52: final notation and editorial integration.
- PR #9: Q1 parameter-theory and proof/provenance archive.
- PR #31: common-kernel research archive (kept separate from the current manuscript's main proof chain).
- PR #53: standalone Section 13 for the all-time Pareto theorem and its three-layer design application.

The current manuscript contains Sections 13–15 for the all-time Pareto result, physical discussion/transfer, and conclusions. The Supplementary Material includes the parameter-sensitivity, static-tie, one-dimensional slice, two-wall box, and finite-three sensitivity sections.

## 3. Exact-source build acceptance

Central CI run: [48726524644](https://github.com/lm846802297-bit/high-energy-theory-research/actions/runs/48726524644).

The run's source-resolution log identifies:

\`\`\`text
repository = lm846802297-bit/three-layer-fick-diffusion
source SHA = b21812409ed047e791a2bf2263154af58836f6b4
\`\`\`

All three jobs passed: \`validate\`, \`run\`, and \`report\`.

| Output | Pages | SHA-256 |
|---|---:|---|
| Main PDF | 28 | \`09af8faeb605c95e6bf19bcd5c80ced7957c8d9d80716becd05df5cdf37dafba\` |
| Supplement PDF | 49 | \`d0cabee8387bef4a1e5b8c686d22b01edeedf979f433e379b573c1c35b6c3fee\` |

Exact source Git blob IDs:

- Main TeX: \`645eec8a9139093aed9a1c6281ae092e26a0f94c\`
- Supplement TeX: \`017ff589e17329c8b2f4022ec6e391ae615ea56a\`
- Bibliography: \`3dfd0712f892a535828f02b8a2f9b74f58eba42a\`

The final compile passes resolve the bibliography and cross-document references. Earlier intermediate LaTeX passes contain expected unresolved-reference/citation warnings before auxiliary and BibTeX files are generated; the final passes complete without those warnings.

## 4. Theorem-level status

The active theorem index records the corrected full-domain curvature result

\[
\mathcal R(t)<0\quad(0<t<t_\star),\qquad
0.10462124<t_\star<0.10462125,
\]

together with the full reverse-hazard gap \(\Delta(t)>0\) for \(t>0\). These yield strict log-concavity of the physical derivative-response ratio on its positive interval.

The manuscript's principal results are already integrated:

- exactly one simple crossing at the equal-resistance benchmark, with its certified time bracket;
- at most two distinct positive-time crossings on the certified six-dimensional box, including tangencies;
- the static-resistance one--two crossing transition on the stated right-wall reactivity slice;
- finite and arbitrarily late multiple-crossing constructions;
- the general spectral-cancellation theorem and the two-layer obstruction;
- physical parameter sensitivities and the all-time Pareto frontier.

The scope is the set of parameter domains explicitly stated in the manuscript. No unrestricted global six-parameter crossing-count theorem is claimed.

## 5. Research archive transfer

The integration branch \`integration/physical-sensitivity-archive-2026-12-11\` carries:

- 30 physical-sensitivity paths from \`physical-sensitivity-reconstruction-2026-12-10\`;
- 4 physical-observables paths from \`physical-observables-reconstruction-2026-12-10\`.

All 34 paths were compared with their source branches by Git blob SHA. The read-back result is 34/34 present and zero mismatches.

The archive remains \`PARTIALLY_ARCHIVED\`, because:

1. the five original stage ZIP files are not in the repository;
2. the full 85-file extracted stage trees are not in the repository;
3. per-stage manifests and SHA-256 read-back checks cannot be completed until those original files are restored.

The original ZIPs were not found in the current working container or the searched Library results. They must be restored from their original source location or uploaded again before the archive can be marked \`GITHUB_ARCHIVED_VERIFIED\`. No synthetic replacement ZIP or regenerated numerical output is substituted for the original run data.

## 6. Remaining work and closure rule

| Item | Status | Blocks manuscript submission? |
|---|---|---|
| Main/supplement source integration | Complete | No |
| Main/supplement exact-source Central CI | Passed | No |
| Final bibliography and cross-document references | Passed in final compile | No |
| PR #35/#40 manuscript integration | Already in main lineage | No |
| Available physical-observables/sensitivity source and summary transfer | Read-back verified on this integration branch | No |
| Five original stage ZIPs and complete 85-file archive trees | Missing; archive remains partial | Blocks full research-archive acceptance, not the current PDF build |
| Independent external theorem review | Not yet recorded | Separate review stage; no existing calculation is reopened without a concrete issue |

**Closeout rule:** do not reopen the certified crossing, curvature, Q1, or multiple-crossing calculations without a concrete discrepancy or new evidence. Restore the five original archive ZIPs and their 85 extracted files as a separate archive-completion task. The current manuscript source and exact-source build remain the frozen submission baseline.
