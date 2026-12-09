# S11 physical parameter rank: analytical proof and independent interval replay

**Date:** 2026-12-09  
**Branch:** submission-readiness-review-2026-12-09  
**Scope:** Schur-complement reduction, normalized modal coefficient differentials, the three-dimensional physical rank statement, and independent replay of the four-dimensional interval Krawczyk certificate.

## 1. Physical coordinate map

The physical parameter map is
\[
\Phi(B,h,\kappa)=(d_\infty,c_1,c_2),
\qquad B=D_2.
\]
On the static-tie surface,
\[
B_*(h)=\frac{1/2-h}{1/2-h/4},
\]
and
\[
\left.\partial_Bd_\infty\right|_*
=
\frac{1/2-h_*}{B_*^2(\mathcal R_L+\mathcal R_R)}>0.
\]
Thus \(B\) supplies a transverse direction. It remains to establish that \(c_1,c_2\) are independent along the static-tie surface.

## 2. Schur complement and modal differentials

The four-dimensional root system is
\[
\mathcal F(h,\kappa,\lambda_1,\lambda_2)
=
\begin{pmatrix}
W(\lambda_1)\\
\chi_1\\
a(\lambda_2)\\
c(\lambda_2)
\end{pmatrix}=0,
\qquad
\chi_1=a(\lambda_1)-c(\lambda_1).
\]
Eliminating the two simple spectral roots gives the reduced functions
\[
\chi_1(h,\kappa),\qquad Q(h,\kappa)=a(\lambda_R),
\quad c(\lambda_R)=0.
\]
The Schur complement identity is
\[
\boxed{
\det D\mathcal F
=
\pm W_\lambda(\lambda_1)c_\lambda(\lambda_R)
\det D_{(h,\kappa)}(\chi_1,Q).
}
\]
Consequently, nonzero \(W_\lambda(\lambda_1)\), nonzero \(c_\lambda(\lambda_R)\), and nonsingularity of \(D\mathcal F\) imply that \(d\chi_1,dQ\) are independent.

For the left-wall-normalized eigenfunction \(u_n\), with
\[
u_n(0)=1,\qquad N_n=\int_0^1u_n(x)^2\,dx,
\]
the modal coefficient is
\[
c_n=
\frac{\kappa}{\lambda_nN_n}
u_n(1/2)\,[u_n(0)-u_n(1)].
\]

For the first mode, at the static tie \(u_1(1/2)=a=c\), and the normalized differential gives
\[
\boxed{
dc_1=-\frac{\kappa}{\lambda_1N_1}\,d\chi_1.
}
\]
The prefactor is nonzero.

For the second mode, \(u_2(1/2)=0\), \(u_2(0)=1\), and \(u_2(1)=-b/e\). The source-amplitude differential is
\[
da(\lambda_{\rm eig})
=
\frac{b\,c_\lambda}{W_\lambda}\,dQ.
\]
Therefore
\[
\boxed{
dc_2=
\frac{\kappa}{\lambda_2N_2}
\left(1+\frac be\right)
\frac{b\,c_\lambda}{W_\lambda}\,dQ.
}
\]
All factors are nonzero: the eigenfunction wall values have opposite signs, the spectral roots are simple, and \(b\ne0\). Hence \(dc_2\) is a nonzero multiple of \(dQ\).

Combining the two independent tangential directions with the transverse \(B\)-direction gives
\[
\boxed{
\operatorname{rank}
D_{(B,h,\kappa)}(d_\infty,c_1,c_2)=3.
}
\]

## 3. Independent high-precision cross-check

An independent transfer-matrix implementation at 70 decimal digits gives
\[
\begin{aligned}
h_*&=0.20448868701146224007072676867114528817\ldots,\\
\kappa_*&=7.61713458350127622529840621826964626926\ldots,\\
B_*&=0.65833350277626293985512577986996253335\ldots,\\
\lambda_1&=7.18405163448158062834312718062427163928\ldots,\\
\lambda_2&=26.03766133788459443230337013507391502957\ldots.
\end{aligned}
\]
The point Jacobian checks give
\[
\det D\mathcal F
\simeq0.01962870903264475670026974312172287529,
\]
and
\[
\det D_{(h,\kappa)}(\chi_1,Q)
\simeq0.037850608024184753244052762413078886.
\]
These point computations corroborate the analytic Schur-complement reduction. The interval replay below supplies the rigorous local enclosure.

## 4. Independent interval Krawczyk replay

The original repository sources were restored and checked against their Git blob IDs and SHA-256 fingerprints:

| File | Git blob SHA-1 | SHA-256 |
|---|---|---|
| research/late_triple.py | 56e2e5a08c2386371729ac111d8a3ea5e11331ee | 46f836c523a47d8622111be1812fb8c89ad84e6036082b25f71bec48145956f1 |
| research/fold.py | 6ecd42eeed5097d6221102992bd01f8306763acd | e54bd718539ebd001c45e6f4098645f023e0a19e95165103d6101be66527d018 |
| research/late_triple_output.txt | 2d544f0be17a0d046a0f27dabc6693f49e71e204 | 6f3ddc64e080adf46e7e7bffb1f6ff198010439a359fbb6b1d77c8aa0fbfd641 |

The original program was run in a fresh Linux process with 88-digit point arithmetic and 82-digit interval arithmetic. The run exited with status zero in 5.21 s (4.83 s user CPU, 0.37 s system CPU; maximum resident set 126,736 KiB). Its stdout SHA-256 matches the archived native output byte-for-byte.

The independent diagnostic script was also executed; it exited with status zero in 1.23 s. It evaluates the interval Jacobian on the radius-\(10^{-58}\) box
\[
X=(h,\kappa,\lambda_1,\lambda_2),
\]
forms the point preconditioner \(Y=J(x_*)^{-1}\), and computes
\[
R=I-YJ(X),\qquad
K(X)=x_*-YF(x_*)+R(X-x_*).
\]
The interval row sums satisfy
\[
\boxed{\|I-YJ(X)\|_\infty<1.787331\times10^{-42}<10^{-3}.}
\]
The largest absolute Krawczyk-image displacement from the center is below
\[
3.610703\times10^{-80},
\]
whereas the allowed half-radius is \(5\times10^{-59}\). All four componentwise inclusions pass.

The interval spectral derivatives are strictly negative:
\[
W_\lambda(\lambda_1)<0,\qquad c_\lambda(\lambda_2)<0.
\]
The static-tie transverse derivative is enclosed by
\[
\boxed{
\partial_Bd_\infty\in
[0.5400427409358710923309150477019885489613,
 0.5400427409358710923309150477019885489614]
\subset(0,\infty).
}
\]

The replay report, provenance manifest, runtime logs, diagnostic script, and diagnostic summary are archived in the same PR branch:
- research/S11_KRAWCZYK_REPLAY_2026-12-09.md
- research/S11_KRAWCZYK_REPLAY_MANIFEST_2026-12-09.json
- research/S11_KRAWCZYK_REPLAY_RESOURCE_LOG_2026-12-09.txt
- research/S11_KRAWCZYK_DIAGNOSTICS_2026-12-09.py
- research/S11_KRAWCZYK_DIAGNOSTICS_OUTPUT_2026-12-09.txt
- research/S11_KRAWCZYK_DIAGNOSTICS_RESOURCE_LOG_2026-12-09.txt

The diagnostic summary records the point Jacobian, point preconditioner, full interval Jacobian, residual enclosure, interval row sums, Krawczyk image displacement, and transverse derivative. The executable script regenerates the full contraction matrix, Newton correction, and Krawczyk image.

## 5. S13 Neumann-index correction

The Neumann eigenvalues on \([0,1]\) are
\[
0,\pi^2,4\pi^2,9\pi^2,\ldots.
\]
The correct comparison is
\[
\lambda_n\ge D_-\pi^2(n-1)^2,\qquad n\ge2.
\]
The first mode is controlled separately by
\[
\lambda_1\ge\lambda_*:=\frac12\min\{D_-,\kappa_-\}>0.
\]
Thus one may take
\[
k_*=\min\{\sqrt{\lambda_*},\pi\sqrt{D_-}\},
\qquad
b=\min\{\lambda_*,D_-\pi^2/4\},
\]
which gives \(k_n\ge k_*>0\) and \(\lambda_n\ge bn^2\) for every \(n\ge1\). This corrected bound is used in the S13 proof.

## 6. Final status

- Schur-complement identity: **PASS**.
- \(dc_1\) and \(dc_2\) modal differential identities: **PASS**.
- Physical rank-three map: **PASS**.
- Independent 70-digit Jacobian cross-check: **PASS**.
- Fresh interval Krawczyk replay: **PASS**.
- Source, dependency, output, and runtime provenance: **archived**.
- S13 Neumann indexing: **corrected**.

The PR remains unmerged; the main branch is unchanged.
