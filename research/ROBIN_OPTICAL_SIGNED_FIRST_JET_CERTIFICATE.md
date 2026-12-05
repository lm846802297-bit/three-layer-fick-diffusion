# Signed optical first-log-derivative certificate

## 1. Target

For the optical CDF transfer,
\[
F_\theta(t)=F_{\theta,0}(t)[1+W_\theta(t)],
\qquad \ell_\theta(t)=\log(1+W_\theta(t)),
\]
we establish the sign of the first logarithmic correction derivative at both endpoint parameters \(\theta=0,1\) throughout \(u\ge4\):
\[
u^2t\,\ell_\theta'(t)<0.
\]

## 2. Exact first coefficient

The first main-path transfer coefficient is
\[
c_1(\theta)=-\frac45-\frac{16}{5}\theta.
\]
Thus \(c_1(0)=-4/5\) and \(c_1(1)=-4\). For the first inverse-Laplace correction,
\[
r_1(t)=\frac{t}{\sqrt\beta}
\mathbb E\left[\left(1+\frac{t}{\beta}Z\right)^{-1}\right],
\qquad Z\sim\Gamma(1/2,1).
\]
Differentiating gives
\[
r_1'(t)=\frac1{\sqrt\beta}
\mathbb E\left[\left(1+\frac{t}{\beta}Z\right)^{-2}\right].
\]
Since \((1+y)^{-2}\ge1-2y\) for \(y\ge0\) and \(\mathbb EZ=1/2\),
\[
\frac{1-t/\beta}{\sqrt\beta}\le r_1'(t)\le\frac1{\sqrt\beta}.
\]
On \(u\ge4\), \(t/\beta=u^{-2}\le1/16\), hence
\[
\frac{15}{16\sqrt\beta}\le r_1'(t)\le\frac1{\sqrt\beta}.
\]

## 3. Remainder bounds

Write
\[
W_\theta=c_1(\theta)r_1+W_{\theta,\ge2}+W_{\theta,\mathrm{ref}}.
\]
The exact rational coefficient recurrence was evaluated at \(\theta=0,1\), with coefficients through order 16 enclosed by rational intervals and the tail bounded by Cauchy's estimate \(|c_n|\le9\,8^n\). The ratio of successive tail majorants is below \(0.182\).

The resulting bounds at \(u=4\), extended to all \(u\ge4\) by the factor \((\sqrt\beta/u^2)^n\), are
\[
u^2t|W_{0,\ge2}'|<0.048699729515,
\qquad
u^2t|W_{1,\ge2}'|<0.069311935329.
\]
The complete reflected-path certificate gives
\[
u^2t|W_{\theta,\mathrm{ref}}'|<0.000949974525.
\]
The reflected scaling follows from its envelope \(z(z+1)^3e^{-z}\); after multiplication by \(u^2\), the relevant envelope is \(z^2(z+1)^3e^{-z}\), decreasing for \(z\ge z_0>5\), with
\[
z_0=16\left[\left(1+\frac{L_1}{1/2}\right)^2-1\right]
=16\left[\left(1+\frac{10}{33}\right)^2-1\right]
=\frac{12160}{1089}>11>8.
\]

The uniform CDF correction bound is
\[
|W_\theta(t)|<0.066213895240.
\]

## 4. Signed conclusion

Set
\[
A_\theta=u^2t\,\ell_\theta'(t)
=\frac{u^2t\,W_\theta'(t)}{1+W_\theta(t)}.
\]
Combining the negative first term with the absolute remainder bounds gives
\[
\boxed{-1.146153176190<A_1<-0.813380967945,\qquad u\ge4,}
\]
and
\[
\boxed{-0.189467834669<A_0<-0.065341933817,\qquad u\ge4.}
\]
In particular,
\[
\boxed{\ell_0'(t)<0,\qquad \ell_1'(t)<0\quad(u\ge4).}
\]

## 5. Reused certificates and provenance

The calculation reuses the archived exact optical coefficient, first-reflection convolution, and complete-reflection path bounds:
- robin_elasticity_optical_mainpath_bounds.py (Git blob b225d3d6a942c87fb152ff4ae94bebc9baa6fbd7);
- robin_elasticity_first_reflection_full_mainpath_bounds.py (Git blob 20d787f56784b7a0e1dce6b93c5f6793517db23c);
- robin_elasticity_complete_optical_q2q3_bounds.py (Git blob a810ee114e17bf6303e7e7e5b13116706aa56c36).

No spectral roots or residues were recomputed. Arithmetic uses exact Fraction operations, with 80-digit Decimal display.

## 6. Scope

This closes the sign of the first logarithmic optical correction jet at both endpoints. The second and third logarithmic correction jets were subsequently bounded with signed endpoint-specific estimates in ROBIN_OPTICAL_CURVATURE_BRIDGE_CERTIFICATE.md, which closes the optical bridge and contributes to the full-domain curvature theorem.
