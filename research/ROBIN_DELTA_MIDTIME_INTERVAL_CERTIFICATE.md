# Continuous interval certificate for the Robin reverse-hazard gap on the middle-time bridge

## 1. Result

For the frozen \(\kappa=4\) static equal-resistance three-layer Robin benchmark, the remaining compact interval is now certified:

\[
\boxed{0.025\le t\le0.070.}
\]

The certified comparison is

\[
\Delta(t)=h_X'(t)-h_T'(t)=A_T(t)-A_X(t)>130.80207.
\]

Together with the previously certified regions \(0<t\le0.025\) and \(t\ge0.070\), this closes the full time axis for the reverse-hazard derivative comparison.

## 2. Exact derivative reduction

For each endpoint CDF \(F_\theta\), define the scaled cumulants

\[
\kappa_{2,\theta}=t^2(\log F_\theta)'',\qquad
\kappa_{3,\theta}=t^3(\log F_\theta)'''.
\]

With \(h_\theta=(\log F_\theta)'\) and \(A_\theta=-h_\theta'\),

\[
A_\theta=-\frac{\kappa_{2,\theta}}{t^2}.
\]

Differentiation gives the exact identity

\[
A_\theta'=-\frac{\kappa_{3,\theta}}{t^3}.
\]

Therefore, setting

\[
G(t)=\kappa_{3,T}(t)-\kappa_{3,X}(t),
\]

we obtain

\[
\boxed{\Delta'(t)=-\frac{G(t)}{t^3}.}
\]

The compact-interval problem is reduced to one scalar sign certificate for \(G\), plus the right endpoint value of \(\Delta\).

## 3. Continuous Arb cover

The CDF contour engine uses the frozen complete transfer factor and the same CDF power-zero Gaussian normalization as the archived fourth-moment reduction. The five raw contour moments \(J_0,\ldots,J_4\) are evaluated together. Each raw moment receives the outward error radius

\[
1.3\times10^{-10},
\]

which includes the degree-ten trapezoidal alias bound and the omitted Gaussian tail for step \(1/32\) and cutoff \(8\).

The interval cover uses 240-bit Arb/Acb arithmetic and 900 accepted time boxes. The subdivision consists of nine 90-box blocks of width \(5\times10^{-5}\), followed by two 45-box blocks of width \(5\times10^{-5}\). All boxes passed strict positivity; there were zero unresolved boxes.

The outward-rounded lower bounds by block are:

| Time block | Lower bound for \(G=\kappa_{3,T}-\kappa_{3,X}\) |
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

Thus the complete cover yields

\[
\boxed{G(t)>1.71247>0\quad(0.025\le t\le0.070).}
\]

It follows that \(\Delta'(t)<0\) throughout the bridge.

## 4. Right-endpoint anchor

The same interval moment engine gives

\[
\Delta(0.070)\in[130.80207925626888876280418116948567330837,\,
130.80208134801430386318088494590483605862].
\]

In particular,

\[
\boxed{\Delta(0.070)>130.80207.}
\]

Since \(\Delta\) is strictly decreasing on the bridge, its minimum is attained at the right endpoint. Hence

\[
\boxed{
\Delta(t)\ge\Delta(0.070)>130.80207,
\qquad0.025\le t\le0.070.
}
\]

This closes the middle-time comparison with a substantial strict margin.

## 5. Reproducibility record

- Source: robin_midtime_arb.py
- Frozen input: robin_midtime_delta_certificate_input.json
- Native output: robin_midtime_k3gap_arb_full_output.txt
- Provenance: robin_midtime_delta_certificate_provenance.json
- Runtime: Python 3.13.5, python-flint 0.9.0, Arb/Acb at 240-bit precision
- Platform: Linux 6.18.64, x86_64; 5 visible CPU cores; GPU not used
- Existing spectral roots and residues were reused; no new spectral-root computation was performed.

The result is a continuous interval proof, not a time-grid sample.
