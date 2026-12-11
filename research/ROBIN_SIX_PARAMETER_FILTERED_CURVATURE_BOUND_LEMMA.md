> **Q1 status update (2026-12-11).** The Q1-specific compact response-jet bound that this note originally left open has since been evaluated in \`q1_response_jet_output.json\`. The certified values include \(M_{\rm relative}=542786.1336644481\ldots\), \(m_{1/3}>1.4306\), and a central persistence radius greater than \(1.3178\times10^{-6}\). The physical Q1 relative radius is below \(1.7395\times10^{-9}\), and the central persistence check passes. The Q1 short-time, threshold, and global crossing-count certificates are recorded in \`Q1_GLOBAL_AT_MOST_TWO_CROSSINGS_MANIFEST.json\`. The general compact-box contour bounds developed in this note remain a broader research task.

# Six-parameter filtered-curvature bound lemma

## 1. Fixed compact region

Let
\[
\theta=(D_1,D_2,D_3,z,\kappa_L,\kappa_R),\qquad
\theta_0=\left(25,\frac14,1,\frac{25}{66},4,4\right).
\]
Choose a closed admissible parameter box \(Q\) around \(\theta_0\), with
\[
0<D_{\min}\le D_j\le D_{\max},\quad
0<z_{\min}\le z\le z_{\max}<\frac12,\quad
0<\kappa_{\min}\le\kappa_i\le\kappa_{\max}.
\]
Fix \(0<\eta<1/2\). Let \(t_*(\theta)\) be the simple right endpoint of the positive component of
\[
r_\theta(t)=\frac{P_R(t;\theta)}{P_L(t;\theta)},\qquad
P_i(t;\theta)=G_i'(t;\theta).
\]
Assume the endpoint remains simple on \(Q\), and define the fixed-coordinate strip
\[
\mathcal K_\eta=\{(s,\theta):\eta\le s\le1-\eta,\ \theta\in Q\},
\qquad t=s\,t_*(\theta).
\]
On this strip \(P_L,P_R\) are strictly positive.

Define
\[
g(t,\theta)=\log r_\theta(t),\qquad
\Psi(s,\theta)=t_*(\theta)^2g_{tt}(s\,t_*(\theta),\theta).
\]

## 2. Exact parameter derivative

For each coordinate \(\alpha\in\{D_1,D_2,D_3,z,\kappa_L,\kappa_R\}\), put
\[
q_{i,\alpha}(t,\theta)
=\frac{\partial_\alpha P_i(t;\theta)}{P_i(t;\theta)}.
\]
Since \(g=\log P_R-\log P_L\),
\[
\partial_\alpha g_{tt}
=\partial_t^2(q_{R,\alpha}-q_{L,\alpha}).
\]
Differentiating the moving-endpoint coordinate gives
\[
\partial_\alpha t_*
=-\frac{\partial_\alpha P_R(t_*;\theta)}
{\partial_tP_R(t_*;\theta)}.
\]
Therefore
\[
\boxed{
\begin{aligned}
\partial_\alpha\Psi(s,\theta)
={}&2t_*\partial_\alpha t_*\,g_{tt}(st_*,\theta)\\
&+t_*^2\left[
\partial_t^2(q_{R,\alpha}-q_{L,\alpha})(st_*,\theta)
+s\,\partial_\alpha t_*\,g_{ttt}(st_*,\theta)
\right].
\end{aligned}}
\tag{2.1}
\]
This is the exact six-coordinate derivative of the rescaled curvature.

## 3. Algebraic upper bound from response jets

Suppose the following uniform enclosures have been obtained on \(Q\) and the corresponding time sets:
\[
P_i\ge p_i>0,
\qquad
|\partial_t^kP_i|\le B_{i,k}\quad(0\le k\le3),
\]
\[
|\partial_\alpha\partial_t^kP_i|
\le B_{i,\alpha,k}\quad(0\le k\le2),
\]
\[
t_*\le T_*,\qquad
|\partial_\alpha t_*|\le T_\alpha.
\]
Define
\[
B_g=
\sum_{i=L,R}\left(
\frac{B_{i,2}}{p_i}
+\frac{B_{i,1}^2}{p_i^2}
\right),
\]
\[
B_{g,3}=
\sum_{i=L,R}\left(
\frac{B_{i,3}}{p_i}
+\frac{3B_{i,2}B_{i,1}}{p_i^2}
+\frac{2B_{i,1}^3}{p_i^3}
\right),
\]
and
\[
\begin{aligned}
B_{q,\alpha}
=\sum_{i=L,R}\bigg(
&\frac{B_{i,\alpha,2}}{p_i}
+\frac{B_{i,2}B_{i,\alpha,0}}{p_i^2}
+\frac{2B_{i,1}B_{i,\alpha,1}}{p_i^2}\\
&+\frac{2B_{i,1}^2B_{i,\alpha,0}}{p_i^3}
\bigg).
\end{aligned}
\]
The identities
\[
(\log P_i)_{tt}
=\frac{P_i''}{P_i}-\left(\frac{P_i'}{P_i}\right)^2,
\]
\[
(\log P_i)_{ttt}
=\frac{P_i'''}{P_i}
-\frac{3P_i'P_i''}{P_i^2}
+\frac{2(P_i')^3}{P_i^3}
\]
and
\[
\partial_t^2\left(\frac{\partial_\alpha P_i}{P_i}\right)
=
\frac{\partial_\alpha P_i''}{P_i}
-\frac{P_i''\partial_\alpha P_i}{P_i^2}
-\frac{2P_i'\partial_\alpha P_i'}{P_i^2}
+\frac{2(P_i')^2\partial_\alpha P_i}{P_i^3}
\]
then imply
\[
\boxed{
\sup_{\mathcal K_\eta}|\partial_\alpha\Psi|
\le
M_{\eta,\alpha}:=
2T_*T_\alpha B_g
+T_*^2(B_{q,\alpha}+T_\alpha B_{g,3}).
}
\tag{3.1}
\]
For a chosen scaled parameter norm
\[
\|\delta\theta\|_{\mathbf s}
=\left(\sum_{\alpha}s_\alpha^2\delta\theta_\alpha^2\right)^{1/2},
\]
the corresponding gradient bound is
\[
\boxed{
\|\nabla_{\mathbf s}\Psi\|_2
\le
M_\eta:=
\left(\sum_\alpha\frac{M_{\eta,\alpha}^2}{s_\alpha^2}\right)^{1/2}.
}
\tag{3.2}
\]
The scales \(s_\alpha>0\) are fixed before the parameter-box calculation.

## 4. How the six response-jet bounds are obtained

The normalized responses are
\[
F_i(t;\theta)=\frac{A_i(t;\theta)}{A_i(\infty;\theta)},
\qquad
G_i=F_i+\frac{F_i'}{\lambda_1},
\qquad
P_i=F_i'+\frac{F_i''}{\lambda_1}.
\]
Thus
\[
\partial_\alpha P_i
=\partial_\alpha F_i'
+\frac{\partial_\alpha F_i''}{\lambda_1}
-\frac{F_i''\partial_\alpha\lambda_1}{\lambda_1^2}.
\tag{4.1}
\]
The static normalization \(A_i(\infty)\) and all its six derivatives are explicit rational functions of the two resistances.

The remaining response derivatives have two exact representations.

### 4.1 Robin coordinates

For \(\alpha=\kappa_L,\kappa_R\), the exponential boundary-local-time representation gives all parameter derivatives. In particular, the right-wall derivatives are Laplace moments of the positive local-time measure:
\[
\partial_{\kappa_R}^n\Delta(t;\theta)
=(-1)^n\int_0^\infty x^ne^{-\kappa_Rx}\,d\mu_t(x).
\]
The left-wall formula has the opposite sign. Time derivatives are obtained by differentiating the heat-kernel boundary flux before taking the local-time expectation.

### 4.2 Diffusivity and interface coordinates

For \(D_j\), the exact heat-kernel derivative is
\[
\partial_{D_j}K_\theta(t;x,y)
=-\int_0^t\!\int_{I_j}
\partial_\xi K_\theta(t-a;x,\xi)
\partial_\xi K_\theta(a;\xi,y)\,d\xi\,da.
\]
For the moving interface, with continuous flux
\[
J_u(z)=D_1u'(z-)=D_2u'(z+),
\]
the transmission-shape derivative is
\[
\partial_zK_\theta(t;x,y)
=-\left(\frac1{D_2}-\frac1{D_1}\right)
\int_0^t
J_{K_\theta(t-a;x,\cdot)}(z)
J_{K_\theta(a;\cdot,y)}(z)\,da.
\]
Integrating these kernel derivatives over the capture time produces the triangular time convolution
\[
\partial_\alpha A_i(t;\theta)
=-\kappa_i\int_{\substack{a,b\ge0\\a+b\le t}}
V_\alpha[
K_\theta(a;x_0,\cdot),K_\theta(b;\cdot,x_i)
]\,da\,db,
\tag{4.2}
\]
where
\[
V_{D_j}[u,v]=\int_{I_j}u'v'\,dx,\qquad
V_z[u,v]=\left(\frac1{D_2}-\frac1{D_1}\right)J_u(z)J_v(z).
\]
Equation (4.2) is a triangular convolution over two independent heat times; it is not a one-dimensional integral with the two heat times constrained to sum to \(t\).

The resolvent versions are
\[
\partial_{D_j}G_\theta(s;x,y)
=-\int_{I_j}\partial_\xi G_\theta(s;x,\xi)
\partial_\xi G_\theta(s;\xi,y)\,d\xi,
\]
\[
\partial_zG_\theta(s;x,y)
=-\left(\frac1{D_2}-\frac1{D_1}\right)
J_{G_\theta(s;x,\cdot)}(z)
J_{G_\theta(s;\cdot,y)}(z).
\]
For the piecewise-constant three-layer model, all Green functions and interface fluxes are explicit transfer-matrix expressions. These are the preferred formulas for interval evaluation of the response jets.

## 5. Compact persistence theorem

Let
\[
m_\eta=-\max_{\eta\le s\le1-\eta}\Psi(s,\theta_0)>0
\]
be the baseline curvature margin. If the response-jet bounds in Section 3 hold on a preliminary admissible box \(Q\), then
\[
\boxed{
\|\theta-\theta_0\|_{\mathbf s}
\le\frac{m_\eta}{2M_\eta}
\quad\Longrightarrow\quad
\Psi(s,\theta)\le-\frac{m_\eta}{2}
\quad(\eta\le s\le1-\eta).
}
\tag{5.1}
\]
This is the compact-time part of the six-dimensional stability theorem.

The complete parameter neighborhood is obtained by intersecting (5.1) with the uniform short-time optical radius and the uniform simple-threshold radius. The global late-time sign is handled by the uniform spectral-tail estimate.

## 6. Status and next proof obligation

Established in the companion notes:
- exact six-coordinate first-variation representations;
- exact moving-interface flux shape derivative;
- exact formula (2.1) for \(\partial_\alpha\Psi\);
- algebraic conversion (3.1)--(3.2) from response-jet bounds to \(M_\eta\).

Still to be evaluated:
- outward bounds \(B_{i,k}\) and \(B_{i,\alpha,k}\) on the chosen compact box;
- the baseline margin \(m_\eta\) in the same fixed \(s\)-coordinate;
- uniform short-time and threshold-end radii.

No six-dimensional numerical radius is claimed in this note. The theorem isolates the exact finite set of interval quantities required to produce one.


## 7. An explicit baseline curvature margin

The fixed benchmark certificate gives
\[
0.10462124<t_*(\theta_0)<0.10462125,
\]
and on the full time interval
\[
0.025\le t\le0.070
\]
it gives
\[
h_X'(t)-h_T'(t)>130.7068366401,\qquad
\mathcal R(t)<0.
\]
Since
\[
g_{tt}(t,\theta_0)
=-(h_X'-h_T')+\mathcal R(t),
\]
we have
\[
g_{tt}(t,\theta_0)<-130.7068366401
\qquad(0.025\le t\le0.070).
\]

Choose
\[
\eta=\frac13.
\]
For every \(s\in[1/3,2/3]\),
\[
\frac{t_*(\theta_0)}3
< s\,t_*(\theta_0)
<\frac{2t_*(\theta_0)}3,
\]
and the threshold bracket places this entire interval inside \([0.025,0.070]\). Therefore
\[
\Psi(s,\theta_0)
=t_*(\theta_0)^2g_{tt}(s t_*(\theta_0),\theta_0)
<-130.7068366401(0.10462124)^2.
\]
Outward-rounded scalar arithmetic gives
\[
\boxed{
m_{1/3}
:=-\max_{1/3\le s\le2/3}\Psi(s,\theta_0)
>1.4306.
}
\tag{7.1}
\]
Thus the compact-region persistence radius in (5.1) can be written explicitly as
\[
\boxed{
\rho_{\rm central}
=\frac{m_{1/3}}{2M_{1/3}}
>\frac{0.7153}{M_{1/3}}.
}
\tag{7.2}
\]
The baseline margin is now a numerical theorem input, not an unevaluated compactness constant. The remaining central-region task is the uniform response-jet bound \(M_{1/3}\).


## 8. Bromwich \(L^1\) bounds for the response jets

The source-to-wall transfer formulas give
\[
\widehat A_i(s;\theta)
=\frac{\kappa_i}{s}\frac{U_i(s;\theta)}{\mathscr D(s;\theta)},
\qquad i=L,R,
\]
where \(U_L=u_R(x_0)\), \(U_R=u_L(x_0)\), and \(\mathscr D\) is the scalar transfer residual in (13.1) of the Duhamel/transfer theorem.

Choose a fixed Bromwich line \(\Re s=\sigma>0\). Since the source and both walls are separated by a uniformly positive optical distance on \(Q\), the layered transfer representation has the uniform high-frequency form
\[
\boxed{
\left|\partial_\theta^\nu\widehat A_i(\sigma+i\omega;\theta)\right|
\le
C_{\nu}(1+|\omega|)^{N_\nu}
\exp[-\ell_*\,\Re\sqrt{\sigma+i\omega}],
}
\tag{8.1}
\]
for every fixed finite multi-index \(\nu\), with \(\ell_*>0\) the minimum source-to-wall optical distance over \(Q\). The constants follow from the explicit transfer matrices, their derivatives, and a uniform lower bound for \(|\mathscr D|\) on the finite part of the contour. Since
\[
\Re\sqrt{\sigma+i\omega}\asymp\sqrt{|\omega|}
\qquad(|\omega|\to\infty),
\]
the right side of (8.1) is integrable after multiplication by any fixed power of \(|s|\).

All time derivatives of the capture response are therefore given by absolutely convergent Bromwich integrals:
\[
A_i^{(k)}(t;\theta)
=\frac1{2\pi}\int_{-\infty}^{\infty}
e^{(\sigma+i\omega)t}
(\sigma+i\omega)^k
\widehat A_i(\sigma+i\omega;\theta)\,d\omega,
\tag{8.2}
\]
and
\[
\partial_\alpha A_i^{(k)}(t;\theta)
=\frac1{2\pi}\int_{-\infty}^{\infty}
e^{(\sigma+i\omega)t}
(\sigma+i\omega)^k
\partial_\alpha\widehat A_i(\sigma+i\omega;\theta)\,d\omega.
\tag{8.3}
\]
The optical flatness at \(t=0\) removes the initial-value terms in the Laplace differentiation formula.

Consequently, for any fixed \(0<t_-\le t\le t_+<\infty\), define the computable outward bounds
\[
\boxed{
\mathfrak B_{i,k}
=\frac{e^{\sigma t_+}}{2\pi}
\int_{\mathbb R}
|\sigma+i\omega|^k
\sup_{\theta\in Q}
|\widehat A_i(\sigma+i\omega;\theta)|\,d\omega,
}
\tag{8.4}
\]
\[
\boxed{
\mathfrak B_{i,\alpha,k}
=\frac{e^{\sigma t_+}}{2\pi}
\int_{\mathbb R}
|\sigma+i\omega|^k
\sup_{\theta\in Q}
|\partial_\alpha\widehat A_i(\sigma+i\omega;\theta)|\,d\omega.
}
\tag{8.5}
\]
Then
\[
|A_i^{(k)}|\le\mathfrak B_{i,k},\qquad
|\partial_\alpha A_i^{(k)}|
\le\mathfrak B_{i,\alpha,k}
\]
uniformly on \([t_-,t_+]\times Q\).

Let \(a_i(\theta)=A_i(\infty;\theta)>0\), and suppose
\[
a_i\ge a_{i,\min}>0,\qquad
|\partial_\alpha a_i|\le a_{i,\alpha}^{(1)}.
\]
For \(k\ge1\), the normalized response bounds are
\[
\boxed{
|F_i^{(k)}|
\le\frac{\mathfrak B_{i,k}}{a_{i,\min}},
}
\tag{8.6}
\]
\[
\boxed{
|\partial_\alpha F_i^{(k)}|
\le
\frac{\mathfrak B_{i,\alpha,k}}{a_{i,\min}}
+\frac{\mathfrak B_{i,k}a_{i,\alpha}^{(1)}}{a_{i,\min}^2}.
}
\tag{8.7}
\]
The explicit formulas
\[
P_i=F_i'+\frac{F_i''}{\lambda_1},
\qquad
\partial_\alpha P_i
=\partial_\alpha F_i'
+\frac{\partial_\alpha F_i''}{\lambda_1}
-\frac{F_i''\partial_\alpha\lambda_1}{\lambda_1^2}
\]
then convert (8.6)--(8.7) into the response-jet constants \(B_{i,k}\) and \(B_{i,\alpha,k}\) of Section 3.

Thus the compact curvature bound \(M_\eta\) is reduced to finitely many one-dimensional outward contour integrals of explicit transfer-matrix expressions. The remaining numerical certification is a fixed contour-tail and finite-contour interval calculation, not a six-dimensional parameter grid.


The static capture normalizations have explicit derivatives. With
\[
S=\mathcal R_L+\mathcal R_R,\qquad
a_L=\frac{\mathcal R_R}{S},\qquad
a_R=\frac{\mathcal R_L}{S},
\]
one has
\[
\boxed{
\partial_\alpha a_L
=\frac{\mathcal R_L\,\partial_\alpha\mathcal R_R
-\mathcal R_R\,\partial_\alpha\mathcal R_L}{S^2},
\qquad
\partial_\alpha a_R
=\frac{\mathcal R_R\,\partial_\alpha\mathcal R_L
-\mathcal R_L\,\partial_\alpha\mathcal R_R}{S^2}.
}
\tag{8.8}
\]
The only nonzero resistance derivatives are
\[
\begin{aligned}
&\partial_{D_1}\mathcal R_L=-\frac z{D_1^2},\qquad
\partial_{D_2}\mathcal R_L=-\frac{1/2-z}{D_2^2},\\
&\partial_z\mathcal R_L=\frac1{D_1}-\frac1{D_2},\qquad
\partial_{\kappa_L}\mathcal R_L=-\frac1{\kappa_L^2},\\
&\partial_{D_3}\mathcal R_R=-\frac1{2D_3^2},\qquad
\partial_{\kappa_R}\mathcal R_R=-\frac1{\kappa_R^2}.
\end{aligned}
\tag{8.9}
\]
Thus \(a_{i,\alpha}^{(1)}\) in (8.7) is an explicit rational bound on \(Q\).
