# S11 independent interval Krawczyk replay

**Date:** 2026-12-09  
**Repository:** lm846802297-bit/three-layer-fick-diffusion  
**Branch:** submission-readiness-review-2026-12-09  
**Source snapshot:** branch head e4c7fceb14af0e4652f067902af658a3539b95cb  
**Scope:** clean execution of the pinned original S11 program, exact output comparison, extraction of the four-dimensional interval Jacobian and Krawczyk image, and interval evaluation of the physical transverse derivative.

## 1. Acceptance criteria

The replay passes if:

1. Local Git blob hashes of the original program, dependency, and archived output match the repository blob IDs.
2. A fresh process exits with status zero and its stdout matches the archived output byte-for-byte.
3. The interval Jacobian is evaluated on the radius-\(10^{-58}\) four-dimensional box.
4. The infinity row-sum bound for \(I-YJ(X)\) is below \(10^{-3}\).
5. The Krawczyk image is contained in the concentric half-radius box in all four coordinates.
6. \(W_\lambda(\lambda_1)\), \(c_\lambda(\lambda_2)\), and \(\partial_Bd_\infty\) are interval-separated from zero with the signs required by the Schur-complement argument.

All six criteria pass.

## 2. Pinned source and exact replay

The files were fetched from the PR branch and reconstructed in the execution directory. Their local Git object hashes match the repository:

| File | Git blob SHA-1 | SHA-256 |
|---|---|---|
| research/late_triple.py | 56e2e5a08c2386371729ac111d8a3ea5e11331ee | 46f836c523a47d8622111be1812fb8c89ad84e6036082b25f71bec48145956f1 |
| research/fold.py | 6ecd42eeed5097d6221102992bd01f8306763acd | e54bd718539ebd001c45e6f4098645f023e0a19e95165103d6101be66527d018 |
| research/late_triple_output.txt | 2d544f0be17a0d046a0f27dabc6693f49e71e204 | 6f3ddc64e080adf46e7e7bffb1f6ff198010439a359fbb6b1d77c8aa0fbfd641 |

The command was

    OPENBLAS_NUM_THREADS=1 /usr/bin/time -v python late_triple.py

The process exited with status 0. The fresh stdout is byte-identical to the archived native output; both have SHA-256

    6f3ddc64e080adf46e7e7bffb1f6ff198010439a359fbb6b1d77c8aa0fbfd641

The run reproduced all six native checks: Krawczyk inclusion, 140-mode isolation, strict short-time lead, 70-slab intermediate positivity, third-mode late positivity, and the weighted three-derivative spectral-tail bound.

## 3. Actual execution environment

- OS: Linux x86_64, kernel 6.18.64, KVM virtual machine.
- CPU: AMD EPYC 9V74 80-Core Processor; 5 visible CPUs.
- Memory visible to the container: 6,090,644 KiB.
- Python: 3.13.5.
- mpmath: 1.3.0; NumPy: 2.3.5; SciPy: 1.17.0.
- CPU-only execution; OPENBLAS_NUM_THREADS=1.
- User CPU time: 4.83 s; system CPU time: 0.37 s; elapsed time: 5.21 s.
- Maximum resident set: 126,736 KiB.
- No external input dataset and no random seed; model parameters and initial root guesses are embedded in the pinned source.

The replay resource log SHA-256 is
2fa39e786d8a2ce3380ae136e41dee9367527621507dbba3af6fa3051a17ad68.

The independent interval-diagnostic script was also executed with the same 88/82-digit settings. It exited with status 0 in 1.23 s (1.04 s user CPU, 0.18 s system CPU; maximum resident set 125,712 KiB). Its resource-log SHA-256 is
712fb2009ecd029c5ec6061496226715c0d208d89d6ec32306456e154b879f54.

## 4. Four-dimensional Krawczyk certificate

The variables are \(X=(h,\kappa,\lambda_1,\lambda_2)\), with radius \(10^{-58}\) in each coordinate. Point arithmetic uses 88 decimal digits; interval arithmetic uses 82 decimal digits. The center is

\[
\begin{aligned}
h_*&=0.20448868701146224007072676867114528817336429229912642881062565420825124069295102\ldots,\\
\kappa_*&=7.6171345835012762252984062182696462692550358867421100338078433095318608740651008\ldots,\\
\lambda_1&=7.184051634481580628343127180624271639277337000020950933444834726114432544272278\ldots,\\
\lambda_2&=26.037661337884594432303370135073915029565990796110262697072890032245681563025911\ldots.
\end{aligned}
\]

The point Jacobian determinant is

\[
\det J(x_*)=
0.01962870903264475670026974312172287528660988777443498690008816164777608\ldots.
\]

Its condition numbers are \(2469.685836631786\ldots\) in the 2-norm and \(1565.701941618694\ldots\) in the infinity norm.

The diagnostic script computes the interval Jacobian \(J(X)\) by interval automatic differentiation, takes \(Y=J(x_*)^{-1}\) as the point preconditioner, and evaluates

\[
R=I-YJ(X),\qquad
K(X)=x_*-YF(x_*)+R(X-x_*).
\]

The four row-sum intervals have upper endpoints

\[
8.145327151970\times10^{-44},\quad
1.709803675959\times10^{-42},\quad
1.072320859411\times10^{-42},\quad
1.787330102597\times10^{-42}.
\]

Thus

\[
\boxed{\|I-YJ(X)\|_\infty<1.787331\times10^{-42}<10^{-3}.}
\]

The Krawczyk image displacement from the center is enclosed componentwise by

\[
\begin{aligned}
h:\;&[-1.280712328260\times10^{-81},\ 1.136580715755\times10^{-81}],\\
\kappa:\;&[-3.452569826408\times10^{-80},\ 3.030881908679\times10^{-80}],\\
\lambda_1:\;&[-2.075495220074\times10^{-80},\ 1.818529145208\times10^{-80}],\\
\lambda_2:\;&[-3.610702795557\times10^{-80},\ 3.136303888112\times10^{-80}].
\end{aligned}
\]

The allowed half-radius is \(5\times10^{-59}\). All four components are strictly inside it. The point Jacobian, inverse preconditioner, full interval Jacobian, residual, row-sum enclosures for I-YJ(X), and componentwise Krawczyk image displacement intervals are preserved in the diagnostics summary file. The executable diagnostic script additionally prints the Newton correction and Krawczyk image.

## 5. Spectral derivatives and physical transverse direction

The interval Jacobian gives

\[
W_\lambda(\lambda_1)\subset
[-4.98717049239317146617655829523685102000146052494368955684568399287708248840432,
 -4.98717049239317146617655829523685102000146052494368955683022215575910046705176],
\]

and

\[
c_\lambda(\lambda_2)\subset
[-0.103983555135383494200663361148691065034239642243745589096271781801027184029087,
 -0.103983555135383494200663361148691065034239642243745589096267514457780266331053].
\]

Both are strictly negative.

On the static-tie surface,

\[
B_*(h)=\frac{1/2-h}{1/2-h/4},\qquad
\partial_Bd_\infty=
\frac{1/2-h}{B_*^2(\mathcal R_L+\mathcal R_R)}.
\]

Interval evaluation over the certified \((h,\kappa)\) box gives

\[
\boxed{
\partial_Bd_\infty\in
[0.540042740935871092330915047701988548961302031377080713141507643225316628292059,
 0.540042740935871092330915047701988548961302031377080713143030055635371378993696]
\subset(0,\infty).
}
\]

The corresponding static-tie diffusivity interval is

\[
B_*\in
[0.658333502776262939855125779869962533349232234513823961153942006802961153266795,
 0.658333502776262939855125779869962533349232234513823961154460893369598564473330].
\]

The branch resistances are both enclosed near
\(0.631282963303024912788188619567429030778222287628\).

Together with the Schur complement

\[
\det D\mathcal F
=\pm W_\lambda(\lambda_1)c_\lambda(\lambda_2)
\det D_{(h,\kappa)}(\chi_1,Q),
\]

the two nonzero modal coefficient prefactors, and the 70-digit reduced-Jacobian determinant already recorded in the S11 analytical audit,

\[
\det D_{(h,\kappa)}(\chi_1,Q)
=0.037850608024184753244052762413078886\ldots,
\]

this establishes

\[
\boxed{\det D_{(B,h,\kappa)}(d_\infty,c_1,c_2)\ne0.}
\]

## 6. Final status

The original S11 Krawczyk program has now been executed from the exact pinned source in a fresh Linux process. Its native output matches the archived output byte-for-byte. The interval Jacobian, preconditioner, row-sum enclosures, residual, and Krawczyk image displacement are recorded in the diagnostic summary. The archived executable script regenerates the full contraction matrix, Newton correction, and Krawczyk image.

**S11 interval replay: PASS.**  
**S11 physical parameter rank: PASS.**  
The PR remains unmerged; the main branch is unchanged.
