# Hellmann--Feynman and Duhamel response audit

**Date:** 2026-12-10  
**Benchmark:** finite-three-crossing configuration  
**Parameters:** D1=625, D2=100/121, D3=1, z=0.0868, kappa_L=kappa_R=6.5.

## 1. Hellmann--Feynman spectral response

For normalized eigenfunctions, the quadratic-form derivatives are

\[
\partial_{D_i}\lambda_n=\int_{I_i}|\phi_n'|^2dx,\quad
\partial_{\kappa_L}\lambda_n=|\phi_n(0)|^2,\quad
\partial_{\kappa_R}\lambda_n=|\phi_n(1)|^2,
\]

and for the moving interface

\[
\partial_z\lambda_n=q_n(z)^2(1/D_2-1/D_1),\qquad q_n=D\phi_n'.
\]

The first-three-mode eigenvalue elasticities are:

| Parameter | E_lambda1 | E_lambda2 | E_lambda3 |
|---|---:|---:|---:|
| D1 | 0.000184041 | 0.000157894 | 0.0000719130 |
| D2 | 0.263937 | 0.291361 | 0.323820 |
| D3 | 0.289020 | 0.312352 | 0.379357 |
| z | 0.126927 | 0.074483 | 0.00701729 |
| kappa_L | 0.222101 | 0.250143 | 0.185030 |
| kappa_R | 0.224758 | 0.145987 | 0.111721 |

The HF derivatives were compared with centered finite differences after independently re-solving the spectrum at relative step 2e-5. For the first 20 modes, maximum relative discrepancies are 1.84e-7 for D1, 7.10e-10 for D2, 3.36e-10 for D3, 1.71e-9 for z, 4.63e-8 for kappa_L, and 8.71e-10 for kappa_R.

## 2. Duhamel response of finite-time capture

For G(t)=exp(-t A_theta),

\[
\partial_\theta G(t)=-\int_0^tG(t-s)(\partial_\theta A_\theta)G(s)\,ds.
\]

Inserting this into the boundary-flux representation of cumulative capture gives the double-time Duhamel formula recorded in the supplementary material. In the eigenbasis, the finite-mode kernel is

\[
K_{mn}(t)=\int_0^t ds\int_0^sdu\,e^{-\lambda_m(s-u)-\lambda_nu}.
\]

The numerical check used 500 modes, 512-point Gauss--Legendre quadrature per layer, and a centered finite-difference step 2e-5. The spectrum was independently re-solved at each perturbed parameter. At t=0.03,0.1,0.7, the Duhamel and finite-difference derivatives of C and Phi_L agree with the following maximum relative discrepancies:

| Parameter | dC | dPhi_L |
|---|---:|---:|
| D2 | 6.99e-4 | 1.64e-3 |
| kappa_L | 4.02e-3 | 4.93e-4 |

The Duhamel calculation is an independent finite-mode check of the response identities, not an interval enclosure. The manuscript reports only these two clean representative comparisons. The full exploratory output for all six parameters is retained in hf_duhamel_results.json; interface-motion Duhamel convergence is not used for a numerical claim in this audit.

## 3. Numerical protocol and provenance

- Model/source: spectral_model.py, using the three-layer transfer matrix and analytic layerwise state propagation.
- Duhamel/HF driver: hf_duhamel_check.py.
- Mode count: 500.
- Quadrature: 512 Gauss--Legendre points per layer.
- Finite-difference step: 2e-5 relative.
- Operating times: 0.03, 0.1, 0.7.
- Runtime: 9.26 s.
- Environment: Linux x86_64, Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, 5 visible CPUs, CPU-only.

Files and SHA-256 values are listed in SHA256SUMS. The derivation has been inserted into the supplementary TeX source, and the spectral interpretation has been added to the main-text Discussion. The exact source revision is recorded by the GitHub commit history on this research branch.
