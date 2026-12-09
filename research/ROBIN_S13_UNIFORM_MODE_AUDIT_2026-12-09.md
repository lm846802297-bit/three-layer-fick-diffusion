# S13 uniform two-layer modal estimate: independent proof audit

**Date:** 2026-12-09  
**Source commit:** de2a51cb28d11959df62798f096bdcaeff52952f  
**Scope:** analytic verification of the uniform modal estimates used by the two-layer obstruction and final build verification. No new spectral roots, residues, scans, or interval certificates were computed.

## 1. Uniform modal estimate

For the two-layer midpoint-source model, let the diffusivity be \(D\) on \(0\le x\le h\) and \(1\) on \(h\le x\le1\), with \(h\in[0,1/2]\), \(D\in[D_-,D_+]\), and common Robin reactivity \(\kappa\in[\kappa_-,\kappa_+]\), where
\[
0<D_-\le1\le D_+<\infty,\qquad 0<\kappa_-\le\kappa_+<\infty.
\]
On this compact parameter set, the proof establishes constants \(N_*>0\), \(Y^*<\infty\), and \(k_*>0\), independent of the mode and parameters, such that
\[
N_n=\int_0^1 y_n(x)^2\,dx\ge N_*,
\qquad |y_n(1)|\le Y^*,
\qquad k_n=\sqrt{\lambda_n}\ge k_*.
\]
The characteristic transversality identity
\[
F_k(k_n)=-\frac{2N_n}{y_n(1)}
\]
therefore gives
\[
|F_k(k_n)|\ge\frac{2N_*}{Y^*}>0.
\]

## 2. Correct spectral lower bounds

The Neumann eigenvalues on \([0,1]\) are \(\pi^2(n-1)^2\), with the zero mode at \(n=1\). The correct comparison is
\[
\lambda_n\ge D_-\pi^2(n-1)^2,\qquad n\ge2.
\]
The first mode is controlled separately by the Robin quadratic form:
\[
\lambda_1\ge\lambda_*:=\frac12\min\{D_-,\kappa_-\}>0.
\]
Consequently,
\[
k_n\ge k_*:=\min\{\sqrt{\lambda_*},\pi\sqrt{D_-}\}>0,
\]
and
\[
\boxed{
\lambda_n\ge b n^2,\qquad
b:=\min\left\{\lambda_*,\frac{D_-\pi^2}{4}\right\}>0.
}
\]
These are the bounds used in the supplement's uniform eigenfunction, characteristic, and spectral-tail estimates.

## 3. Transfer-matrix and coefficient control

In the scaled state \(U=(y,Dy'/k)^{\mathsf T}\), a constant-diffusivity layer has transfer matrix
\[
T_D(w,k)=
\begin{pmatrix}
\cos(kw/\sqrt D)&D^{-1/2}\sin(kw/\sqrt D)\\
-D^{1/2}\sin(kw/\sqrt D)&\cos(kw/\sqrt D)
\end{pmatrix}.
\]
Both \(T_D\) and its inverse have the uniform bound
\[
\|T_D\|_2,\ \|T_D^{-1}\|_2
\le M:=\sqrt{2+D_++D_-^{-1}}.
\]
The two left-half transfers give a midpoint state satisfying
\[
\|U_n(1/2)\|_2^2\ge M^{-4}.
\]
On the fixed right half, the Gram matrix of \(\cos(k_ns)\) and \(\sin(k_ns)\), \(0\le s\le1/2\), has smallest eigenvalue
\[
\frac14-\frac{|\sin(k_n/2)|}{2k_n}\ge\frac18
\qquad(k_n\ge4).
\]
Thus \(N_n\ge1/(8M^4)\) for all high modes. The lower-mode set is uniformly finite by the corrected Neumann comparison; continuity and positivity on the compact parameter set give a common lower bound for the remaining modes.

The transfer representation, the uniform lower bound on \(|F_k|\), and implicit differentiation give polynomial-in-\(n\) bounds for the mixed derivative of the modal residue:
\[
|\partial_h\partial_D c_n(h,D,\kappa)|
\le C(1+n)^P.
\]
At \(h=0\) or \(D=1\), the medium is homogeneous and reflection-symmetric, so every modal residue vanishes. Two-variable FTC therefore yields
\[
|c_n(h,D,\kappa)|\le C(1+n)^P h|D-1|.
\]

The static resistance imbalance satisfies
\[
|d_\infty|\ge c_0h|D-1|,
\qquad
c_0=\left[
D_+\left(
1+\frac2{\kappa_-}
+\frac12(D_-^{-1}-1)_+
\right)
\right]^{-1}.
\]
Combining the modal and static bounds gives
\[
\frac{|\Delta_{\rm cap}(t)-d_\infty|}{|d_\infty|}
\le\frac{C}{c_0}\sum_{n\ge1}(1+n)^P e^{-bn^2t}
\longrightarrow0
\]
uniformly over non-symmetric samples in the compact class. This proves a common finite late-time cutoff and closes the two-layer obstruction used in the three-layer minimality theorem.

## 4. Final build acceptance

The exact TeX source files in the successful Central CI artifact match the current branch's Git blob IDs:

- Main TeX: e4614aca2533d68355783f6b0981c36afc2db157.
- Supplement TeX: 0b3e410b9d8d027e8c3a135c9b16258159f5c482.
- Bibliography: 5037e3871e86fdc6222b7cda90af17fe15bb0e42.

Central CI run #161 validated source commit de2a51cb28d11959df62798f096bdcaeff52952f and completed successfully.

| Check | Result |
|---|---:|
| Main manuscript | 21 A4 pages |
| Supplementary material | 46 A4 pages |
| LaTeX errors | 0 |
| Final unresolved references | 0 |
| Final unresolved citations | 0 |
| Unembedded PDF fonts | 0 |
| PDF text validation | PASS |

PDF SHA-256:
- Main: 08f92ca4cf4fff773297bffa65a44cacc13f20c8805abf3b37dc90ae5bc17b06.
- Supplement: 9ae35846af64409d07875dd769fa7366231b456ad56f15be529b08d9088bef8e.

The supplement retains five overfull boxes, three underfull boxes, and one hyperref PDF-string warning. They do not affect the S11-S13 proof statements or reference resolution.

**Conclusion:** the corrected Neumann indexing, uniform modal norm, characteristic transversality, residue derivative bound, and two-layer uniform tail estimate are consistent with the final 46-page supplement and its successful build.
