# Continuous interval certificate for the Robin reverse-hazard gap on the middle-time bridge

## Result

For the frozen \(\kappa=4\) static equal-resistance three-layer Robin benchmark,

\[
\boxed{0.025\le t\le0.070}
\]

is now certified, with

\[
\boxed{\Delta(t)=h_X'(t)-h_T'(t)>130.80207.}
\]

## Exact derivative reduction

Define

\[
\kappa_{2,\theta}=t^2(\log F_\theta)'',\qquad
\kappa_{3,\theta}=t^3(\log F_\theta)'''.
\]

Since \(A_\theta=-h_\theta'=-\kappa_{2,\theta}/t^2\), direct differentiation gives

\[
A_\theta'=-\frac{\kappa_{3,\theta}}{t^3}.
\]

Thus, with \(G(t)=\kappa_{3,T}(t)-\kappa_{3,X}(t)\),

\[
\boxed{\Delta'(t)=-\frac{G(t)}{t^3}.}
\]

## Continuous Arb cover

The complete CDF power-zero contour factor was evaluated with the frozen transfer enclosures. The five raw moments \(J_0,\ldots,J_4\) receive the outward quadrature radius \(1.3\times10^{-10}\), using step \(1/32\), cutoff \(8\), and 257 Gaussian nodes.

A 240-bit Arb/Acb cover accepted 900 time boxes in 11 blocks. Every box has \(G>0\), with the following uniform block lower bounds:

| Time block | Lower bound for \(G\) |
|---|---:|
| [0.025, 0.0295] | 6.7470642269 |
| [0.0295, 0.034] | 5.6334726410 |
| [0.034, 0.0385] | 4.7927548690 |
| [0.0385, 0.043] | 4.1387387778 |
| [0.043, 0.0475] | 3.6147645073 |
| [0.0475, 0.052] | 3.1829375448 |
| [0.052, 0.0565] | 2.8029190585 |
| [0.0565, 0.061] | 2.4238361327 |
| [0.061, 0.0655] | 2.0627541711 |
| [0.0655, 0.06775] | 1.8868790602 |
| [0.06775, 0.070] | 1.7124725202 |

Therefore

\[
\boxed{G(t)>1.71247>0}
\]

throughout the entire bridge, so \(\Delta'(t)<0\).

## Right endpoint

The endpoint calculation gives

\[
\Delta(0.070)\in
[130.80207925626888876280418116948567330837,\,
130.80208134801430386318088494590483605862].
\]

Hence \(\Delta(0.070)>130.80207\). Since \(\Delta\) is decreasing,

\[
\boxed{
\Delta(t)\ge\Delta(0.070)>130.80207,
\qquad0.025\le t\le0.070.
}
\]

## Reproducibility

- Source: research/robin_midtime_arb.py
- Input: research/robin_midtime_delta_certificate_input.json
- Native output: research/robin_midtime_k3gap_arb_full_output.txt
- Provenance: research/robin_midtime_delta_certificate_provenance.json
- Runtime: Python 3.13.5, python-flint 0.9.0, Arb/Acb 240-bit
- Platform: Linux 6.18.64 x86_64, 5 visible CPU cores, GPU not used
- Existing spectral roots and residues were reused.
