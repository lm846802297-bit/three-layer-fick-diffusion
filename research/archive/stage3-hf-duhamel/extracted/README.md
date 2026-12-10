# Robin diffusion: Hellmann--Feynman and Duhamel response

This bundle contains the stage-3 response calculation for the finite-three-crossing benchmark.

## Files

- `spectral_model.py`: transfer-matrix Sturm spectrum, normalized eigenfunction traces, and quadratic-form perturbation matrices.
- `hf_duhamel_check.py`: Hellmann--Feynman eigenvalue derivatives and Duhamel finite-time capture derivative checks.
- `hf_duhamel_results.json`: native numerical output for all six material parameters.
- `hf_eigenvalue_elasticities.csv`: first-three-mode eigenvalue elasticities and HF/finite-difference discrepancies.
- `HF_DUHAMEL_AUDIT.md`: interpretation and accepted results.
- `hf_duhamel_input.json`: fixed benchmark and numerical settings.
- `hf_duhamel_appendix_test.tex` and `.pdf`: standalone syntax check of the newly added equations and table.
- `SHA256SUMS`: SHA-256 ledger.

## Reproduction

Run from this directory:

```bash
python hf_duhamel_check.py
```

The script uses NumPy and SciPy. It solves the spectrum again for each centered perturbation. It uses 500 modes, 512 Gauss--Legendre points per layer, relative finite-difference step `2e-5`, and operating times `0.03`, `0.1`, and `0.7`.

## Scope

Hellmann--Feynman eigenvalue derivatives were checked for all six parameters against independent centered finite differences. The Duhamel finite-mode checks reported in the manuscript are the representative `D2` and `kappa_L` cases. Interface-motion Duhamel finite-mode convergence is not used for a numerical claim. The standalone TeX excerpt compiles; the complete main-paper/supplement build of the updated research branch remains a separate final check.
