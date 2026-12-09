# S11 independent interval Krawczyk replay

**Date:** 2026-12-09  
**Repository:** lm846802297-bit/three-layer-fick-diffusion  
**Branch:** submission-readiness-review-2026-12-09  
**Source commit:** 808d64a07d6f11fb2b1599dcf64a2a41e35ffc73  
**Scope:** fresh execution of the archived S11 late-triple program, full extraction of the four-dimensional interval Krawczyk data, and interval verification of the transverse static-imbalance derivative.

## 1. Acceptance criteria

The replay is accepted when all of the following hold:

1. The source and dependency blobs match the Git objects identified by the S11 audit.
2. The archived program completes with exit status zero and reproduces its archived output byte-for-byte.
3. The interval Jacobian satisfies the Krawczyk contraction bound.
4. The Krawczyk image lies inside the concentric half-radius box in all four coordinates.
5. The two spectral derivatives used in the Schur complement are interval-separated from zero.
6. The static-tie transverse derivative with respect to the physical diffusivity parameter is interval-positive.

## 2. Pinned source and reproducibility

The following source Git blobs were fetched from the pinned PR branch and verified locally with git hash-object:

| File | Git blob SHA-1 | SHA-256 |
|---|---|---|
| research/late_triple.py | 56e2e5a08c2386371729ac111d8a3ea5e11331ee | 46f836c523a47d8622111be1812fb8c89ad84e6036082b25f71bec48145956f1 |
| research/fold.py | 6ecd42eeed5097d6221102992bd01f8306763acd | e54bd718539ebd001c45e6f4098645f023e0a19e95165103d6101be66527d018 |
| research/late_triple_output.txt | 2d544f0be17a0d046a0f27dabc6693f49e71e204 | 6f3ddc64e080adf46e7e7bffb1f6ff198010439a359fbb6b1d77c8aa0fbfd641 |

The fresh replay command was:

    OPENBLAS_NUM_THREADS=1 python late_triple.py

The fresh stdout has the same SHA-256 as the archived output. The run exited with status zero in 5.58 s (5.16 s user CPU, 0.41 s system CPU); maximum resident set size was 126600 KiB.

Environment:

- Linux x86_64, kernel 6.18.64, KVM virtual machine.
- AMD EPYC 9V74 80-Core Processor; 5 visible CPUs; 6090644 KiB total memory.
- Python 3.13.5, mpmath 1.3.0, NumPy 2.3.5, SciPy 1.17.0.
- OPENBLAS_NUM_THREADS=1; CPU execution; no external input dataset and no random seed.

The native stdout reproduces all six archived checks: Krawczyk inclusion, 140-mode isolation, short-time strict lead, 70-slab intermediate positivity, third-mode late positivity, and the weighted three-derivative spectral-tail bound.

## 3. Four-dimensional interval certificate

The Krawczyk variables are

\[
X=(h,\kappa,\lambda_1,\lambda_2),
\]

with box radius \(10^{-58}\) in each coordinate. Point arithmetic uses 88 decimal digits; interval arithmetic uses 82 decimal digits. The center is

\[
\begin{aligned}
h_*&=0.2044886870114622400707267686711452881733642922991264288106256542\ldots,\\
\kappa_*&=7.6171345835012762252984062182696462692550358867421100338078433095\ldots,\\
\lambda_1&=7.1840516344815806283431271806242716392773370000209509334448347261\ldots,\\
\lambda_2&=26.0376613378845944323033701350739150295659907961102626970728900322\ldots.
\end{aligned}
\]

The diagnostic output records all four interval endpoints, the point Jacobian, its inverse preconditioner, the full interval Jacobian, the residual enclosure, the interval matrix \(I-YJ(X)\), the Newton correction, and the Krawczyk image.

The point determinant is

\[
\det J(x_*)=0.0196287090326447567002697431217228752866098877744349869000882\ldots.
\]

The condition numbers are \(2469.685836631786\ldots\) in the 2-norm and \(1565.701941618693\ldots\) in the infinity norm.

The interval row sums satisfy

\[
\boxed{\|I-YJ(X)\|_\infty<1.788\times10^{-42}<10^{-3}.}
\]

The Krawczyk image satisfies, componentwise,

\[
K(X)-x_*\subset(-3.611\times10^{-80},\,3.611\times10^{-80}),
\]

whereas the half-radius allowance is \(5\times10^{-59}\). All four componentwise inclusion assertions pass. This supplies the contraction and strict inclusion required by the Krawczyk theorem, establishing a unique zero of the four-equation system in the certified box and nonsingularity of its Jacobian there.

## 4. Nonzero spectral factors and the physical transverse direction

The interval Jacobian directly encloses the two spectral derivatives used in the Schur complement:

\[
W_\lambda(\lambda_1)\subset
[-4.98717049239317146617\ldots,-4.98717049239317146617\ldots],
\]

\[
c_\lambda(\lambda_2)\subset
[-0.10398355513538349420\ldots,-0.10398355513538349420\ldots].
\]

Both intervals are strictly negative. The exact interval endpoints are in the diagnostic output.

On the static-tie surface,

\[
B_*(h)=\frac{1/2-h}{1/2-h/4},
\qquad
\partial_Bd_\infty=
\frac{1/2-h}{B_*^2(\mathcal R_L+\mathcal R_R)}.
\]

Evaluating this expression over the certified \((h,\kappa)\) box gives

\[
\boxed{
\partial_Bd_\infty\in
[0.5400427409358710923309150477019885489613\ldots,
 0.5400427409358710923309150477019885489614\ldots]
\subset(0,\infty).
}
\]

Thus \(B\) is a certified transverse physical direction. The Schur complement

\[
\det D\mathcal F
=\pm W_\lambda(\lambda_1)c_\lambda(\lambda_2)
\det D_{(h,\kappa)}(\chi_1,Q)
\]

and the Krawczyk nonsingularity establish independence of \(d\chi_1,dQ\) along the static-tie surface. The normalized eigenfunction identities give

\[
dc_1=-\frac{\kappa}{\lambda_1N_1}\,d\chi_1,
\qquad
dc_2=\frac{\kappa}{\lambda_2N_2}
\left(1+\frac be\right)\frac{b c_\lambda}{W_\lambda}\,dQ,
\]

with nonzero prefactors. The independently recorded 70-digit reduced-Jacobian determinant is

\[
\det D_{(h,\kappa)}(\chi_1,Q)
=0.037850608024184753244052762413078886\ldots.
\]

Consequently, in the three-parameter physical subfamily with \(D_1=4\) and \(D_3=1\) fixed,

\[
\boxed{\det D_{(B,h,\kappa)}(d_\infty,c_1,c_2)\ne0.}
\]

The inverse function theorem therefore gives the required local physical parameter chart.

## 5. Replay result

All six predeclared acceptance criteria pass. The S11 interval archive gap is closed: the exact source fingerprints, runtime and hardware record, native replay output, complete interval matrix data, preconditioner, Krawczyk image, and local-coordinate transverse derivative are now preserved together.

The replay adds no changes to main; the archive is attached to the existing submission-readiness PR branch. S12 remains a separate proof task.

## 6. Archive inventory

- S11_KRAWCZYK_REPLAY_MANIFEST_2026-12-09.json: source, input, environment, runtime, and hash manifest.
- S11_KRAWCZYK_REPLAY_OUTPUT_2026-12-09.txt: fresh native stdout.
- S11_KRAWCZYK_REPLAY_RESOURCE_LOG_2026-12-09.txt: resource and exit-status log.
- S11_KRAWCZYK_DIAGNOSTICS_2026-12-09.py: reproducible interval-matrix extraction and assertions.
- S11_KRAWCZYK_DIAGNOSTICS_OUTPUT_2026-12-09.txt: complete interval matrices and Krawczyk image.
