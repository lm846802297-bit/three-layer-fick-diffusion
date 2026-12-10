# Stage 5 synthesis: one Pareto edge, two complementary design rules

This addendum combines the operation-time Pareto theorem and 40% capture-floor analysis in PR #39 with the complementary fixed-left-share design rule. It preserves the original Stage 5 payload and adds a reproducible derivation of the 55% left-share curve.

## Unified model and observables

The unit interval has a point source at `x=0.5`, interfaces at `z=0.0868` and `x=0.5`, diffusivities

\[
(D_1,D_2,D_3)=\left(625,\frac{100}{121},1\right),
\]

and independent Robin rates in

\[
(\kappa_L,\kappa_R)\in[3.25,13]^2.
\]

At operation time `t`, write

\[
A_L(t),\quad A_R(t),\quad
\mathcal C(t)=A_L(t)+A_R(t),\quad
\Phi_L(t)=\frac{A_L(t)}{\mathcal C(t)}.
\]

## The continuous Pareto theorem

For every `t>0` in this fixed material geometry and Robin-rate rectangle, the complete Pareto frontier for maximizing both `C(t)` and `Phi_L(t)` is

\[
\boxed{\mathcal P(t)=\{(\kappa_L,\kappa_R):\kappa_L=13,\ 3.25\leq\kappa_R\leq13\}.}
\]

The proof uses a common reflected-path / boundary-local-time coupling with independent exponential thresholds. Increasing the left Robin rate strictly increases left capture and total capture, while right capture is nonincreasing; the left share therefore increases strictly. Increasing the right Robin rate strictly increases right capture and total capture, while left capture is nonincreasing; the left share therefore decreases strictly. Every point with `kappa_L<13` is strictly dominated by its projection to `kappa_L=13`. Conversely, an interior point cannot dominate an edge point: its projection would dominate that edge point, contradicting the strict trade-off along the edge. This is an all-positive-time structural result, not an extrapolation from the five sampled times.

## Design rule A: maximize left allocation subject to a 40% capture floor

Solve

\[
\max \Phi_L(t)\quad\text{subject to}\quad \mathcal C(t)\geq0.40.
\]

On the Pareto edge, the optimizer chooses the smallest `kappa_R` that meets the capture floor. The constraint has three operating regimes:

| Operation time | Design state | Optimal right rate |
|---|---|---|
| `t < t_1` (numerically `t_1≈0.09299`) | Infeasible | — |
| `t_1 <= t <= t_2` (numerically `t_2≈0.11560`) | Capture floor active, including equality at `t_2` | Unique root of `C(t;13,kappa_R)=0.40` |
| `t > t_2` | Capture floor strictly slack | `kappa_R=3.25` |

The two transition times are exactly the endpoint equations

\[
\mathcal C(t_1;13,13)=0.40,\qquad
\mathcal C(t_2;13,3.25)=0.40,
\]

with numerical root estimates

\[
\boxed{t_1\approx0.09299,\qquad t_2\approx0.11560.}
\]

The displayed values are numerical estimates rather than ten-digit certified thresholds. At `t=t_2` the capture floor still holds with equality; it is strictly slack only for `t>t_2`. These times mark changes in the active design constraint. The `t=0.1` point is the Stage 4 reference design `kappa_R=7.4144098474775815`, `C=0.4`, `Phi_L=0.5515871209032147`. At `t=0.3` and `1.0`, the floor is already inactive and the optimizer selects `kappa_R=3.25`.

## Design rule B: maximize total capture subject to a 55% left-share floor

The complementary problem is

\[
\max \mathcal C(t)\quad\text{subject to}\quad \Phi_L(t)\geq0.55.
\]

Since `Phi_L` decreases strictly with `kappa_R` along the Pareto edge, the optimum is the largest `kappa_R` satisfying the share floor. For the five operation times, the constraint is active and the root is unique. The results below use the exact transfer-matrix spectrum; 128- and 256-mode calculations agree to the displayed precision.

| `t_op` | `kappa_R*` | `C(t_op)` | `A_L` | `A_R` | `Phi_L` |
|---:|---:|---:|---:|---:|---:|
| 0.01 | 12.9307605901 | 0.0003000795930 | 0.0001650437761 | 0.0001350358168 | 0.550000 |
| 0.03 | 9.9189515220 | 0.0465188259468 | 0.0255853542708 | 0.0209334716761 | 0.550000 |
| 0.1 | 7.5452022335 | 0.4011451428762 | 0.2206298285819 | 0.1805153142943 | 0.550000 |
| 0.3 | 5.3303192013 | 0.8392855270417 | 0.4616070398720 | 0.3776784871688 | 0.550000 |
| 1.0 | 4.8757357818 | 0.9983442684244 | 0.5490893476334 | 0.4492549207910 | 0.550000 |

The `55%` share rule and `40%` capture rule are distinct constrained optimizations on the same Pareto edge. They should not be collapsed into one parameter curve. For example, at `t=0.1`, the share-floor optimum has `kappa_R=7.54520`, while the capture-floor optimum has `kappa_R=7.41441`.

## Independent numerical check for design rule B

The five new share-floor designs were checked with a conservative node-volume spatial discretization, independent of the continuum transfer-matrix spectrum. The semi-discrete generator was diagonalized as a symmetric tridiagonal operator. Meshes used 32, 64, 128, and 256 edges per layer; the earliest time also used 512 and 1024 edges per layer.

| Check | Result |
|---|---:|
| Mesh/time comparisons | 22 |
| Maximum finest-mesh difference across `A_L`, `A_R`, `C`, `Phi_L` | `3.505e-6` |
| Maximum last-refinement shift across all four observables | `1.969e-5` |
| Maximum mass-balance residual | `4.441e-16` |
| Maximum boundary-integral residual | `5.335e-9` |
| Maximum 128-to-256-mode change in `kappa_R*` | `0` at printed precision |

The original PR #39 validation remains separately recorded: 25 continuum/spatial comparisons across the Pareto endpoints, 40% floor designs and both transition sets, with maximum finest-mesh difference `1.124e-5` in fraction units, maximum mesh shift `1.169e-5`, mass residual `5.56e-16`, and boundary-integral residual `3.88e-9`.

## Interpretation

The material-design result is a one-dimensional time-dependent Pareto edge. Operation time changes the selected point on that edge according to the engineering objective:

- A minimum capture requirement selects the leftmost feasible point (largest left share) and exhibits infeasible / active-floor / inactive-floor regimes.
- A minimum left-share requirement selects the rightmost point consistent with that share and maximizes total collection.

The two threshold times for the 40% floor are active-constraint transitions, not evidence for a new microscopic transport mechanism. The five 55% design points establish the sampled time trend; the all-time statement applies to the Pareto-edge structure itself.

## Verified reproduction archives

The original 55% design package has been recovered and restored at the repository path. Two archives are retained:

- [Original recovered archive](https://github.com/lm846802297-bit/three-layer-fick-diffusion/blob/2a3620d687a689556b78e0d7ae98808e84b90e8d/research/stage5-operation-time/synthesis/stage5-synthesis-bundle.zip) — SHA-256 `dcefe422657770659ffb689ceffc39d2cebbbcd60fdc99168fa436cb5da3a034`.
- [Corrected v2 archive](https://github.com/lm846802297-bit/three-layer-fick-diffusion/blob/2a3620d687a689556b78e0d7ae98808e84b90e8d/research/stage5-operation-time/synthesis/stage5-synthesis-bundle-v2.zip) — SHA-256 `d1f09d85e8e2150508c9aa4ec46c2dcb0dbbbb368ccb1a4df6dec05705067160`.

The original archive preserves the recovered historical package. Version 2 updates only the README, provenance metadata, and internal checksum inventory. The input, both computational scripts, native CSV/JSON results, and validation outputs are byte-identical between the two archives. Both packages pass ZIP integrity checks and all 10 internal SHA-256 entries. Use v2 for the corrected active-set endpoint and approximate threshold presentation; the original remains available for historical provenance.

Checksum sidecars: `SYNTHESIS_BUNDLE.sha256` (original) and `SYNTHESIS_BUNDLE_V2.sha256` (v2).

## Reproduction

Run from `research/stage5-operation-time/`:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python synthesis/left_share_floor.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python synthesis/left_share_floor_validation.py
```

The exact input, scripts, native CSV/JSON results, environment, source hashes and SHA-256 inventory are stored in this directory. The model source is reused from the PR #39 Stage 5 directory and pinned by SHA-256 in `left_share_floor_input.json`.

## Related research PR

PR #31 develops the asymmetric-Robin common-kernel and residual-sign-variation theory for capture-order crossings. It is a separate analytical research line and is not an alternative Stage 5 operation-time Pareto calculation; none of its numerical outputs are mixed into the Stage 5 design tables.