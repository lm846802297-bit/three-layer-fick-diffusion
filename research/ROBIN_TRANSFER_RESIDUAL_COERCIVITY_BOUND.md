# Coercive lower bound for the layered Robin transfer residual

## 1. Transfer residual

Let \(s=\sigma+i\omega\) with \(\sigma>0\), and let \(u_s\) solve
\[
-(D u_s')'+s u_s=0
\]
with the left-normalized initial data
\[
u_s(0)=1,\qquad p_s(0)=D(0)u_s'(0)=\kappa_L.
\]
Write \(p_s=Du_s'\). At the right endpoint define the scalar transfer residual
\[
\mathscr D(s;\theta)=p_s(1)+\kappa_Ru_s(1).
\]
Equivalently, if \(M=T_3T_2T_1\) is the state transfer matrix and
\(v_L=(1,\kappa_L)^{\mathsf T}\), then
\[
\mathscr D(s;\theta)=(\kappa_R,1)Mv_L.
\]

## 2. Theorem: energy lower bound

**Theorem 1.** For every admissible parameter vector and every \(\Re s=\sigma>0\),
\[
\boxed{
|u_s(1)|\,|\mathscr D(s;\theta)|
\ge
\kappa_L+\sigma\int_0^1|u_s(x)|^2\,dx
+\int_0^1D(x)|u_s'(x)|^2\,dx
+\kappa_R|u_s(1)|^2
\ge\kappa_L.
}
\tag{2.1}
\]
In particular \(u_s(1)\ne0\), \(\mathscr D(s;\theta)\ne0\), and
\[
\boxed{
|\mathscr D(s;\theta)|
\ge\frac{\kappa_L}{|u_s(1)|}.
}
\tag{2.2}
\]

### Proof

Multiply the differential equation by \(\overline{u_s}\), integrate over each layer, and sum. Continuity of \(u_s\) and of the flux \(p_s\) cancels the internal interface terms. Integration by parts gives
\[
0=-\overline{u_s(1)}p_s(1)
+\overline{u_s(0)}p_s(0)
+\int_0^1D|u_s'|^2dx
+s\int_0^1|u_s|^2dx.
\]
Using \(u_s(0)=1\), \(p_s(0)=\kappa_L\), and
\(p_s(1)=\mathscr D-\kappa_Ru_s(1)\), we obtain
\[
\overline{u_s(1)}\mathscr D
=\kappa_L+\kappa_R|u_s(1)|^2
+\int_0^1D|u_s'|^2dx
+s\int_0^1|u_s|^2dx.
\]
Taking real parts and using \(\Re s=\sigma>0\) proves (2.1). Cauchy--Schwarz gives (2.2). \(\square\)

## 3. Explicit finite-contour bound from transfer matrices

Let \(Q\) be a compact parameter box and restrict to \(|\omega|\le\Omega\). Define the explicit transfer-matrix envelope
\[
U_{Q,\Omega}
=
\sup_{\theta\in Q,\ |\omega|\le\Omega}
\left|
e_1^{\mathsf T}
T_3(1/2,D_3;s)T_2(1/2-z,D_2;s)T_1(z,D_1;s)
\begin{pmatrix}1\\\kappa_L\end{pmatrix}
\right|,
\qquad s=\sigma+i\omega.
\]
Then Theorem 1 gives the finite-contour lower bound
\[
\boxed{
|\mathscr D(s;\theta)|
\ge\frac{\kappa_{L,\min}}{U_{Q,\Omega}}
\qquad(\theta\in Q,\ |\omega|\le\Omega).
}
\tag{3.1}
\]
A simple fully explicit, though generally conservative, choice is
\[
U_{Q,\Omega}
\le
\sup_{\theta\in Q,\ |\omega|\le\Omega}
\|T_3\|_2\|T_2\|_2\|T_1\|_2
\sqrt{1+\kappa_L^2}.
\tag{3.2}
\]
Every entry of \(T_j\) is an elementary hyperbolic function of
\(\sqrt{s/D_j}\,h_j\), so the right side can be bounded by scalar interval arithmetic on the compact rectangle. No complex root search and no direct interval lower-bound search for the residual are required.

## 4. Combining with the high-frequency factorization

The finite-contour estimate (3.1) combines with the reflected-path estimate
\[
\left|\frac{\mathscr D}{\mathscr D_{\rm fwd}}-1\right|
\le7e^{-2\min_j\Re\chi_j}
\]
for the high-frequency tail. Thus the complete Bromwich line is controlled by two complementary estimates:

- \(|\omega|\le\Omega_Q\): the coercive energy bound (3.1);
- \(|\omega|\ge\Omega_Q\): the forward optical factorization and incomplete-Gamma tail.

This supplies a nonvanishing and quantitative lower bound for the Green denominator on the full inversion contour.

## 5. Consequence for six-parameter response jets

The source-to-wall Green functions have numerators \(u_R(x_0)\) and \(u_L(x_0)\), divided by \(\mathscr D\). Equations (3.1)--(3.2) therefore give a direct denominator enclosure for the finite-contour response jets. Differentiating the transfer matrices gives the corresponding numerator and residual derivatives. The Bromwich L1 bounds in the six-parameter curvature lemma can consequently be evaluated using:
1. the explicit matrix-norm envelope \(U_{Q,\Omega}\);
2. the finite products in the six transfer-matrix derivatives;
3. the analytic high-frequency tail from the reflected-path expansion.

The remaining work is now a finite collection of scalar interval maximizations of \(2\times2\) matrix entries and their derivatives. The spectral roots and residues do not enter this calculation.


## 6. Closed scalar envelope on a finite Bromwich segment

The matrix norm in (3.2) can itself be bounded without interval evaluation of matrix products. For \(\chi=x+iy\),
\[
|\cosh\chi|^2=\sinh^2x+\cos^2y\le\cosh^2x,
\qquad
|\sinh\chi|^2=\sinh^2x+\sin^2y\le\cosh^2x.
\]
Therefore
\[
\boxed{
\|T(D,h;s)\|_2
\le\|T(D,h;s)\|_{\rm F}
\le e^{\Re\chi}
\sqrt{2+|d|^2+|d|^{-2}},
}
\tag{6.1}
\]
where \(d=\sqrt{Ds}\), \(\chi=h\sqrt{s/D}\).

For \(s=\sigma+i\omega\), \(|\omega|\le\Omega\), and \(D\in[D_{\min},D_{\max}]\),
\[
|d|^2=D|s|
\le D_{\max}\sqrt{\sigma^2+\Omega^2},
\qquad
|d|^{-2}\le\frac1{D_{\min}\sigma}.
\]
Also
\[
\Re\sqrt{s}
\le
R_{\sigma,\Omega}
:=
\sqrt{\frac{\sqrt{\sigma^2+\Omega^2}+\sigma}{2}}.
\]
If all three layer widths \(h_1,h_2,h_3\le h_{\max}\), then
\[
\Re\chi_j
\le\frac{h_{\max}}{\sqrt{D_{\min}}}R_{\sigma,\Omega}.
\]
Consequently a closed envelope is
\[
\boxed{
U_{Q,\Omega}
\le
\left(2+
D_{\max}\sqrt{\sigma^2+\Omega^2}
+\frac1{D_{\min}\sigma}\right)^{3/2}
\exp\left(
\frac{3h_{\max}}{\sqrt{D_{\min}}}R_{\sigma,\Omega}
\right)
\sqrt{1+\kappa_{\max}^2}.
}
\tag{6.2}
\]
Combining (3.1) and (6.2) gives the explicit scalar finite-contour residual lower bound
\[
\boxed{
|\mathscr D(s;\theta)|
\ge
\frac{\kappa_{L,\min}}
{
\left(2+D_{\max}\sqrt{\sigma^2+\Omega^2}
+(D_{\min}\sigma)^{-1}\right)^{3/2}
\exp\left(3h_{\max}R_{\sigma,\Omega}/\sqrt{D_{\min}}\right)
\sqrt{1+\kappa_{\max}^2}
}.
}
\tag{6.3}
\]
This bound is conservative but entirely explicit in the six-dimensional box endpoints, \(\sigma\), and \(\Omega\). It removes the finite-contour nonvanishing calculation as a separate proof obligation. Tighter interval bounds may still be used to improve the final value of \(M_\eta\).
