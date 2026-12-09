# Robin diffusion: reconstruction of physical observables from certified spectral benchmarks

**Date:** 2026-12-10  
**Purpose:** Convert three existing spectral benchmarks into cumulative captures, total capture yield, finite-time allocation, and instantaneous boundary fluxes. This is post-processing of existing model configurations; it does not modify the frozen manuscript or rerun interval crossing certificates.

## 1. Observable formulas

Let \(y_n\) be a real eigenfunction left-normalized by \(y_n(0)=1\) and \(D_1y_n'(0)=\kappa_L\), with
\[
N_n=\int_0^1y_n(x)^2\,dx,\qquad \lambda_n>0.
\]
For a source at \(x_0=1/2\), define
\[
\alpha_{Ln}=\frac{\kappa_Ly_n(x_0)y_n(0)}{\lambda_nN_n},\qquad
\alpha_{Rn}=\frac{\kappa_Ry_n(x_0)y_n(1)}{\lambda_nN_n}.
\]
Then
\[
A_L(t)=A_L(\infty)-\sum_{n\ge1}\alpha_{Ln}e^{-\lambda_nt},\quad
A_R(t)=A_R(\infty)-\sum_{n\ge1}\alpha_{Rn}e^{-\lambda_nt}.
\]
Consequently,
\[
\begin{aligned}
\mathcal C(t)&=1-\sum_{n\ge1}(\alpha_{Ln}+\alpha_{Rn})e^{-\lambda_nt},\\
\Delta_{\rm cap}(t)&=d_\infty-\sum_{n\ge1}c_ne^{-\lambda_nt},\quad c_n=\alpha_{Ln}-\alpha_{Rn},\\
\Phi_L(t)&=\frac12+\frac{\Delta_{\rm cap}(t)}{2\mathcal C(t)},\\
j_L(t)&=\sum_{n\ge1}\lambda_n\alpha_{Ln}e^{-\lambda_nt},\quad
j_R(t)=\sum_{n\ge1}\lambda_n\alpha_{Rn}e^{-\lambda_nt}.
\end{aligned}
\]
These satisfy \(\mathcal C'=j_L+j_R\) and \(\Delta_{\rm cap}'=j_L-j_R\).

## 2. Three existing benchmarks

| Benchmark | Diffusivities | Widths | Robin rates | Static split |
|---|---|---|---|---|
| Equal-resistance one-crossing | \((25,1/4,1)\) | \((25/66,4/33,1/2)\) | \((4,4)\) | \((1/2,1/2)\) |
| Finite three-crossing | \((625,100/121,1)\) | \((0.0868,0.4132,0.5)\) | \((6.5,6.5)\) | \(d_\infty=-9009/106259009\) |
| Late-triple critical seed | \((4,0.65833350277626294,1)\) | \((0.20448868701146224,0.29551131298853776,0.5)\) | \((7.617134583501276,7.617134583501276)\) | \((1/2,1/2)\) |

The equal-resistance benchmark has \(\mathcal R_L=\mathcal R_R=0.75\). The finite-three benchmark has \(\mathcal R_L=0.6539570338461539\) and \(\mathcal R_R=0.6538461538461539\). The late-triple seed is the certified critical point with \(d_\infty=c_1=c_2=0\) and \(c_3<0\).

## 3. Physical findings

### 3.1 Equal-resistance case

At \(t=0.01\), \(\mathcal C=0.00121318\) and \(\Phi_L=0.94440\): only 0.1213% of the initial mass has been collected, and 94.44% of that captured mass is on the left.

At the certified crossing \(t=0.06411105444155\ldots\),
\[
A_L=A_R=0.08716639,\quad \mathcal C=0.17433278,
\]
while \(j_L=1.93918\) and \(j_R=2.34041\). Thus the right face is collecting faster at the instant the cumulative allocation becomes equal. At \(t=0.1\), \(\Phi_L=0.48121\). At \(t=0.25\), the left instantaneous flux has become larger again (\(j_L=0.86286>j_R=0.80152\)), although the cumulative allocation still favours the right (\(\Phi_L=0.48874\)). This demonstrates that instantaneous flux ordering and cumulative capture ordering are distinct observables.

### 3.2 Finite three-crossing case

The certified crossing times are retained from the existing interval proof. Evaluating observables at their bracket midpoints gives:

| Crossing | \(t\) | \(\mathcal C(t)\) | \(\Phi_L(t)\) | \(j_L\) | \(j_R\) | Direction |
|---|---:|---:|---:|---:|---:|---|
| 1 | 0.013569415 | 0.00117711 | 0.500000 | 0.23959 | 0.24799 | downward |
| 2 | 0.0837375085 | 0.271902 | 0.500000 | 2.24782 | 2.21921 | upward |
| 3 | 0.5967649475 | 0.971481 | 0.500000 | 0.089878 | 0.090414 | downward |

The three equal-allocation events occur at very different collection stages: 0.118%, 27.19%, and 97.15% of the initial mass have been captured. This gives the zero-count theorem a direct operational interpretation.

There is also a flux/allocation lag. At \(t=0.06\), \(\Delta_{\rm cap}=-7.1563\times10^{-4}\), although \(j_L=2.39422>j_R=2.36755\). The left flux has overtaken the right, but the integrated capture history still favours the right. At \(t=0.3\), the cumulative difference remains positive although the right flux is slightly larger. The cumulative allocation retains memory of earlier flux differences.

### 3.3 Late-triple critical seed

At the critical seed, \(c_1=c_2=0\), while \(c_3=-0.0123902982552\ldots\) and \(\lambda_3\simeq56.13800736\). Thus
\[
\Delta_{\rm cap}(t)\sim -c_3e^{-\lambda_3t}>0
\]
at late times. The reconstruction gives:

| \(t\) | \(\mathcal C(t)\) | \(\Phi_L(t)\) | \(\Delta_{\rm cap}(t)\) |
|---:|---:|---:|---:|
| 0.01 | 0.000250991 | 0.617661 | \(5.90635\times10^{-5}\) |
| 0.03 | 0.0389577 | 0.512161 | \(9.47533\times10^{-4}\) |
| 0.1 | 0.380385 | 0.5000582 | \(4.42881\times10^{-5}\) |
| 0.3 | 0.852419 | 0.50000000035 | \(6.01109\times10^{-10}\) |
| 1.0 | 0.999034 | 0.5 to displayed precision | \(5.16006\times10^{-27}\) |

The critical seed itself has no positive-time crossing; it approaches equal allocation from the left-leading side. It is the parameter point from which the nearby spectral-cancellation construction produces three simple crossings beyond any prescribed cutoff.

## 4. Numerical method and status

- Exact constant-layer transfer matrices were used for the state \((y,Dy')\).
- Candidate eigenvalues were bracketed by a dense scan in \(k=\sqrt{\lambda}\) and refined with SciPy brentq.
- Eigenfunction norms were integrated analytically on each constant-diffusivity layer.
- 500 modes were generated for each benchmark. At the sampled checkpoints \(t\ge0.01\), the 40-mode and 500-mode observables agreed to double-precision display accuracy.
- Figures and CSV curves begin at \(t=0.01\). The short-time regime is handled by the project's existing contour/Chernoff and interval certificates.
- Existing certified crossing brackets remain the proof records. The newly reconstructed \(A_L,A_R,\mathcal C,\Phi_L,j_L,j_R\) values are floating-point post-processing estimates, not new interval-certified bounds.

## 5. Reproducibility

The GitHub branch contains this report, the executable reconstruction script, the compact checkpoint CSV, and the manifest. The complete 1200-point CSV files, SVG figures, PNG previews, run output, and full SHA-256 list are included in the downloadable stage-one ZIP archive. Runtime: Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8, Linux x86_64/kernel 6.18.64, AMD EPYC 9V74, five visible CPUs, one OpenBLAS thread. No external dataset or random seed was used.

## 6. Next physics questions

1. Compare \(\mathcal C(t_{\rm op})\) and \(\Phi_L(t_{\rm op})\) at fixed operating horizons.
2. Compute sensitivities of both observables using the existing Duhamel and boundary-local-time formulas.
3. Separate eigenvalue shifts from modal-amplitude shifts under controlled material perturbations.
4. Quantify the delay between instantaneous flux reversal and cumulative allocation reversal.
