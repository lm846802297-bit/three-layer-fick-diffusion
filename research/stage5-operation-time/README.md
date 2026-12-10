# Stage 5: How long must a fixed three-layer medium operate?

Keep the Stage 4 unit domain, release at x = 0.5, interfaces at z = 0.0868 and 0.5, diffusivities (625, 100/121, 1), and independently adjustable Robin rates in [3.25, 13]. At time t, maximize both total captured fraction C = A_L + A_R and the left share of captures Φ = A_L / C. A large Φ does not by itself imply a useful collected amount.

## Why the entire frontier is one edge, not a fitted trend

Construct the reflected divergence-form diffusion with the fixed bulk geometry and the same two independent, unit exponential thresholds for every choice of rates. Write the endpoint clocks as κ_i L_i(t), where L_i is normalized to the Robin coefficient (the boundary delta measure in the Neumann Dirichlet form). At the first threshold crossing the particle is captured at that boundary. This is the Robin local-time representation; see [Grebenkov on multiple boundary local times](https://arxiv.org/abs/2008.12986).

1. Raising κ_L can only bring the left clock's crossing forward. For a given underlying path and thresholds, any capture classified as left before t remains left before t; a right capture can switch to left or stay right. The event of any capture before t only grows. Therefore A_L and C increase weakly and A_R decreases weakly.
2. At any t > 0, an interior start in this nondegenerate finite layered medium has positive probability of reaching the left boundary, accumulating positive left local time, and not reaching the other end by t. This follows from the positive probability of reaching the left end before t/2 and the positive-probability subsequent reflected excursion event within the leftmost layer. On these paths, an independent threshold strictly between the old and new left clock values yields a new left capture from an uncaptured path. Consequently the increases in A_L and C are strict. The same argument at the right end gives A_R > 0; hence Φ increases strictly with κ_L. By symmetry of the argument (not of the parameters), increasing κ_R strictly increases C and strictly reduces Φ.
3. Every point with κ_L < 13 is strictly dominated by (13, κ_R). On κ_L = 13, varying κ_R strictly trades one objective for the other. No point there is dominated: points on the edge are mutually incomparable, and a hypothetical dominator off that edge would itself be strictly dominated by its projection to the edge. This gives the complete continuous frontier for the stated rectangle at every t > 0, with no grid-search assumption.

For a capture floor c, choose the smallest κ_R on the edge with C ≥ c. If c > C(t; 13, 13), no design is feasible. If c ≤ C(t; 13, 3.25), the optimum is already κ_R = 3.25. Otherwise it is the unique root C(t; 13, κ_R) = c (continuity follows by averaging independent atomless thresholds). Since C(t) increases continuously and strictly from 0 to 1 for each endpoint design, any floor 0 < c < 1 has two unique transition times: the first feasible time at κ_R = 13, and the time when the floor stops binding at κ_R = 3.25. These are changes in the active design constraint, not evidence of a distinct microscopic capture mechanism. Optimizing diffusivities or layer widths is out of scope.

## Run and verify

```sh
sha256sum -c SHA256SUMS
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 stage5.py
MPLBACKEND=Agg python3 plot.py
```

The continuum transfer-matrix solver uses analytic eigenfunction norms and static splitting, with 64 and 128 retained modes at the check points. The t = 0.1 frontier is reused byte-for-byte as the source CSV from Stage 4; three individual values are spot-checked. Four-time extensions reuse spectra at the same rates. The independent conservative node-volume solver uses a different spatial operator, a unit source at the interface node, and no time-stepping error (symmetric tridiagonal eigensolution of the semi-discrete ODE). It compares 32–256 edges per layer, with 512 and 1024 edges only at the smallest time because a low total capture amplifies the ratio error. The numerical tolerances were not relaxed after the coarse diagnostic failed. See `validation.json`, `run.log`, and `initial-coarse-diagnostic.log`. These are numerical comparisons, not rigorous validated intervals or external physical validation.

The upstream source and benchmark table come from [Stage 4 materials at the verified archive commit](https://github.com/lm846802297-bit/three-layer-fick-diffusion/tree/c279eae582ec02d306d8a999b554be5099824ea5/research/archive/stage4-pareto-design/extracted/final-freeze/data).

## Results

| Operation time | Minimum frontier capture, κ_R = 3.25 | Maximum capture, κ_R = 13 |
|---:|---:|---:|
| 0.01 | 0.0209% | 0.0301% |
| 0.03 | 3.5548% | 4.9519% |
| 0.1 | 34.1841% | 43.2868% |
| 0.3 | 79.6035% | 88.7191% |
| 1 | 99.6535% | 99.9604% |

For a 40% capture floor, the first feasible time is approximately 0.09299; the floor stops binding at 0.11560. At t = 0.1 the optimum is κ_R ≈ 7.41441 and Φ ≈ 55.16%. At t = 0.01 the left share can be about 78.94% while only about 0.0209% of the input is captured: a high conditional share does not by itself select a useful operating time.

Independent solver: 25 comparisons include frontier endpoints at all five times, all active floor designs, and the ten transition points. The maximum finest-mesh difference over C, Φ, A_L, and A_R is about 1.13e-5 in fraction units; the largest last-refinement shift is about 1.17e-5. Mass residual is below 6e-16 (the harmonic-observable formulation partitions survival), and separate endpoint flux integrals agree to 3.9e-9. These finite-mesh checks do not define a rigorous confidence interval or prove the absolute error.

[SVG figure](stage5.svg) · [frontiers](frontier.csv) · [floor choices](capture_floor.csv) · [transition times](threshold_times.csv)
