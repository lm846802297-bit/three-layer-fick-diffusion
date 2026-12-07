# Duhamel and transmission-shape sensitivity theorem for diffusivity and interface parameters

## 1. Setting

Let
\[
I_1=(0,z),\qquad I_2=(z,1/2),\qquad I_3=(1/2,1),
\]
with positive diffusivities \(D_1,D_2,D_3\), Robin reactivities \(\kappa_L,\kappa_R>0\), and release point \(x_0=1/2\). Let \(H_\theta\) be the positive self-adjoint realization of
\[
H_\theta u=-(D_\theta u')'
\]
with continuity of \(u\) and \(D_\theta u'\) at both interfaces and Robin conditions
\[
D(0)u'(0)=\kappa_Lu(0),\qquad
D(1)u'(1)=-\kappa_Ru(1).
\]
Write \(K_\theta(t;x,y)\) for the heat kernel of \(e^{-tH_\theta}\). The cumulative capture functions are
\[
A_i(t;\theta)=\kappa_i\int_0^tK_\theta(s;x_0,x_i)\,ds,
\qquad x_L=0,\quad x_R=1.
\]

## 2. Theorem: diffusivity response by Duhamel's formula

For fixed interface position \(z\), the quadratic form is
\[
q_\theta[u,v]
=\sum_{j=1}^3D_j\int_{I_j}u'v'\,dx
+\kappa_Lu(0)v(0)+\kappa_Ru(1)v(1)
\]
on the common domain \(H^1(0,1)\). For \(j=1,2,3\), define
\[
V_j[u,v]=\int_{I_j}u'(x)v'(x)\,dx.
\]

**Theorem 1.** For every \(t>0\), \(x,y\in[0,1]\), and \(j=1,2,3\),
\[
\boxed{
\partial_{D_j}K_\theta(t;x,y)
=-\int_0^t\!\int_{I_j}
\partial_\xi K_\theta(t-s;x,\xi)
\partial_\xi K_\theta(s;\xi,y)\,d\xi\,ds.
}
\tag{2.1}
\]
Consequently,
\[
\boxed{
\partial_{D_j}A_i(t;\theta)
=-\kappa_i\int_0^t da\int_0^{t-a}db
\int_{I_j}
\partial_\xi K_\theta(a;x_0,\xi)
\partial_\xi K_\theta(b;\xi,x_i)\,d\xi.
}
\tag{2.2}
\]
The improper time integrals converge for the interior release point and boundary observation points in this model.

### Proof

The form family is affine in \(D_j\), with common form domain \(H^1(0,1)\). The derivative of the semigroup in form sense is the Duhamel identity
\[
\partial_{D_j}e^{-tH_\theta}
=-\int_0^t e^{-(t-s)H_\theta}V_je^{-sH_\theta}\,ds.
\]
Taking heat-kernel matrix elements and integrating by parts in the spatial form pairing gives (2.1). Since
\[
A_i(t)=\kappa_i\int_0^tK_\theta(s;x_0,x_i)\,ds,
\]
substitution of (2.1), followed by Fubini and the change of variables from the outer capture time and Duhamel time to two nonnegative heat-kernel times whose sum is at most (t), gives (2.2). \(\square\)

The integrand in (2.2) is a product of two heat-kernel gradients. It has no fixed sign in general. Thus the theorem gives an exact sensitivity representation and a route to rigorous absolute bounds, rather than a universal monotonicity assertion in \(D_j\).

## 3. Theorem: moving-interface shape derivative

The interface position \(z\) moves the discontinuity of the diffusion coefficient. The derivative trace \(u'(z)\) is generally discontinuous. Define the common interface flux
\[
J_u(z)=D_1u'(z-)=D_2u'(z+).
\]

**Theorem 2 (transmission-shape derivative).** For piecewise smooth transmission solutions \(u,v\), the Hadamard derivative of the diffusion form under motion of the interface is
\[
\boxed{
V_z^{\rm shape}[u,v]
=\left(\frac1{D_2}-\frac1{D_1}\right)J_u(z)J_v(z).
}
\tag{3.1}
\]
Consequently, the heat-kernel shape derivative is
\[
\boxed{
\partial_zK_\theta(t;x,y)
=-\left(\frac1{D_2}-\frac1{D_1}\right)
\int_0^t
J_{K_\theta(t-s;x,\cdot)}(z)
J_{K_\theta(s;\cdot,y)}(z)\,ds.
}
\tag{3.2}
\]
The cumulative capture response satisfies
\[
\boxed{
\partial_zA_i(t;\theta)
=-\kappa_i\left(\frac1{D_2}-\frac1{D_1}\right)
\int_0^t da\int_0^{t-a}db\,
J_{K_\theta(a;x_0,\cdot)}(z)
J_{K_\theta(b;\cdot,x_i)}(z).
}
\tag{3.3}
\]

### Proof

Let \(u_z\) be a simple eigenfunction, and set \(w=\partial_z u_z\) at fixed spatial coordinate. On each open layer,
\[
-(D_iw')'=\lambda' u+\lambda w.
\]
Differentiating continuity of \(u\) at the moving interface gives
\[
w(z-)-w(z+)=u'(z+)-u'(z-).
\tag{3.4}
\]
Differentiating continuity of the flux and using \(D_i u''=-\lambda u\) gives
\[
D_1w'(z-)=D_2w'(z+).
\tag{3.5}
\]
Multiply the differentiated eigen-equation by \(u\), subtract \(w\) times the original eigen-equation, and integrate over the two sides. The boundary terms at the fixed Robin endpoints vanish because the Robin conditions do not depend on \(z\). The interface contribution is
\[
J_u(z)\,[w(z-)-w(z+)]
=J_u(z)\,[u'(z+)-u'(z-)].
\]
Using flux continuity,
\[
u'(z+)-u'(z-)
=J_u(z)\left(\frac1{D_2}-\frac1{D_1}\right).
\]
Thus
\[
\lambda'\int_0^1u(x)^2\,dx
=J_u(z)^2\left(\frac1{D_2}-\frac1{D_1}\right),
\]
which proves (3.1) for an \(L^2\)-normalized eigenfunction. Polarization gives the bilinear form (3.1) for \(u,v\). Applying the Duhamel formula to this transmission-shape perturbation gives (3.2), and integration over the triangular time region \(a,b\ge0,\ a+b\le t\) gives (3.3). \(\square\`

The same formula gives the exact simple-eigenvalue derivative
\[
\boxed{
\partial_z\lambda_n
=\left(\frac1{D_2}-\frac1{D_1}\right)J_{\phi_n}(z)^2.
}
\tag{3.4}
\]
This is the transmission analogue of the Hellmann--Feynman formula. It is consistent with differentiating the transfer-matrix characteristic determinant.

## 4. Resolvent form and spectral equivalence

Let
\[
R_\theta(s)=(H_\theta+s)^{-1},\qquad \Re s>0.
\]
The resolvent identity gives
\[
\boxed{
\partial_{D_j}R_\theta(s)
=-R_\theta(s)V_jR_\theta(s),
}
\tag{4.1}
\]
and the interface shape derivative gives
\[
\boxed{
\partial_zR_\theta(s)
=-R_\theta(s)V_z^{\rm shape}R_\theta(s).
}
\tag{4.2}
\]
Taking the \(x_0,x_i\) kernel matrix elements and multiplying by \(\kappa_i/s\) gives the Laplace transform in time of \(\partial_\alpha A_i(t)\). Inverting (4.1)--(4.2) recovers (2.2)--(3.3).

Expanding the resolvent in the normalized eigenbasis yields the same derivatives as
\[
\partial_\alpha\Delta(t;\theta)
=\partial_\alpha d_\infty
-\sum_{n\ge1}
\left[
\partial_\alpha a_n
-t a_n\partial_\alpha\lambda_n
\right]e^{-\lambda_nt}.
\]
Thus the Duhamel, resolvent, and modal-sensitivity descriptions are three representations of the same first variation.

## 5. Second variations

For fixed \(z\), the form is affine in each diffusivity. Along a diffusivity direction \(v=(v_1,v_2,v_3)\), the second semigroup derivative is the time-ordered double Duhamel integral
\[
\boxed{
\begin{aligned}
D_v^2e^{-tH_\theta}
=2\int_{0<s_1<s_2<t}
&e^{-(t-s_2)H_\theta}V_v
e^{-(s_2-s_1)H_\theta}\\
&\qquad\cdot V_ve^{-s_1H_\theta}
\,ds_1\,ds_2,
\end{aligned}
}
\tag{5.1}
\]
where \(V_v=\sum_jv_jV_j\), with form products interpreted weakly. Mixed second variations are obtained by summing the two orderings \(V_\alpha V_\beta\) and \(V_\beta V_\alpha\).

For the moving interface, second variations are transmission-shape derivatives. They are obtained by differentiating (3.1)--(3.3) or the transfer matrices, including derivatives of the one-sided traces and the common flux. The interface coordinate is not treated as an affine perturbation on the common \(H^1\) form domain.

## 6. Consequences for the six-dimensional stability problem

The six parameter coordinates now have two complementary response representations:

- \(\kappa_L,\kappa_R\): positive local-time Laplace measures, all-order signed derivatives, and complete monotonicity.
- \(D_1,D_2,D_3\): Duhamel derivatives of the heat semigroup and exact second-order time-ordered integrals.
- \(z\): transmission-shape derivatives expressed through the continuous interface flux.

For the physical capture difference,
\[
\partial_\alpha\Delta
=\partial_\alpha A_L-\partial_\alpha A_R.
\]
The corresponding simple-crossing sensitivity is
\[
\boxed{
\partial_\alpha\tau
=-\frac{\partial_\alpha A_L(\tau)-\partial_\alpha A_R(\tau)}
{\partial_t\Delta(\tau)}.
}
\tag{6.1}
\]
Equations (2.2), (3.3), and (6.1) therefore give exact first-order root sensitivities for the four non-Robin coordinates. Their signs depend on the Duhamel flux correlations and are not assumed in advance.

This theorem supplies the missing analytic response module for diffusivity and interface perturbations. A quantitative six-dimensional box still requires uniform bounds on these Duhamel kernels and their time derivatives on the compact region used in the filtered-curvature argument, together with the already identified short- and late-time endpoint bounds.


## 7. Explicit resolvent kernels for transfer-matrix implementation

Let \(G_\theta(s;x,y)\) be the Green kernel of \(H_\theta+s\), with \(\Re s>0\). The weak resolvent identity yields the spatial formulas
\[
\boxed{
\partial_{D_j}G_\theta(s;x,y)
=-\int_{I_j}
\partial_\xi G_\theta(s;x,\xi)
\partial_\xi G_\theta(s;\xi,y)\,d\xi.
}
\tag{7.1}
\]
For the moving interface,
\[
\boxed{
\partial_zG_\theta(s;x,y)
=-\left(\frac1{D_2}-\frac1{D_1}\right)
J_{G_\theta(s;x,\cdot)}(z)
J_{G_\theta(s;\cdot,y)}(z).
}
\tag{7.2}
\]
The Laplace transform of the cumulative capture response is
\[
\widehat A_i(s;\theta)
=\frac{\kappa_i}{s}G_\theta(s;x_0,x_i).
\]
Therefore
\[
\boxed{
\begin{aligned}
\partial_{D_j}\widehat A_i(s;\theta)
&=-\frac{\kappa_i}{s}
\int_{I_j}
\partial_\xi G_\theta(s;x_0,\xi)
\partial_\xi G_\theta(s;\xi,x_i)\,d\xi,\\
\partial_z\widehat A_i(s;\theta)
&=-\frac{\kappa_i}{s}
\left(\frac1{D_2}-\frac1{D_1}\right)
J_{G_\theta(s;x_0,\cdot)}(z)
J_{G_\theta(s;\cdot,x_i)}(z).
\end{aligned}}
\tag{7.3}
\]
These are exact expressions in the same Green functions already computed by the layered transfer-matrix method. They avoid differentiating numerically located eigenvalues and residues: one differentiates the Green kernel analytically with respect to the physical parameter.

For piecewise-constant layers, each Green-function factor and its one-sided flux are elementary combinations of hyperbolic or trigonometric functions of \(\sqrt{s/D_j}\) times the layer widths. Thus (7.1)--(7.3) can be inserted directly into the existing contour-integral representation of \(A_i(t)\). Interval bounds can be applied to the spatial integral for \(D_j\), or to the single interface-flux product for \(z\), before inverse Laplace transformation.

## 8. Consequence for the six-dimensional curvature derivative

The filtered derivatives
\[
P_i(t;\theta)=G_i'(t;\theta)
\]
are linear combinations of time derivatives of \(A_i\) and the principal eigenvalue. Equations (7.1)--(7.3), together with the Hellmann--Feynman and transmission-shape formulas for \(\partial_\alpha\lambda_1\), therefore give an exact contour-integrand formula for
\[
\partial_\alpha P_i,\qquad
\alpha\in\{D_1,D_2,D_3,z\}.
\]
Substitution into
\[
\partial_\alpha\log r
=\frac{\partial_\alpha P_R}{P_R}
-\frac{\partial_\alpha P_L}{P_L}
\]
and two time differentiations produce the parameter derivative of the rescaled curvature \(\Psi\). This closes the analytic representation layer for all six coordinates. The remaining quantitative task is to bound these explicit contour integrands uniformly on the chosen compact parameter-time box and to combine those bounds with the short- and late-time endpoint estimates.


## 9. Direction of interface motion at the benchmark

At the reference diffusivities
\[
D_1=25>D_2=\frac14,
\]
the transmission-shape coefficient is
\[
\frac1{D_2}-\frac1{D_1}=4-\frac1{25}=\frac{99}{25}>0.
\]
Therefore every simple eigenvalue satisfies
\[
\boxed{
\partial_z\lambda_n
=\frac{99}{25}J_{\phi_n}(z)^2\ge0.
}
\tag{9.1}
\]
The derivative is strict whenever the corresponding eigenfunction has nonzero interface flux. In particular, the principal decay rate increases when the faster first layer is extended into the slower second layer, provided its interface flux is nonzero.

The static resistance imbalance has the exact derivative
\[
\boxed{
\partial_zd_\infty
=\frac{2\mathcal R_R(1/D_2-1/D_1)}
{(\mathcal R_L+\mathcal R_R)^2}
=\frac{66}{25}>0
}
\tag{9.2}
\]
at the equal-resistance benchmark.

The optical distance from the release point to the left wall is
\[
d_L(z)=\frac z{\sqrt{D_1}}+
\frac{1/2-z}{\sqrt{D_2}},
\]
so
\[
\boxed{
\partial_z(d_R-d_L)
=\frac1{\sqrt{D_2}}-\frac1{\sqrt{D_1}}
=2-\frac15=\frac95>0.
}
\tag{9.3}
\]
Thus increasing \(z\) at the benchmark increases the static left-capture advantage, widens the short-time optical advantage of the left branch, and increases the spectral decay rates. These effects are all retained in the full response sensitivity. The finite-time derivative \(\partial_z\Delta(t)\) remains governed by the signed Duhamel correlation (3.3); its sign is determined by that time-dependent kernel expression.


## 10. Uniform integrability of the triangular Duhamel kernels

Let \(Q\) be a compact admissible parameter box with
\[
0<D_{\min}\le D_j\le D_{\max},\qquad
z_{\min}\le z\le z_{\max}<1/2,
\]
and Robin coefficients in a compact positive interval. Uniform one-dimensional transmission heat-kernel estimates give constants \(C,c>0\), depending only on \(Q\) and a fixed \(T<\infty\), such that for \(0<u\le T\),
\[
|\partial_xK_\theta(u;x,y)|
\le C u^{-1}\exp\left(-\frac{|x-y|^2}{cu}\right)
\]
on each side of an interface, with the corresponding one-sided flux estimate
\[
|J_{K_\theta(u;\cdot,y)}(z)|
\le C u^{-1}\exp\left(-\frac{|z-y|^2}{cu}\right).
\]

For the diffusivity response, the Gaussian product identity
\[
\frac{|x_0-\xi|^2}{a}+\frac{|\xi-x_i|^2}{b}
=
\frac{|x_0-x_i|^2}{a+b}
+\frac{a+b}{ab}
\left|\xi-\frac{bx_0+ax_i}{a+b}\right|^2
\]
implies
\[
\boxed{
\begin{aligned}
&\int_{I_j}
|\partial_\xi K_\theta(a;x_0,\xi)|
|\partial_\xi K_\theta(b;\xi,x_i)|\,d\xi\\
&\qquad\le
\frac{C_1}{\sqrt{ab(a+b)}}
\exp\left(-\frac{|x_0-x_i|^2}{c(a+b)}\right).
\end{aligned}}
\tag{10.1}
\]
Since \(|x_0-x_i|=1/2\), integration over the triangular time region is finite uniformly on \(Q\):
\[
\boxed{
\int_{\substack{a,b>0\\a+b\le T}}
\frac{\exp[-1/(4c(a+b))]}{\sqrt{ab(a+b)}}\,da\,db
=
\pi\int_0^Tq^{-1/2}e^{-1/(4cq)}\,dq<\infty.
}
\tag{10.2}
\]
Thus the first diffusivity variations of the cumulative capture probabilities are uniformly bounded on \(Q\) for \(0\le t\le T\).

For the interface response, assume the chosen box keeps the interface separated from both the release point and the two exterior walls:
\[
|x_0-z|\ge d_0>0,\qquad
|z-x_i|\ge d_1>0.
\]
The flux estimate gives
\[
\begin{aligned}
&\int_{\substack{a,b>0\\a+b\le T}}
|J_{K_\theta(a;x_0,\cdot)}(z)|
|J_{K_\theta(b;\cdot,x_i)}(z)|\,da\,db\\
&\quad\le C_2
\left(\int_0^T a^{-1}e^{-d_0^2/(ca)}\,da\right)
\left(\int_0^T b^{-1}e^{-d_1^2/(cb)}\,db\right)<\infty.
\end{aligned}
\tag{10.3}
\]
This proves uniform absolute convergence of the first interface-shape variation on \(Q\).

For the higher time jets needed in the filtered-curvature calculation, it is more efficient to use the spectral representation after obtaining the first parameter variation from Duhamel. On a compact positive-time interval, the uniform eigenvalue growth \(\lambda_n(\theta)\ge c_0(n-1)^2\), uniform eigenfunction trace bounds, and the differentiated transfer-matrix characteristic equation give locally uniform bounds for the required time derivatives and their first parameter derivatives. The Duhamel formulas (10.1)--(10.3) provide the exact first-variation identities; the spectral expansion supplies the compact-time jet bounds. The resulting constants are computable from the one-dimensional transfer matrix and the chosen compact box.

These bounds supply the analytic finiteness input for the constants \(B_{i,\alpha,k}\) in the six-parameter filtered-curvature lemma. Their outward numerical evaluation remains a separate interval-arithmetic step.


## 11. Closed transfer-matrix derivatives for all geometric parameters

For the resolvent equation
\[
-(Du')'+su=0,\qquad \Re s>0,
\]
use the state vector
\[
Y(x)=\begin{pmatrix}u(x)\\p(x)\end{pmatrix},
\qquad p(x)=D(x)u'(x).
\]
On a constant layer with diffusivity \(D\) and width \(h\), put
\[
q=\sqrt{\frac{s}{D}},\qquad \chi=qh,\qquad d=Dq=\sqrt{Ds}.
\]
The exact transfer matrix is
\[
\boxed{
T(D,h;s)=
\begin{pmatrix}
\cosh\chi&\dfrac{\sinh\chi}{d}\\[2mm]
d\sinh\chi&\cosh\chi
\end{pmatrix}.
}
\tag{11.1}
\]
Its two parameter derivatives are
\[
\boxed{
\partial_hT=
\begin{pmatrix}
q\sinh\chi&\dfrac{\cosh\chi}{D}\\[2mm]
s\cosh\chi&q\sinh\chi
\end{pmatrix},
}
\tag{11.2}
\]
and
\[
\boxed{
\partial_DT=
\frac1{2D}
\begin{pmatrix}
-\chi\sinh\chi&
-\dfrac{\sinh\chi+\chi\cosh\chi}{d}\\[3mm]
d(\sinh\chi-\chi\cosh\chi)&
-\chi\sinh\chi
\end{pmatrix}.
}
\tag{11.3}
\]
These formulas are analytic in \(s\) on the chosen resolvent branch and contain no numerical differentiation.

For the three layers, define
\[
T_1=T(D_1,z;s),\quad
T_2=T(D_2,1/2-z;s),\quad
T_3=T(D_3,1/2;s),
\]
and
\[
M(s;\theta)=T_3T_2T_1.
\]
The product rule gives
\[
\boxed{
\begin{aligned}
\partial_{D_1}M&=T_3T_2(\partial_DT_1),\\
\partial_{D_2}M&=T_3(\partial_DT_2)T_1,\\
\partial_{D_3}M&=(\partial_DT_3)T_2T_1,\\
\partial_zM&=T_3\left[-(\partial_hT_2)T_1
+T_2(\partial_hT_1)\right].
\end{aligned}}
\tag{11.4}
\]
The Robin boundary vectors are
\[
v_L=(1,\kappa_L)^{\mathsf T},\qquad
v_R=(1,-\kappa_R)^{\mathsf T},
\]
so
\[
\partial_{\kappa_L}v_L=(0,1)^{\mathsf T},\qquad
\partial_{\kappa_R}v_R=(0,-1)^{\mathsf T}.
\tag{11.5}
\]
Thus the transfer matrix, both boundary solutions, their Wronskian, and the Green kernel all have explicit derivatives in the six physical coordinates. In particular, if \(u_L\) and \(u_R\) are the left- and right-normalized solutions and
\[
W=u_Lp_R-p_Lu_R,
\]
then
\[
G_\theta(s;x,y)
=-\frac{u_L(x_<;s,\theta)u_R(x_>;s,\theta)}{W(s;\theta)}.
\tag{11.6}
\]
Differentiating (11.6) by the quotient and product rules gives the same resolvent sensitivities as (7.1)--(7.2). Equations (11.1)--(11.6) are the explicit transfer-matrix implementation of the six-coordinate derivative formulas.

## 12. Consequence for interval evaluation

For a fixed contour segment \(s\in\Gamma\) and a compact parameter box \(Q\), the entries of \(T_j\), \(\partial_{D_j}T_j\), and \(\partial_hT_j\) are elementary analytic functions of
\[
\sqrt{s/D_j}\,h_j.
\]
The same is true of \(M\), its six parameter derivatives, and the Green numerator and Wronskian. Once a lower bound on \(|W(s;\theta)|\) is available on \(\Gamma\times Q\), the quotient formula (11.6) gives outward bounds for
\[
G_\theta,\quad \partial_{\theta_\alpha}G_\theta,\quad
\partial_s^kG_\theta,\quad
\partial_s^k\partial_{\theta_\alpha}G_\theta
\]
by direct interval evaluation.

Substituting these bounds into the inverse-Laplace representation of \(A_i\), and then into (4.1) and the response-jet bounds of the six-parameter filtered-curvature lemma, produces \(B_{i,k}\), \(B_{i,\alpha,k}\), and ultimately \(M_\eta\).

The only new interval object required is the contour-parameter lower bound for the transfer Wronskian. All other expressions are explicit products, sums, and quotients of the transfer entries in (11.1)--(11.6). No parameter finite differences are needed.


## 13. Closed source-to-wall Green functions at the fixed source/interface

Because the release point \(x_0=1/2\) is the interface between layers 2 and 3, the two Green functions needed for capture have a particularly simple transfer representation.

Let
\[
v_L=(1,\kappa_L)^{\mathsf T},\qquad
v_R=(1,-\kappa_R)^{\mathsf T},
\]
\[
S=T_2T_1,\qquad M=T_3T_2T_1.
\]
The left-normalized state at the source is
\[
Y_L(x_0;s,\theta)=Sv_L,
\]
and the right-normalized state at the source is
\[
Y_R(x_0;s,\theta)=T_3^{-1}v_R.
\]
Write
\[
u_L(x_0)=e_1^{\mathsf T}Sv_L,\qquad
u_R(x_0)=e_1^{\mathsf T}T_3^{-1}v_R,
\]
and define the right-boundary residual
\[
\boxed{
\mathscr D(s;\theta)
=(\kappa_R,1)Mv_L.
}
\tag{13.1}
\]
The Green Wronskian is \(-\mathscr D\). With the resolvent convention
\[
(H_\theta+s)G_\theta(s;\cdot,y)=\delta_y,
\]
the two source-to-wall Green values are
\[
\boxed{
G_\theta(s;x_0,0)=\frac{u_R(x_0;s,\theta)}{\mathscr D(s;\theta)},
\qquad
G_\theta(s;x_0,1)=\frac{u_L(x_0;s,\theta)}{\mathscr D(s;\theta)}.
}
\tag{13.2}
\]
Therefore the Laplace transforms of the physical cumulative captures are
\[
\boxed{
\widehat A_L(s;\theta)
=\frac{\kappa_L}{s}
\frac{u_R(x_0;s,\theta)}{\mathscr D(s;\theta)},
\qquad
\widehat A_R(s;\theta)
=\frac{\kappa_R}{s}
\frac{u_L(x_0;s,\theta)}{\mathscr D(s;\theta)}.
}
\tag{13.3}
\]
This is the exact transfer-matrix form of the capture observables.

For any physical parameter coordinate \(\alpha\), differentiate (13.3):
\[
\boxed{
\begin{aligned}
\partial_\alpha\widehat A_L
={}&\frac{\partial_\alpha\kappa_L}{s}
\frac{u_R}{\mathscr D}
+\frac{\kappa_L}{s}
\left(
\frac{\partial_\alpha u_R}{\mathscr D}
-\frac{u_R\partial_\alpha\mathscr D}{\mathscr D^2}
\right),\\
\partial_\alpha\widehat A_R
={}&\frac{\partial_\alpha\kappa_R}{s}
\frac{u_L}{\mathscr D}
+\frac{\kappa_R}{s}
\left(
\frac{\partial_\alpha u_L}{\mathscr D}
-\frac{u_L\partial_\alpha\mathscr D}{\mathscr D^2}
\right).
\end{aligned}}
\tag{13.4}
\]
The derivatives in (13.4) are finite matrix products. In particular,
\[
\partial_\alpha u_L
=e_1^{\mathsf T}\bigl[(\partial_\alpha S)v_L
+S(\partial_\alpha v_L)\bigr],
\]
\[
\partial_\alpha u_R
=e_1^{\mathsf T}\left[
-T_3^{-1}(\partial_\alpha T_3)T_3^{-1}v_R
+T_3^{-1}(\partial_\alpha v_R)
\right],
\]
and
\[
\boxed{
\partial_\alpha\mathscr D
=(\partial_\alpha\kappa_R,0)Mv_L
+(\kappa_R,1)
\left[(\partial_\alpha M)v_L+M(\partial_\alpha v_L)\right].
}
\tag{13.5}
\]
Equations (11.2)--(11.5) give every matrix derivative appearing here.

The inverse Laplace transform of (13.4) gives \(\partial_\alpha A_i(t;\theta)\). Time derivatives are obtained by multiplying the integrand by powers of \(s\), with the standard small- and large-contour arcs controlled by the optical and Robin asymptotics. This gives a single explicit computational route for all six response-jet families:
\[
\partial_t^k A_i,\qquad
\partial_\alpha\partial_t^k A_i.
\]
It is algebraically equivalent to the Duhamel and spectral formulas, while being particularly convenient for outward interval evaluation because it avoids differentiating numerical roots or residues.

For \(\Re s>0\), \(\mathscr D(s;\theta)\ne0\), since \(H_\theta\) is positive self-adjoint. On a fixed inversion contour, a quantitative lower bound for \(|\mathscr D|\) is the remaining denominator estimate needed to turn (13.4) into uniform interval bounds.


## 14. High-frequency factorization of the transfer residual

The scalar residual in (13.1) has an explicit leading optical factor. For each layer put
\[
d_j=\sqrt{D_js},\qquad \chi_j=\frac{h_j}{\sqrt{D_j}}\sqrt{s},
\qquad (h_1,h_2,h_3)=(z,1/2-z,1/2).
\]
The exact layer matrix admits the rank-one decomposition
\[
T_j
=\frac{e^{\chi_j}}2
\begin{pmatrix}1\\d_j\end{pmatrix}
\begin{pmatrix}1&d_j^{-1}\end{pmatrix}
+\frac{e^{-\chi_j}}2
\begin{pmatrix}1\\-d_j\end{pmatrix}
\begin{pmatrix}1&-d_j^{-1}\end{pmatrix}.
\tag{14.1}
\]
Multiplying the three forward terms gives
\[
\boxed{
\mathscr D_{\rm fwd}(s;\theta)
=\frac{e^{\chi_1+\chi_2+\chi_3}}8
(\kappa_R+d_3)
\left(1+\frac{d_2}{d_3}\right)
\left(1+\frac{d_1}{d_2}\right)
\left(1+\frac{\kappa_L}{d_1}\right).
}
\tag{14.2}
\]
All remaining seven terms in the product contain at least one backward factor \(e^{-\chi_j}\). Relative to (14.2), each such term has an additional factor \(e^{-2\chi_j}\) for at least one layer. Since \(Q\) is compact and every layer width is bounded below by a positive number, there are constants \(c_*,C_*>0\) such that on the Bromwich line \(s=\sigma+i\omega\),
\[
\boxed{
\left|
\frac{\mathscr D(s;\theta)}
{\mathscr D_{\rm fwd}(s;\theta)}-1
\right|
\le C_*e^{-c_*\sqrt{|\omega|}}
}
\tag{14.3}
\]
uniformly for \(\theta\in Q\) and all sufficiently large \(|\omega|\).

Moreover, \(\Re d_3>0\), \(\Re(d_1^{-1})>0\), and \(d_2/d_3,d_1/d_2\) are positive real numbers. Hence
\[
|\kappa_R+d_3|\ge\Re d_3,\qquad
\left|1+\frac{\kappa_L}{d_1}\right|\ge1,
\]
and the two diffusivity-ratio factors in (14.2) are bounded below by positive constants on \(Q\). Thus, for a sufficiently large explicit cutoff \(\Omega\), (14.3) implies
\[
\boxed{
|\mathscr D(\sigma+i\omega;\theta)|
\ge c_Q(1+|\omega|)^{1/2}
\exp\left[
\Re\sqrt{\sigma+i\omega}
\sum_{j=1}^3\frac{h_j}{\sqrt{D_j}}
\right]
}
\tag{14.4}
\]
for \(|\omega|\ge\Omega\), with \(c_Q>0\).

The two source numerators have matching forward optical factors:
\[
u_R(x_0)
=\frac{e^{\chi_3}}2
\left(1+\frac{\kappa_R}{d_3}\right)
+O(e^{-\chi_3}\operatorname{poly}(|s|)),
\]
\[
u_L(x_0)
=\frac{e^{\chi_1+\chi_2}}4
\left(1+\frac{d_1}{d_2}\right)
\left(1+\frac{\kappa_L}{d_1}\right)
+O(e^{\Re(\chi_1+\chi_2)-c\sqrt{|s|}}\operatorname{poly}(|s|)).
\]
Combining these with (14.4) gives the optical resolvent decay
\[
\boxed{
|\partial_\theta^\nu\widehat A_L(\sigma+i\omega;\theta)|
\le C_{\nu,Q}(1+|\omega|)^{N_\nu}
e^{-\ell_L(\theta)\Re\sqrt{\sigma+i\omega}},
}
\]
\[
\boxed{
|\partial_\theta^\nu\widehat A_R(\sigma+i\omega;\theta)|
\le C_{\nu,Q}(1+|\omega|)^{N_\nu}
e^{-\ell_R(\theta)\Re\sqrt{\sigma+i\omega}},
}
\tag{14.5}
\]
where
\[
\ell_L(\theta)=\frac z{\sqrt{D_1}}+\frac{1/2-z}{\sqrt{D_2}},
\qquad
\ell_R(\theta)=\frac1{2\sqrt{D_3}}.
\]
The derivative order changes only the polynomial factor \(N_\nu\); the leading optical exponential is unchanged.

This proves the high-frequency tail mechanism required in (8.1). The remaining denominator check is finite-dimensional: on \(|\omega|\le\Omega\), compactness of \(Q\), \(\Re s=\sigma>0\), and positivity of \(H_\theta\) imply \(\mathscr D(s;\theta)\ne0\); an outward interval cover gives the explicit minimum modulus.


### 14.1 Explicit reflected-path remainder and contour-tail integral

The eight terms in the product expansion (14.1) are indexed by signs
\(\varepsilon_j\in\{+1,-1\}\). Relative to the all-forward term, the coefficient of a sign pattern is
\[
\frac{\kappa_R+\varepsilon_3d_3}{\kappa_R+d_3}
\prod_{j=1}^2
\frac{1+\varepsilon_{j+1}\varepsilon_jd_j/d_{j+1}}
{1+d_j/d_{j+1}}
\frac{1+\varepsilon_1\kappa_L/d_1}
{1+\kappa_L/d_1}.
\]
Every factor has modulus at most one: \(d_j/d_{j+1}=\sqrt{D_j/D_{j+1}}>0\), \(\Re d_3>0\), and \(\Re(\kappa_L/d_1)>0\). Every non-forward sign pattern contains at least one \(e^{-2\chi_j}\). Hence the relative remainder has the explicit bound
\[
\boxed{
\left|
\frac{\mathscr D}{\mathscr D_{\rm fwd}}-1
\right|
\le
7e^{-2\min_j\Re\chi_j}.
}
\tag{14.6}
\]

Let
\[
m_Q=\min_{\theta\in Q,\ j=1,2,3}
\frac{h_j(\theta)}{\sqrt{D_j}}>0.
\]
On \(s=\sigma+i\omega\),
\[
\Re\sqrt{s}\ge\sqrt{\frac{|\omega|}{2}},
\]
so
\[
7e^{-2\min_j\Re\chi_j}
\le7e^{-\sqrt2m_Q\sqrt{|\omega|}}.
\]
It is therefore sufficient to choose
\[
\boxed{
\Omega_Q=
\left(\frac{\log14}{\sqrt2m_Q}\right)^2
}
\tag{14.7}
\]
to make the relative remainder at most \(1/2\) for \(|\omega|\ge\Omega_Q\).

Since
\[
|\kappa_R+d_3|\ge\Re d_3
\ge\sqrt{D_{\min}}\sqrt{\frac{|\omega|}{2}},
\]
and the remaining forward factors in (14.2) have modulus at least one, we obtain the explicit residual lower bound
\[
\boxed{
|\mathscr D(\sigma+i\omega;\theta)|
\ge
\frac{\sqrt{D_{\min}}}{16\sqrt2}
\sqrt{|\omega|}
\exp\left[
\ell_{\rm tot,min}\sqrt{\frac{|\omega|}{2}}
\right],
\quad |\omega|\ge\Omega_Q,
}
\tag{14.8}
\]
where
\[
\ell_{\rm tot,min}
=\min_{\theta\in Q}\sum_{j=1}^3\frac{h_j(\theta)}{\sqrt{D_j}}>0.
\]
The source numerators in (13.2) grow at most like the corresponding forward optical exponent. Differentiating a finite number of times in \(s\) or in a physical parameter introduces only polynomial factors in \(|\omega|\). Thus for each fixed response-jet order there are explicit \(C,N<\infty\) such that
\[
|\partial_\theta^\nu\widehat A_i(\sigma+i\omega;\theta)|
\le C(1+|\omega|)^N
e^{-\ell_*\sqrt{|\omega|/2}},
\qquad |\omega|\ge\Omega_Q,
\tag{14.9}
\]
where
\[
\ell_*=\min_{\theta\in Q}\min(\ell_L(\theta),\ell_R(\theta))>0.
\]

The tail of every Bromwich L1 integral in (8.4)--(8.5) is therefore bounded by an incomplete gamma function. For \(m=k+N\),
\[
\boxed{
\int_{\Omega_Q}^{\infty}
\omega^m e^{-a\sqrt\omega}\,d\omega
=
2a^{-2m-2}\Gamma(2m+2,a\sqrt{\Omega_Q}),
\qquad a=\frac{\ell_*}{\sqrt2}.
}
\tag{14.10}
\]
The negative-frequency tail has the same bound. Consequently, the infinite contour is reduced to:
1. the explicit analytic tail (14.10);
2. a finite interval enclosure of the transfer residual and numerators on
   \([-\Omega_Q,\Omega_Q]\times Q\).

This fixes the contour truncation analytically before any interval computation begins.
