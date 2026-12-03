# Corrected first-edge continuation: full Arb re-certification

## Result

The first spectral-edge auxiliary theorem has been re-certified after correcting the Laplace transfer multiplier and unifying the quotient sign convention.

Define
\[
I_{\rho_2,\theta}(t)=\int_0^t e^{-\rho_2(t-s)}f_\theta(s)\,ds,
\qquad
R_{\rho_2,\theta}(t)=\frac{I_{\rho_2,\theta}(t)}{F_\theta(t)}.
\]
The exact transform multiplier is
\[
M_{\rho_2}(s)=\frac{s}{s+\rho_2}.
\]
With \(s=(p^2+ct)/t\), \(R_2=c+\rho_2\),
\[
M_{\rho_2}(p,t)=\frac{p^2+ct}{p^2+R_2t},
\qquad
1-M_{\rho_2}=\frac{(R_2-c)t}{p^2+R_2t}.
\]
Both numerical paths now store
\[
S_{\rho_2,\theta}(t)=\left(\frac{F_\theta-I_{\rho_2,\theta}}{F_\theta}\right)''=-R_{\rho_2,\theta}''.
\]
Thus \(S\) is positive before the edge zero and negative after it.

## Continuous interval coverage

The corrected Arb driver was run in the ChatGPT Linux environment using Python 3.13.5, python-flint 0.9.0, 100-bit Arb precision, a Gaussian trapezoid spacing of 1/24, cutoff 8, and the source's proved quadrature/tail error bounds.

| Region | Certified sign/condition | Accepted adaptive boxes |
|---|---|---:|
| Early, \(1.96\le u\le9\) | \(S>0\) | 113,545 |
| Crossing, \(1.45\le u\le1.96\) | Away from zero, strict sign; on zero boxes, \(\partial_{\log t}S<0\), \(\partial_\theta S>0\) | 112,404 |
| After, \(1.35\le u\le1.45\) | \(S<0\) | 6,206 |
| Middle, \(u\le1.35\), \(t\le0.14\) | Fixed-contour Taylor enclosure gives \(S<0\) | 79,791 |

Total: 311,946 accepted adaptive interval boxes.

The endpoint brackets were rechecked by Arb in each run:
\[
t_e(0)\in(0.010687,0.010689),\qquad
t_e(1)\in(0.017690,0.017692).
\]
The separate endpoint driver also passed the short-time optical bound for \(u\ge9\) and the late-time contour/residue derivative bound for \(t\ge0.14\). Its late derivative margin divided by the hazard is greater than 42515.16961.

## Conclusion

For the fixed three-layer Robin benchmark and every \(\theta\in[0,1]\), the corrected auxiliary quantity \(R_{\rho_2,\theta}''\) has exactly one simple upward zero. Equivalently, \(S=-R''\) has exactly one simple downward zero. On the zero set,
\[
\partial_t R''>0,\qquad \partial_\theta R''<0,
\]
so \(t_e'(\theta)>0\).

This closes the corrected first-spectral-edge auxiliary theorem. The theorem remains an auxiliary result: the full continuous-spectrum integral and final Green--Stein positivity are separate remaining proof tasks.

## Native outputs

The region-by-region logs and the short/late endpoint output are archived alongside this report. No spectral roots or residues were recomputed in this run; the certified root intervals were reused.
