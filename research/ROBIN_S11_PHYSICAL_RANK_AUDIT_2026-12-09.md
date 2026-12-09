# S11 physical rank audit and S13 spectral-index correction

**Date:** 2026-12-09  
**Branch:** `submission-readiness-review-2026-12-09`  
**Scope:** S11 analytical Schur-complement audit, independent high-precision numerical spot check, and correction of the S13 Neumann eigenvalue indexing. No new modal scan or interval spectral calculation was performed.

## 1. S11.1 analytical bridge

The physical map is
[
(B,h,kappa)longmapsto(d_\infty,c_1,c_2),
]
where (B=D_2). On the static-tie surface,
[
B_*(h)=\frac{1/2-h}{1/2-h/4},
qquad
\partial_Bd_\infty=
\frac{1/2-h_*}{B_*^2(\mathcal R_L+\mathcal R_R)}>0.
]
Thus (B) is transverse to the static-tie surface. It remains to show that (c_1,c_2) are independent along that surface.

The Krawczyk system is
[
\mathcal F(h,\kappa,\lambda_1,\lambda_2)
=
(W(\lambda_1),\chi_1,a(\lambda_2),c(\lambda_2)),
\qquad
\chi_1=a(\lambda_1)-c(\lambda_1).
]
At the critical point, (W(\lambda_1)=0), (chi_1=0), and
(a(\lambda_2)=c(\lambda_2)=0). The spectral roots are simple:
(W_\lambda(\lambda_1)\ne0) and (c_\lambda(\lambda_2)\ne0).

Eliminating the two spectral roots gives the reduced functions
[
\chi_1(h,\kappa),\qquad Q(h,\kappa)=a(\lambda_R),
\quad c(\lambda_R)=0.
]
The Schur complement identity is
[
\det D\mathcal F
=\pm W_\lambda(\lambda_1)c_\lambda(\lambda_R)
\det D_{(h,\kappa)}(\chi_1,Q).
]
Therefore the certified nonsingularity of (D\mathcal F), together with the two nonzero spectral derivatives, implies that (d\chi_1,dQ) are independent.

### First mode

For the left-wall-normalized eigenfunction (u_1), put
(N_1=\int_0^1u_1^2). Then
[
c_1=\frac{\kappa}{\lambda_1N_1}
u_1(1/2)[u_1(0)-u_1(1)].
]
Since (u_1(0)=1), (u_1(1)=a/c), and at the tie (a=c=u_1(1/2)>0),
[
dc_1=-\frac{\kappa}{\lambda_1N_1}\,d\chi_1\ne0.
]

### Second mode

At the critical second mode, (u_2(1/2)=a(\lambda_2)=0),
(u_2(0)=1), and (u_2(1)=-b/e). With
(N_2=\int_0^1u_2^2),
[
c_2=\frac{\kappa}{\lambda_2N_2}
u_2(1/2)[u_2(0)-u_2(1)].
]
The total differential of the source amplitude is
[
d a(\lambda_{\rm eig})
=\frac{b c_\lambda}{W_\lambda}\,dQ.
]
Hence
[
dc_2=
\frac{\kappa}{\lambda_2N_2}
\left(1+\frac be\right)
\frac{b c_\lambda}{W_\lambda}\,dQ.
]
All factors are nonzero: (b\ne0), (c_\lambda\ne0),
(W_\lambda\ne0), and (1+b/e=u_2(0)-u_2(1)\ne0) because
the second-mode wall values have opposite signs. Thus (dc_2) is a
nonzero multiple of (dQ). The two tangential differentials
(dc_1,dc_2) are independent, and the transverse (B) direction
gives
[
\operatorname{rank}D_{(B,h,\kappa)}(d_\infty,c_1,c_2)=3.
]

The manuscript now writes the left-normalized eigenfunction and its
(L^2) norm explicitly in both coefficient differentials, removing
the previous normalization ambiguity.

## 2. Independent high-precision numerical spot check

I independently reimplemented the four scalar equations using the
same physical transfer matrices and solved them at 70 decimal digits.
The resulting point is
[
egin{aligned}
h_*&=0.20448868701146224007072676867114528817\
\kappa_*&=7.61713458350127622529840621826964626926\
B_*&=0.65833350277626293985512577986996253335\
\lambda_1&=7.18405163448158062834312718062427163928\
\lambda_2&=26.03766133788459443230337013507391502957.
end{aligned}
]
The ordinary high-precision Jacobian checks give
[
\det D\mathcal F\simeq0.01962870903264475670027,
qquad
\operatorname{cond}(D\mathcal F)\simeq2469.69.
]
The reduced Jacobian is
[
D_{(h,\kappa)}(\chi_1,Q)\simeq
\begin{pmatrix}
-0.46483439317934&0.03165723793013\\
-2.35085984604536&0.07867559285431
\end{pmatrix},
]
with determinant
[
\det D_{(h,\kappa)}(\chi_1,Q)
\simeq0.03785060802418475324405.
]
The root residuals for (chi_1,Q) are below (10^{-70}) in this
spot check. These ordinary high-precision values corroborate the
Schur-complement algebra; they are not a replacement for the
interval Krawczyk certificate.

## 3. Existing Krawczyk certificate and archive audit

The repository contains:
- `research/late_triple.py`, Git blob
  `56e2e5a08c2386371729ac111d8a3ea5e11331ee`;
- `research/late_triple_output.txt`, Git blob
  `2d544f0be17a0d046a0f27dabc6693f49e71e204`;
- `research/fold.py`, Git blob
  `6ecd42eeed5097d6221102992bd01f8306763acd`.

The source uses 88-digit mpmath point arithmetic, 82-digit mpmath
interval arithmetic, and interval automatic differentiation. For a
box of radius (10^{-58}), it checks
[
\|I-YD\mathcal F(X)\|_\infty<10^{-3}
]
and that the Krawczyk image is contained in the concentric box of
half-radius. This is the correct inclusion/contraction structure.
The recorded native output says:
`PASS Krawczyk and nonsingular Jacobian, radius 1.0e-58`.

The archived output is terse: it does not print the four interval
endpoints, preconditioner matrix, interval Jacobian, or Krawczyk image.
The source and Git blob identifiers are available, but a dedicated
S11 provenance JSON with SHA-256 source fingerprints, exact runtime
versions, root-box endpoints, and native interval matrix output is
still needed for a complete third-party replay package.

## 4. S13 correction discovered during this audit

The earlier S13 text used the Neumann eigenvalue sequence as
(\pi^2n^2) with indexing beginning at (n=1). The correct Neumann
eigenvalues on ([0,1]) are (\pi^2(n-1)^2). The S13 source has
therefore been corrected:
[
\lambda_n\ge D_-\pi^2(n-1)^2,quad n\ge2.
]
The first mode is separately bounded using the Robin form:
[
\lambda_1\ge\frac12\min(D_-,\kappa_-)=:\lambda_*>0.
]
Consequently one may take
[
k_* =\min(\sqrt{\lambda_*},\pi\sqrt{D_-}),
qquad
b=\min(\lambda_*,D_-\pi^2/4),
]
so that (k_n\ge k_*>0) and (\lambda_n\ge bn^2) for every
(n\ge1). The compact diffusivity range already contains (D=1),
as required for the symmetric boundary argument.

## 5. Status

- S11 Schur-complement identity: **analytically verified**.
- (dc_1\propto d\chi_1): **analytically verified with the norm factor explicit**.
- (dc_2\propto dQ): **analytically verified with the nonzero prefactor explicit**.
- Physical map rank three: **supported by the existing interval Krawczyk certificate and independently corroborated by a 70-digit Jacobian check**.
- Full third-party Krawczyk provenance: **archive completion still required**.
- S13 Neumann-indexing issue: **corrected in the manuscript source**.

No spectral root scan, modal residue scan, or Krawczyk recomputation was performed in this audit.
