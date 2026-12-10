# Robin diffusion: reconstruction of physical observables from the certified spectral benchmarks

**Date:** 2026-12-10  
**Repository source:** `lm846802297-bit/three-layer-fick-diffusion`  
**Source branch:** `submission-readiness-review-2026-12-09`  
**Purpose:** Convert three existing spectral benchmarks into cumulative captures, total capture yield, finite-time allocation, and instantaneous boundary fluxes. This is a post-processing reconstruction; it does not alter the frozen manuscript or rerun the interval crossing certificates.

## 1. Observable formulas

Let the real eigenfunctions of the self-adjoint Robin diffusion operator be represented by left-normalized functions `y_n`, with `y_n(0)=1`, `D_1 y_n'(0)=kappa_L`, and

\[
N_n=\int_0^1 y_n(x)^2\,dx,\qquad \lambda_n>0.
\]

For a source at `x_0=1/2`, define the integrated modal coefficients

\[
\alpha_{Ln}=\frac{\kappa_L y_n(x_0)y_n(0)}{\lambda_nN_n},\qquad
\alpha_{Rn}=\frac{\kappa_R y_n(x_0)y_n(1)}{\lambda_nN_n}.
\]

Then for `t>0`,

\[
A_L(t)=A_L(\infty)-\sum_{n\ge1}\alpha_{Ln}e^{-\lambda_nt},\qquad
A_R(t)=A_R(\infty)-\sum_{n\ge1}\alpha_{Rn}e^{-\lambda_nt}.
\]

The derived observables are

\[
\begin{aligned}
\mathcal C(t)&=A_L(t)+A_R(t)
=1-\sum_{n\ge1}(\alpha_{Ln}+\alpha_{Rn})e^{-\lambda_nt},\\
\Delta_{\rm cap}(t)&=A_L(t)-A_R(t)
=d_\infty-\sum_{n\ge1}c_ne^{-\lambda_nt},\\
 c_n&=\alpha_{Ln}-\alpha_{Rn},\\
\Phi_L(t)&=\frac{A_L(t)}{\mathcal C(t)}
=\frac12+\frac{\Delta_{\rm cap}(t)}{2\mathcal C(t)},\\
j_L(t)&=\sum_{n\ge1}\lambda_n\alpha_{Ln}e^{-\lambda_nt},\\
j_R(t)&=\sum_{n\ge1}\lambda_n\alpha_{Rn}e^{-\lambda_nt}.
\end{aligned}
\]

These satisfy `C'=j_L+j_R` and `Delta_cap'=j_L-j_R`.

## 2. Benchmarks reconstructed

Three parameter sets already present in the project were used.

| Benchmark | Layer diffusivities | Layer widths | Robin rates | Static split |
|---|---|---|---|---|
| Equal-resistance one-crossing | `(25, 1/4, 1)` | `(25/66, 4/33, 1/2)` | `(4,4)` | `(1/2,1/2)` |
| Finite three-crossing | `(625, 100/121, 1)` | `(0.0868, 0.4132, 0.5)` | `(6.5,6.5)` | `A_L(infty)=(1+d_inf)/2`, `d_inf=-9009/106259009` |
| Late-triple critical seed | `(4, 0.65833350277626294, 1)` | `(0.20448868701146224, 0.29551131298853776, 0.5)` | `(7.617134583501276, 7.617134583501276)` | `(1/2,1/2)` |

The first benchmark has branch resistances `R_L=R_R=0.75`. The finite-three benchmark has `R_L=0.6539570338461539` and `R_R=0.6538461538461539`, giving the small negative static imbalance recorded in the source. The late-triple critical seed lies on the static-tie surface and has the certified cancellations `d_inf=c_1=c_2=0`, with `c_3<0`.

## 3. Main physical findings

### 3.1 Equal-resistance benchmark: finite-time bias despite a 50:50 final split

At `t=0.01`, the reconstruction gives

- `C=0.00121318` (about 0.1213% of the initial mass captured),
- `Phi_L=0.94440` (left receives about 94.44% of the mass captured so far).

At the certified crossing `t_cross=0.06411105444155...`,

- `A_L=A_R=0.08716639`,
- `C=0.17433278` (17.43% captured),
- `j_L=1.93918`, `j_R=2.34041`.

The right wall is collecting faster at the instant the cumulative split becomes equal, so the cumulative allocation subsequently moves to the right. At `t=0.1`, `Phi_L=0.48121`. At `t=0.25`, the left instantaneous flux has already become larger again (`j_L=0.86286 > j_R=0.80152`), while the cumulative allocation still favours the right (`Phi_L=0.48874`). This is a direct quantitative demonstration that instantaneous flux ordering and cumulative capture ordering are distinct observables.

### 3.2 Finite three-crossing benchmark: crossings occur at very different capture stages

The certified crossing times are retained from the interval proof. Evaluating the observables at their bracket midpoints gives:

| Crossing | Dimensionless time | Total captured `C` | Captured fraction `Phi_L` | `j_L` | `j_R` | Crossing direction |
|---|---:|---:|---:|---:|---:|---|
| 1 | `0.013569415` | `0.00117711` | `0.500000` | `0.23959` | `0.24799` | downward (`j_L<j_R`) |
| 2 | `0.0837375085` | `0.271902` | `0.500000` | `2.24782` | `2.21921` | upward (`j_L>j_R`) |
| 3 | `0.5967649475` | `0.971481` | `0.500000` | `0.089878` | `0.090414` | downward (`j_L<j_R`) |

The same equal-capture condition `Phi_L=1/2` occurs at three very different stages: approximately 0.118% of the initial mass has been captured at the first crossing, 27.19% at the second, and 97.15% at the third. The sequence of crossings is therefore not merely a repeated exchange of two curves; it tracks the evolution from the onset of collection through the main capture period to near-complete depletion.

There is also a clear flux/allocation lag. At `t=0.06`, the cumulative difference is still negative (`Delta=-7.1563e-4`), although the left instantaneous flux already exceeds the right (`j_L=2.39422 > j_R=2.36755`). The cumulative allocation reverses later, at the second crossing. Likewise, at `t=0.3`, the cumulative difference remains positive while the right instantaneous flux is slightly larger. This lag is a useful physical interpretation of the memory stored in cumulative capture.

### 3.3 Late-triple critical seed: rapid approach to equal allocation after low-mode cancellation

At the critical seed, the first two difference coefficients are set to their certified exact values `c_1=c_2=0`; the third is `c_3=-0.0123902982552...`. Thus

\[
\Delta_{\rm cap}(t)\sim -c_3e^{-\lambda_3t}>0,
\qquad \lambda_3\simeq56.13800736,
\]

at late times. The reconstructed allocation evolves as follows:

| Time | Total captured `C` | `Phi_L` | `Delta_cap` |
|---:|---:|---:|---:|
| `0.01` | `0.000250991` | `0.617661` | `5.90635e-5` |
| `0.03` | `0.0389577` | `0.512161` | `9.47533e-4` |
| `0.1` | `0.380385` | `0.5000582` | `4.42881e-5` |
| `0.3` | `0.852419` | `0.50000000035` | `6.01109e-10` |
| `1.0` | `0.999034` | `0.5` to displayed precision | `5.16006e-27` |

The critical seed itself has no positive-time crossing: it approaches equal allocation from the left-leading side. Its physical role is as the parameter point from which the nearby spectral-cancellation construction generates three simple crossings beyond an arbitrarily prescribed cutoff. This distinction is important when interpreting the critical benchmark.

## 4. Numerical method and checks

- The layered eigenproblem was solved using the exact constant-layer transfer matrix for `(y,Dy')`.
- Candidate eigenvalues were bracketed by a dense scan in `k=sqrt(lambda)` and refined with SciPy `brentq`.
- Eigenfunction norms were integrated analytically on each constant-diffusivity layer.
- 500 modes were generated for each benchmark. The sampled observables at `t>=0.01` were compared with 40-mode truncations; the differences rounded to zero at double precision at the listed checkpoints. The 500-mode results are retained in the CSV files.
- The plots start at `t=0.01`, where this post-processing spectral representation is well resolved. The earlier short-time regime is already handled by the project's separate contour/Chernoff and interval certificates.
- The certified crossing-time brackets and the S11/S12/S13 proofs remain the authoritative proof records. The new `A_L`, `A_R`, `C`, `Phi_L`, `j_L`, and `j_R` values are floating-point post-processing estimates, not new interval-certified bounds.

## 5. Reproducibility

The script, input parameters, 500-mode spectra, derived CSVs, SVG figures, PNG previews, run output, and SHA-256 manifest are archived alongside this report. The run used Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8, Linux x86_64 (kernel 6.18.64), and one OpenBLAS thread. No external dataset or random seed was used.

## 6. Next physical questions enabled by this reconstruction

1. Compare `C(t)` and `Phi_L(t)` at fixed operating horizons, rather than comparing only crossing counts.
2. Compute the parameter sensitivities of `C(t_op)` and `Phi_L(t_op)` using the existing Duhamel and boundary-local-time formulas.
3. Separate the effect of changing eigenvalues from changing modal amplitudes by evaluating `lambda_n` and `alpha_{Ln}, alpha_{Rn}` under controlled parameter perturbations.
4. Use the crossing table to quantify the lag between instantaneous flux reversal and cumulative allocation reversal.
