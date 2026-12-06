# Audit of the 1e-10 right-Robin slice certificate

Date: 2026-12-06

## Scope

Audit the candidate certificate for
\[
\kappa_R\in[4-10^{-10},4+10^{-10}],
\]
with benchmark geometry and \(\kappa_L=4\) fixed. This audit does not modify the JPA manuscript or main.

## Existing repository inputs

The following files are present on the research branch:

- ROBIN_KAPPA_R_1E10_SLICE_STABILITY_CERTIFICATE.md
- certify_kappaR_filtered_ratio_box_1e10_full.py
- certify_kappaR_filtered_ratio_box_param_archive.py
- certify_kappaR_filtered_ratio_box_1e10_subboxes.tsv
- run_kappaR_1e10_subboxes_exact.py
- certify_kappaR_N_endpoint_signed_response_param.py
- certify_kappaR_delta_point_param.py
- certify_kappaR_delta_crossing_bracket_param.py
- certify_kappaR_first_mode_coefficient_param.py
- certify_kappaR_late_time_dominance_1e10.py
- certify_kappaR_explicit_slice_1e10_input.json

The full-box filtered-ratio output contains ten time blocks and 555 panel passes. The other recorded outputs provide the signed endpoint, pointwise physical sign, first-mode coefficient, and late-time tail enclosures.

## Reproducibility gaps

1. The 100-subbox runner writes one log and status file per subbox plus a summary file. Those native per-subbox logs/statuses and the summary are not present in the repository tree inspected for this audit. The theorem note reports all 100 subboxes passed, but the archived repository does not yet contain the complete native evidence needed to independently verify that aggregate claim.
2. The file certify_kappaR_delta_crossing_bracket_1e10_output.txt contains a malformed interval endpoint with a literal ? character in the final panel line. It cannot be treated as an exact native output until regenerated.
3. A dedicated 1e-10 provenance manifest containing the final Git blob IDs and SHA-256 hashes for every source, input, native output, and the exact execution environment is not yet present.
4. The current ChatGPT Linux container cannot resolve github.com, so the exact repository sources could not be freshly cloned and re-executed in this turn. No new PASS claim is made on the basis of this audit.

## Current acceptance status

- Mathematical target and proof architecture: specified.
- Full-box early-time interval panels: recorded as 555/555.
- Late-time subbox aggregate: reported as 100/100, but native aggregate evidence is not archived.
- First-crossing bracket: interval output file requires regeneration.
- Late-time spectral dominance: recorded.
- Complete reproducibility package: pending.

The 1e-10 result should therefore remain a candidate certificate until the 100-subbox native summary and corrected first-crossing output are archived and source/input/output hashes are reconciled.

## Next execution

Run the existing exact parameterized drivers in the local ChatGPT Linux environment, regenerate the 100 subbox logs/statuses/summary and the four-panel crossing output, then create the final provenance manifest. Keep the fixed 112-mode certificate and the JPA manuscript unchanged.
