# Historical Robin runner workflow

`robin-elasticity-arb-pr5.yml.txt` is an inert, byte-preserved reference outside `.github/workflows`, from [control PR #5](https://github.com/lm846802297-bit/research-compute-control/pull/5), head `2654d2e47c5daf5238e7355550dfafaf1edcfefa`; original Git blob `683f18c7a71a38e2b97dcbecd8b550825aa2cd5b`.

It pins research commit `2ca74c05b509ad5c0afb296cac0f45744fb6b776` and specifies a compact Arb wedge calculation. The prior review applies to earlier head `0d4d0b23a387fc924dcd69e314a18b4d53946c23`; the current snapshot uses manual dispatch. No completed native run is claimed for this control PR. Review paths, output capture, dependencies and runner trust before any reuse. Do not duplicate independently established computations.

The archived manifest queries `ctx.prec` in a new Python process without importing `certify_interpolation`; that value need not match the 100-bit setting used by the driver through its import of that module. Record precision inside the actual computation process before reusing the workflow. The historical dependency step may install `python-flint` into the runner account's Python environment; use an isolated environment for a future run.
