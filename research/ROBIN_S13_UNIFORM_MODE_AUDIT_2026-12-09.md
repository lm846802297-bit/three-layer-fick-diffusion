# S13 uniform two-layer modal estimate: independent proof audit

**Date:** 2026-12-09  
**Source snapshot:** `4ed1d20ff157a0d8be8116ee461de389a288a34f`  
**Scope:** analytic proof audit and clean LaTeX build. No new spectral roots, residues, scans, or interval certificates were computed.

## Result

The uniform modal estimate required by Theorem 12.1 is now stated as Lemma S13.1 and proved on the full compact parameter set
[
mathcal K=[0,1/2]	imes[D_-,D_+]	imes[kappa_-,kappa_+],
qquad 0<D_-leq1leq D_+<infty,quad 0<kappa_-leqkappa_+<infty.
]

The proof establishes constants (N_*>0), (Y^*<infty), (k_*>0), uniform in the mode number and in (mathcal K), such that
[
N_n=int_0^1y_n(x)^2,dxgeq N_*,
qquad |y_n(1)|leq Y^*,
qquad k_ngeq k_*.
]
Consequently,
[
|F_k(k_n)|=rac{2N_n}{|y_n(1)|}geqrac{2N_*}{Y^*}>0.
]

## Proof audit

1. **Scaled transfer matrices.** In the state (U=(y,Dy'/k)^{mathsf T}),
[
T_D(w,k)=
egin{pmatrix}
cos(kw/sqrt D)&D^{-1/2}sin(kw/sqrt D)\
-D^{1/2}sin(kw/sqrt D)&cos(kw/sqrt D)
end{pmatrix}.
]
They have determinant one and satisfy
[
|T_D|_2, |T_D^{-1}|_2
leq M:=sqrt{2+D_++D_-^{-1}},
]
uniformly in (w,k,D).

2. **Midpoint state.** The left-half transfer is a product of at most two such matrices. Since (U(0)=(1,kappa/k_n)^{mathsf T}), (|U(0)|geq1), and therefore
[
|U(1/2)|^2=a_n^2+b_n^2geq M^{-4}.
]

3. **High modes.** On the right half (D=1), so
[
y_n(1/2+s)=a_ncos(k_ns)+b_nsin(k_ns),quad 0leq sleq1/2.
]
The smallest Gram eigenvalue is
[
rac14-rac{|sin(k/2)|}{2k}geqrac14-rac1{2k}.
]
Thus (k_ngeq4) implies (N_ngeq1/(8M^4)).

4. **Low modes.** Form comparison with the Neumann Laplacian gives
[
lambda_ngeq D_-pi^2(n-1)^2,\qquad n\ge2.
]
Only a fixed finite number of modes can have (k_n<4). For each of them, the simple eigenvalue and left-normalized eigenfunction depend continuously on the compact parameter set; (N_n) is strictly positive. The finite minimum is therefore positive.

5. **Endpoint eigenfunction bound.** Combining the first-mode Robin bound with Neumann comparison for n\ge2 gives (k_ngeq k_*=\min\{\sqrt{\lambda_*},\pi\sqrt{D_-}\}). The full transfer is a product of at most three matrices, hence
[
|y_n(1)|leq
M^3sqrt{1+(kappa_+/k_*)^2}=:Y^*.
]

6. **Parameter derivatives.** Min--max and the trace inequality give the uniform two-sided growth
[
bn^2leqlambda_nleq Bn^2.
]
The characteristic function and all fixed mixed derivatives needed for second implicit differentiation have polynomial bounds in (k). With the uniform lower bound on (|F_k|), the identities
[
partial_alpha k_n=-F_alpha/F_k,
quad
partial_{alphaeta}k_n
=-rac{F_{alphaeta}+F_{kalpha}k_{n,eta}
+F_{keta}k_{n,alpha}+F_{kk}k_{n,alpha}k_{n,eta}}{F_k}
]
give polynomial-in-(n) bounds. Differentiating the transfer representation and the piecewise integral for (N_n), including the interface endpoint terms by Leibniz' rule, then gives
[
|partial_hpartial_D c_n(h,D,kappa)|leq C(1+n)^P.
]

7. **Symmetric boundaries.** At (h=0) or (D=1), the medium is symmetric. Each eigenfunction is even or odd about the source. For even modes (y_n(1)=y_n(0)=1); for odd modes (y_n(1/2)=0). Hence the modal residue vanishes mode by mode.

8. **Static imbalance.** With
[
S_+=1+rac2{kappa_-}+rac12(D_-^{-1}-1)_+,
qquad c_0=(D_+S_+)^{-1},
]
the branch-resistance denominator lies in ([1/2,S_+]), giving
[
|d_infty|geq c_0h|D-1|.
]

By two-variable FTC,
[
|c_n(h,D,kappa)|leq C(1+n)^P h|D-1|.
]
Combining this with the static lower bound and (lambda_ngeq bn^2) gives
[
rac{|Delta_{m cap}(t)-d_infty|}{|d_infty|}
leqrac C{c_0}sum_{ngeq1}(1+n)^Pe^{-bn^2t}longrightarrow0
]
uniformly over all non-symmetric samples. This proves the common finite cutoff (T_0) required by the two-layer obstruction.

## Build acceptance

- Main manuscript: 21 A4 pages.
- Supplementary Material: 43 A4 pages.
- Zero LaTeX errors, undefined references, or undefined citations.
- All fonts embedded.
- Final build warnings: none in the final logs. The supplement retains 5 overfull boxes, 3 underfull boxes, and one hyperref PDF-string warning in the guide/earlier sections, unchanged and outside S13.
- Visual inspection: Supplementary pp. 25--28.

Exact source and PDF fingerprints are recorded in `ROBIN_S13_AUDIT_MANIFEST_2026-12-09.json`.

**Conclusion:** The S13 uniform eigenfunction norm, characteristic transversality, modal-residue derivative bound, and two-layer uniform tail estimate are closed under the stated compact positive parameter class.
