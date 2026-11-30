# Interval-Newton refinement and root-uncertainty propagation for the origin certificate

## 1. Two derived roots, with existing monotonicity certificates

The origin Taylor certificate uses
\[
a=u_\psi,\qquad z_*,
\]
defined by
\[
N_X(a)=0,\qquad Q_Z(z_*)=0,
\]
where
\[
N_X(t)=f_X''(t)F_X(t)-f_X'(t)^2,\qquad
Q_Z(t)=f_Z(t)f_Z''(t)-f_Z'(t)^2.
\]
The currently certified brackets are
\[
I_a=[0.0144,0.0145],\qquad I_z=[0.01102,0.01103].
\]

The existing \(\psi_X'\) late-crossing certificate establishes
\[
N_X'(t)>1.55699\times10^7,\qquad t\in I_a.
\]
The existing Q30 curvature certificate establishes
\[
Q_Z'(t)>1.056813181\times10^9,\qquad t\in I_z.
\]
Both roots are therefore simple and unique in their brackets. These derivative lower bounds are already certified; no new spectrum calculation is needed to reuse them.

## 2. Interval-Newton maps

Let \(m_a=\operatorname{mid}(I_a)\), \(m_z=\operatorname{mid}(I_z)\). The interval-Newton images are
\[
\boxed{
J_a=m_a-\frac{N_X(m_a)}{N_X'(I_a)},\qquad
J_z=m_z-\frac{Q_Z(m_z)}{Q_Z'(I_z)}.
}
\]
If \(J_a\subset\operatorname{int}(I_a)\) and \(J_z\subset\operatorname{int}(I_z)\), the interval-Newton theorem certifies the unique roots and permits replacement by
\[
I_a^{(1)}=I_a\cap J_a,\qquad I_z^{(1)}=I_z\cap J_z.
\]
Repeat with the contracted intervals until the desired width is reached. All point residuals \(N_X(m_a)\) and \(Q_Z(m_z)\) must themselves be evaluated with outward-rounded finite root/residue intervals and the analytic tails included.

The old scalar brackets and derivative bounds alone do not determine the Newton images: the midpoint residual intervals are essential. Therefore no narrower root intervals are claimed in this note.

## 3. Root uncertainty enters the Taylor certificate through explicit derivatives

For
\[
B(s;a,z)=
-C_Z'''(z-s)-C_Z'''(z+s)
-h_X''''(a+s)-h_X''''(a-s),
\]
the root sensitivities are
\[
\partial_zB
=-C_Z''''(z-s)-C_Z''''(z+s),
\]
\[
\partial_aB
=-h_X'''''(a+s)-h_X'''''(a-s).
\]
Consequently, if \(I_a,I_z\) have radii \(\delta_a,\delta_z\), a mean-value enclosure gives
\[
\boxed{
|B(s;a,z)-B(s;\bar a,\bar z)|
\le 2M_Z^{(4)}\delta_z+2M_X^{(5)}\delta_a,
}
\]
where
\[
M_Z^{(4)}=\sup_{|v-\bar z|\le r_0+\delta_z}|C_Z''''(v)|,
\quad
M_X^{(5)}=\sup_{|u-\bar a|\le r_0+\delta_a}|h_X'''''(u)|.
\]
This is an alternative to carrying the full root intervals through every spectral expression. It requires one derivative more than the direct \(B\)-formula, but fewer than the quadratic Taylor remainder for \(B\).

For the existing Taylor lower bound
\[
B(s)\ge B(0)-\frac12M r_0^2,
\]
the same root sensitivity applies to \(B(0)\), while the bound \(M\) must be uniform over the enlarged intervals. The simplest rigorous implementation is to carry \(I_a,I_z\) directly in the interval expressions; the sensitivity formula is useful for estimating the necessary Newton contraction before executing the full calculation.

## 4. Finite spectral data and tail handling

The finite spectral data can be reused:
- \(X\): the existing late-crossing certificate encloses the first 102 global characteristic roots and the 100 density residues, with a Gaussian tail bound beginning at mode 101;
- \(Z\): the existing gamma certificate reuses the certified \(L_1,R_1,\lambda_2\) brackets, encloses right-half roots \(R_2,\ldots,R_{50}\), and uses the analytic residue/rate tail beginning at mode 51.

For the origin interval \(s\in[0,10^{-4}]\), the conservative argument bounds are
\[
z_*\pm s\ge0.01092,\qquad a\pm s\ge0.0143.
\]
The separate Gaussian-tail audit gives
\[
|S_5^{\rm tail}|<10^{-92.5548},\qquad
|(f_X^{(6)})^{\rm tail}|<10^{-98.5418},
\]
with still smaller tails for the lower moments/derivatives needed by \(B\) and its Taylor remainder. These bounds are negligible relative to the finite-mode lower margin, but must still be added with the correct interval signs.

## 5. Exact acceptance test

The full-model origin certificate is accepted only if:
1. interval Newton produces contracted \(I_a^{(1)},I_z^{(1)}\) with all residual and derivative evaluations outward-rounded;
2. all finite root/residue intervals are propagated into \(B(0)\) and \(M(10^{-4})\), or directly into the boxes for \(B(s)\);
3. the signed Gaussian tails are added;
4. the final lower bound satisfies
\[
\boxed{
\inf_{0\le s\le10^{-4}}B(s)>0.
}
\]

The finite-mode interval lower bound \(1.42465906391\times10^{11}\) is a strong preliminary margin. It is not promoted to a full-model theorem until the root/residue interval propagation is executed.

## 6. Current status

Established and reusable:
- uniqueness and derivative lower bound for \(a\) on \(I_a\);
- uniqueness and derivative lower bound for \(z_*\) on \(I_z\);
- finite-mode Taylor lower bounds;
- Gaussian omitted-tail estimates.

Not yet executed:
- interval midpoint residuals \(N_X(m_a)\), \(Q_Z(m_z)\);
- the resulting interval-Newton contractions;
- full finite root/residue propagation into the origin Taylor bound.

The next computation is therefore precisely the two interval-Newton residual evaluations, followed by one propagation pass. No new spectral roots or unrelated parameter scans are required.


## 7. Executed root-aware finite-mode interval propagation

A new 80-digit / 50-digit mpmath.iv run isolated the roots of the 100-mode truncated equations in intervals of radius \(10^{-30}\). The endpoint residuals have opposite signs and the derivative intervals are strictly positive:
\[
a_{100}\in
[0.01443071800683619968012010550643145847\ldots,
 0.01443071800683619968012010550843145847\ldots],
\]
\[
z_{100}\in
[0.01102315543067930503955570225200667942\ldots,
 0.01102315543067930503955570225400667942\ldots].
\]
The derivative intervals on these narrow brackets are
\[
N_X'\in[1.58869470417281407612445\ldots\times10^7,
         1.58869470417281407612446\ldots\times10^7],
\]
\[
Q_Z'\in[3.22778820261983908142134\ldots\times10^9,
         3.22778820261983908142135\ldots\times10^9].
\]

At the original broad-bracket midpoints, the finite-mode residual intervals reproduce
\[
N_X(0.01445)=305.4862568420\ldots,\qquad
Q_Z(0.011025)=5948.43854721\ldots.
\]
Using the already certified broad-bracket derivative lower bounds gives the diagnostic mean-value contractions
\[
I_{a,\rm fin}\subset[0.0144303796905026998311\ldots,0.01445],
\]
\[
I_{z,\rm fin}\subset[0.0110193713433422723749\ldots,0.011025],
\]
with the latter intersecting the old certified bracket as \([0.01102,0.011025]\).

The narrowed finite-mode root intervals were then propagated into \(B(0)\), and the previously derived Gaussian omitted-density tails were added to \(B(0)\) and the Taylor remainder. The result is
\[
B(0)\in[
1.5242643113213767978196075763873\ldots\times10^{11},
1.5242643113213767978196080525414\ldots\times10^{11}],
\]
and
\[
M(10^{-4})\le1.992104948224582147594937216\times10^{18}.
\]
Therefore
\[
\boxed{
B(s)\ge1.4246590639101476904398607156\times10^{11}>0,
\quad 0\le s\le10^{-4},
}
\]
for the finite characteristic-root/residue model with the analytic density-tail envelopes included.

**Scope:** the characteristic roots and residues themselves were held at their high-precision point values in this run. Their previously certified interval widths have not yet been propagated through the derived residues and the rational expressions for \(B\). The \(10^{-30}\) intervals isolate the finite-mode derived roots; the omitted density tails were included in \(B(0)\) and the Taylor remainder, but not yet in a separate root-shift enclosure. Thus the result is a root-aware finite-mode interval pass with analytic density-tail bounds, not yet the full characteristic-root/residue interval certificate.

Artifacts:
- robin_origin_root_tail_propagation.py
- robin_origin_root_tail_propagation_input.json
- robin_origin_root_tail_propagation_output.txt
- robin_origin_root_tail_propagation_provenance.json


## 8. The omitted density tails also move the derived roots by far less than the \(10^{-30}\) brackets

The Gaussian tail audit gives, on the root brackets,
\[
|f_X^{\rm tail}|<10^{-140},\quad
|(f_X')^{\rm tail}|<10^{-133},\quad
|(f_X'')^{\rm tail}|<10^{-126},
\]
and
\[
|S_0^{\rm tail}|<10^{-117},\quad
|S_1^{\rm tail}|<10^{-112},\quad
|S_2^{\rm tail}|<10^{-107}.
\]
For the \(X\)-root equation
\[
N_X=f_X''F_X-f_X'f_X,
\]
using the local finite-mode bounds \(|F_X|<1\), \(|f_X''|<1.1\times10^5\), \(|f_X'|<10^3\), \(|f_X|<30\), and the corresponding integrated tail bound \(|F_X^{\rm tail}|<10^{-150}\), gives
\[
|\delta N_X|<1.000004\times10^{-126}.
\]
With the already certified \(N_X'>1.55699\times10^7\),
\[
\boxed{|\delta a|<6.43\times10^{-134}.}
\]

For
\[
Q_Z=S_0S_2-S_1^2,
\]
using \(|S_0|<45\), \(|S_1|<5400\), \(|S_2|<6.5\times10^5\), gives
\[
|\delta Q_Z|<4.511\times10^{-106}.
\]
With \(Q_Z'>1.056813181\times10^9\),
\[
\boxed{|\delta z_*|<4.27\times10^{-115}.}
\]

Thus the omitted density spectral tails move the derived roots by more than one hundred orders of magnitude less than the \(10^{-30}\) finite-mode brackets. The \(10^{-30}\) brackets therefore also absorb the density-tail root shifts, conditional on the fixed characteristic roots and residues used in this calculation.

The remaining uncertainty is specifically the finite characteristic-root and residue interval propagation. It is not the omitted high-mode density tail.
