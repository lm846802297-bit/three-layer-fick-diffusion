# Robin diffusion: finite-time Robin-rate Pareto design audit

**Date:** 2026-12-10  
**Operation time:** `t_op = 0.1`  
**Benchmark:** `D1=625`, `D2=100/121`, `D3=1`, `z=0.0868`, `kappa_L=kappa_R=6.5`.

## Question

How should the two Robin surface reactivities be selected to trade total finite-time capture against the fraction collected at the left boundary?

## Model and numerical method

The three-layer Sturm--Liouville spectrum is obtained from the exact transfer matrix. Modal coefficients use the analytic layerwise eigenfunction norm, and the static capture fractions use the exact branch-resistance formula. The grid scan varies `kappa_L` and `kappa_R` independently over `[3.25,13]`, a factor-of-two range around the benchmark value 6.5. The 31-by-31 grid uses 100 modes. Pareto dominance is defined in the two objectives `(C(0.1), Phi_L(0.1))`, both to be maximized.

For a selected capture floor `C_min`, the right Robin rate is then determined continuously on the observed frontier `kappa_L=13` by a bracketed scalar root solve `C(0.1; kappa_L=13, kappa_R)=C_min`. Each selected design is checked at 100, 160, 240, and 360 modes.

## Main results

The 961-point grid has 31 non-dominated points. Every point lies at the upper grid boundary `kappa_L=13`. Along this boundary, decreasing `kappa_R` shifts the system toward left capture: the left share rises while total capture falls.

| `(kappa_L,kappa_R)` | `C(0.1)` | `Phi_L(0.1)` |
|---|---:|---:|
| `(13,13)` | 0.4328676093 | 0.5093352064 |
| `(13,3.25)` | 0.3418407616 | 0.6460668723 |

The baseline has `C=0.3416975114` and `Phi_L=0.5005899411`. A representative constrained design with `C_min=0.40` is

- `kappa_L=13`
- `kappa_R=7.4144098475`
- `C(0.1)=0.4000000000`
- `Phi_L(0.1)=0.5515871209`

This improves both total capture and left allocation relative to the symmetric baseline. The full five-point capture-floor table is in `capture_floor_designs.csv`; the complete 31-point frontier is in `pareto_frontier.csv`.

## Spectral convergence

All five capture-floor designs were recomputed with 100, 160, 240, and 360 modes. The reported `C` and `Phi_L` values are identical to the displayed digits across these mode counts.

## Local fabrication tolerance

At the `C_min=0.40` design, each of the six physical parameters was perturbed independently by `+/-1%`, with the spectrum recomputed using 240 modes. The maximum absolute changes over the twelve perturbations were

- `max |delta C| = 1.8209e-3` (largest response from `D2`)
- `max |delta Phi_L| = 3.2578e-3` (largest response from `D3`)

The signed pointwise changes are in `design_results.json`.

## Scope

The Pareto classification is exact for the sampled 31-by-31 grid. The five capture-floor designs are continuous scalar solves along the observed frontier boundary. These calculations establish a finite-time design result for the stated geometry, time, and Robin-rate box. They do not constitute a global optimization theorem over the full six-dimensional material parameter space.

## Reproducibility

- `analytic_model.py`: transfer-matrix spectrum and analytic modal norm.
- `finalize_design.py`: grid scan, Pareto extraction, capture-floor roots, convergence and tolerance checks.
- `design_results.json`: complete native numerical output.
- `pareto_frontier.csv`, `capture_floor_designs.csv`: tabular outputs.
- `SHA256SUMS`: source and result fingerprints.
- Environment and runtime are recorded in `design_results.json`.
