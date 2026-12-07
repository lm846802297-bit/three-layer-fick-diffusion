# Explicit norm bounds for the six transfer-matrix derivatives

## 1. Layer transfer matrix

For \(s=\sigma+i\omega\), \(\sigma>0\), a layer with diffusivity \(D\) and width \(h\) has
\[
T(D,h;s)=
\begin{pmatrix}
\cosh\chi&d^{-1}\sinh\chi\\
d\sinh\chi&\cosh\chi
\end{pmatrix},
\qquad
d=\sqrt{Ds},\quad
\chi=h\sqrt{s/D}.
\]
Set
\[
X=\Re\chi,\quad
Q_s=|s|,\quad
d_+=\sqrt{D Q_s},\quad
d_-=(D\sigma)^{-1/2},\quad
q_+=\sqrt{Q_s/D}.
\]
Then
\[
|d|\le d_+,\quad |d|^{-1}\le d_-,
\quad |\sqrt{s/D}|\le q_+,
\]
and
\[
|\sinh\chi|,\ |\cosh\chi|\le e^X.
\]

## 2. Theorem: explicit layer and derivative envelopes

The Frobenius norm bounds the spectral norm. Directly from the transfer entries,
\[
\boxed{
\|T(D,h;s)\|_2
\le e^X\sqrt{2+d_+^2+d_-^2}
=:B_0(D,h;s).
}
\tag{2.1}
\]
The exact derivatives are
\[
\partial_hT=
\begin{pmatrix}
q\sinh\chi&D^{-1}\cosh\chi\\
s\cosh\chi&q\sinh\chi
\end{pmatrix},
\]
and
\[
\partial_DT=\frac1{2D}
\begin{pmatrix}
-\chi\sinh\chi&
-d^{-1}(\sinh\chi+\chi\cosh\chi)\\
d(\sinh\chi-\chi\cosh\chi)&
-\chi\sinh\chi
\end{pmatrix}.
\]
Therefore
\[
\boxed{
\|\partial_hT\|_2
\le e^X
\sqrt{2q_+^2+D^{-2}+Q_s^2}
=:B_h(D,h;s),
}
\tag{2.2}
\]
and
\[
\boxed{
\|\partial_DT\|_2
\le\frac{e^X}{2D}
\sqrt{
2|\chi|^2+
(1+|\chi|)^2(d_-^2+d_+^2)
}
=:B_D(D,h;s).
}
\tag{2.3}
\]
These bounds are explicit in \(D,h,\sigma,\omega\), with no interval evaluation of hyperbolic functions.

## 3. Six-coordinate derivative bounds for the full transfer product

Let
\[
M=T_3T_2T_1,\quad
h_1=z,\quad h_2=1/2-z,\quad h_3=1/2.
\]
On a compact parameter box \(Q\) and a finite Bromwich segment \(|\omega|\le\Omega\), define
\[
B_j=\sup_{Q,|\omega|\le\Omega}B_0(D_j,h_j;s),
\quad
C_j=\sup B_D(D_j,h_j;s),
\quad
H_j=\sup B_h(D_j,h_j;s).
\]
Then the product rule and submultiplicativity give
\[
\boxed{
\begin{aligned}
\|M\|_2&\le B_3B_2B_1,\\
\|\partial_{D_1}M\|_2&\le B_3B_2C_1,\\
\|\partial_{D_2}M\|_2&\le B_3C_2B_1,\\
\|\partial_{D_3}M\|_2&\le C_3B_2B_1,\\
\|\partial_zM\|_2&\le B_3(H_2B_1+B_2H_1).
\end{aligned}}
\tag{3.1}
\]
For the scalar residual
\[
\mathscr D=(\kappa_R,1)Mv_L,\qquad
v_L=(1,\kappa_L)^{\mathsf T},
\]
the Robin-coordinate derivatives are
\[
\partial_{\kappa_L}\mathscr D
=(\kappa_R,1)Me_2,\qquad
\partial_{\kappa_R}\mathscr D
=e_1^{\mathsf T}Mv_L.
\]
Thus
\[
\boxed{
\begin{aligned}
|\mathscr D|&\le
\sqrt{1+\kappa_R^2}\,B_3B_2B_1\sqrt{1+\kappa_L^2},\\
|\partial_{D_j}\mathscr D|&\le
\sqrt{1+\kappa_R^2}\,\|\partial_{D_j}M\|_2\sqrt{1+\kappa_L^2},\\
|\partial_z\mathscr D|&\le
\sqrt{1+\kappa_R^2}\,\|\partial_zM\|_2\sqrt{1+\kappa_L^2},\\
|\partial_{\kappa_L}\mathscr D|&\le
\sqrt{1+\kappa_R^2}\,B_3B_2B_1,\\
|\partial_{\kappa_R}\mathscr D|&\le
B_3B_2B_1\sqrt{1+\kappa_L^2}.
\end{aligned}}
\tag{3.2}
\]
Combined with the coercive lower bound for \(|\mathscr D|\), these estimates give explicit bounds for the logarithmic derivative
\[
|\partial_\alpha\log\mathscr D|
\le\frac{|\partial_\alpha\mathscr D|}{|\mathscr D|}.
\]

## 4. Source numerators and capture-transform derivatives

With
\[
S=T_2T_1,\quad
u_L=e_1^{\mathsf T}Sv_L,\quad
u_R=e_1^{\mathsf T}T_3^{-1}v_R,
\]
the source numerator bounds are
\[
|u_L|\le B_2B_1\sqrt{1+\kappa_L^2},
\qquad
|u_R|\le \|T_3^{-1}\|_2\sqrt{1+\kappa_R^2}.
\]
Since \(\det T_3=1\), \(T_3^{-1}\) has the same entrywise norm envelope as \(T_3\), so
\[
|u_R|\le B_3\sqrt{1+\kappa_R^2}.
\]
The derivatives of \(u_L,u_R\) follow from the same product rule and (2.2)--(2.3); for the inverse,
\[
\partial_\alpha T_3^{-1}
=-T_3^{-1}(\partial_\alpha T_3)T_3^{-1}.
\]
Consequently, all six first derivatives of
\[
\widehat A_L=\frac{\kappa_Lu_R}{s\mathscr D},
\qquad
\widehat A_R=\frac{\kappa_Ru_L}{s\mathscr D}
\]
have explicit norm bounds by the quotient rule and the coercive residual estimate.

## 5. Role in the six-dimensional certificate

The bounds (2.1)--(3.2) are closed scalar envelopes for every matrix factor and every first parameter derivative on a prescribed compact box and finite Bromwich segment. They feed directly into the response-jet integrals in the six-parameter filtered-curvature lemma.

The estimates can be conservative because they discard cancellations between transfer factors. Their role is to provide a transparent first certificate. If the resulting \(M_{1/3}\) is too large, one can tighten individual matrix products with interval arithmetic while retaining the same analytic structure.
