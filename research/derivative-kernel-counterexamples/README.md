# Derivative-kernel determinant counterexamples

This package checks two explicit finite-mixture densities
h(t)=sum_j w_j exp(-lambda_j t), normalized to integrate to one.

The derivative kernel is
H(t,x)=d/dt[(exp(-x .)*h)(t)].
One 2x2 minor is positive and another is negative. This excludes a universal TP2 or RR2 theorem based only on positivity, monotonicity, or complete monotonicity of h.

These examples are not claimed to belong to the special Robin spectral-interpolation family. They only rule out a broad kernel theorem based on generic shape assumptions.

Run:
python verify_derivative_kernel_minors.py

Files:
- input.json
- verify_derivative_kernel_minors.py
- results.json
- SHA256SUMS.txt
