# Common-kernel TP3 minor diagnostic

This package tests one fixed 3x3 minor of the translation kernel K(t-s), where K is the CDF of the common delay variable in the spectral-minimum factorization.

For each finite truncation N, the CDF is evaluated by partial fractions:
  K_N(t)=1+sum_k c_k exp(-lambda_k t), t>0,
and K_N(t)=0 for t<0. The spectral-minimum sequence is mu_1=ell_1 and mu_n=r_n for n>=2, using the certified one-crossing ordering.

The same ordered times and shifts give a negative determinant for every N=20,40,60,80,100,120,140,160,170, converging numerically to about -0.0193952. This is strong finite-mode evidence that the common CDF kernel is not TP3.

The result is not an infinite-spectrum theorem. Although K_N converges pointwise to K at the tested arguments, a rigorous tail enclosure for the 3x3 determinant is still needed before concluding that the limiting K is not TP3.

Run:
python check_common_kernel_tp3.py

Files:
- input.json
- check_common_kernel_tp3.py
- results.json
- SHA256SUMS.txt
