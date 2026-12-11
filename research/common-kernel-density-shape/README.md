# Common-delay density shape diagnostic

The common CDF kernel K has density kappa=K'. This package computes the finite-N partial-fraction density from
  K_N(t)=1+sum c_n exp(-lambda_n t),
  kappa_N(t)=sum (-lambda_n c_n) exp(-lambda_n t).

For the first 10 full Robin eigenvalues and spectral-minimum rates of the three-layer benchmark, the finite density is decreasing at the sampled points. Its logarithmic curvature changes sign near t=0.1014619321, from negative to positive. Therefore the finite density is not globally log-concave, and its translation kernel is not TP2.

This is a finite-N diagnostic only. It does not prove the infinite common-delay density lacks PF2, and it does not rule out a weaker one-sign-change preservation theorem for the special residual CDF input G.

Files: input.json, verify_common_density_shape.py, results.json, SHA256SUMS.txt.


Additional analytic result: `SPECIAL_SHAPE_SINGLE_FACTOR_OBSTRUCTION_2026-12-09.md` gives an exact counterexample showing that the shape `f'=+,-,+` and a single input crossing do not by themselves imply single-crossing preservation by one spectral factor. The benchmark-specific threshold test remains the next task.
