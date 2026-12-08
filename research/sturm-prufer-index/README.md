# Sturm-Pruefer mode-index certification

This package independently certifies the mode numbers of the first 100 left and right conditional Robin spectra for the three-layer benchmark.

The right interval is reversed, converting its Dirichlet--Robin problem into a Robin--Dirichlet problem with initial data u(0)=1, u'(0)=4. The left problem starts from the same Robin data and crosses two constant-speed segments.

Within a constant-m segment, the scaled Prüfer phase phi=atan2(u,u'/sqrt(lambda*m)) advances exactly by sqrt(lambda*m)*length. Interval arithmetic encloses this phase and determines the integer number of zeros. For every candidate bracket n, the lower and upper endpoints have zero counts n-1 and n, and interval-evaluated characteristic values have opposite signs. Sturm oscillation and simplicity then identify the bracket as the nth eigenvalue.

At lambda_max=1.2e6, the independent counts are 111 left modes and 174 right modes. The first seven eigenvalue intervals establish ell_1<r_1 and r_n<ell_n for n=2,...,7. Combined with the counting-function proof r_n<ell_n for n>=8, this establishes the global one-crossing ordering.

The dense scan is used only to seed candidate brackets; Sturm zero counts independently certify their mode indices.

Run:
python verify_sturm_prufer_indices.py

Files:
- input.json
- verify_sturm_prufer_indices.py
- results.json
- SHA256SUMS.txt
