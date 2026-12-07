# Six-parameter normal form of the static capture-balance hypersurface

## 1. Exact static imbalance

For
\[
\theta=(D_1,D_2,D_3,z,\kappa_L,\kappa_R),
\]
the two total resistances are
\[
\mathcal R_L=\frac1{\kappa_L}+\frac z{D_1}
+\frac{1/2-z}{D_2},\qquad
\mathcal R_R=\frac1{\kappa_R}+\frac1{2D_3}.
\]
The limiting capture imbalance is
\[
d_\infty(\theta)=
\frac{\mathcal R_R-\mathcal R_L}{\mathcal R_R+\mathcal R_L}.
\]
The reference point
\[
\theta_0=\left(25,\frac14,1,\frac{25}{66},4,4\right)
\]
satisfies \(\mathcal R_L=\mathcal R_R=3/4\).

## 2. Theorem: exact normal vector

At any static-tie point with \(\mathcal R_L=\mathcal R_R=R\),
\[
\nabla d_\infty=\frac1{2R}\nabla(\mathcal R_R-\mathcal R_L).
\]
At the benchmark \(R=3/4\), direct differentiation gives
\[
\boxed{
\nabla d_\infty(\theta_0)=
\left(
\frac1{2475},
\frac{64}{99},
-\frac13,
\frac{66}{25},
\frac1{24},
-\frac1{24}
\right).
}
\tag{2.1}
\]
The components are ordered as \((D_1,D_2,D_3,z,\kappa_L,\kappa_R)\).

### Proof

At a tie, the numerator \(\mathcal R_R-\mathcal R_L\) vanishes, so differentiating the quotient leaves only the derivative of the numerator divided by \(2R\). The resistance derivatives are
\[
\begin{aligned}
&\partial_{D_1}\mathcal R_L=-z/D_1^2,\qquad
\partial_{D_2}\mathcal R_L=-(1/2-z)/D_2^2,\\
&\partial_{D_3}\mathcal R_R=-1/(2D_3^2),\qquad
\partial_z(\mathcal R_R-\mathcal R_L)=1/D_2-1/D_1,\\
&\partial_{\kappa_L}\mathcal R_L=-1/\kappa_L^2,\qquad
\partial_{\kappa_R}\mathcal R_R=-1/\kappa_R^2.
\end{aligned}
\]
Substitution of the benchmark coordinates and \(1/(2R)=2/3\) gives (2.1). \(\square\)

## 3. First-order normal/tangential decomposition

For a perturbation \(\delta\theta\),
\[
d_\infty(\theta_0+\delta\theta)
=\nabla d_\infty(\theta_0)\cdot\delta\theta
+O(\|\delta\theta\|^2).
\]
Thus the tangent space to the static-tie hypersurface at \(\theta_0\) is
\[
\boxed{
\frac{\delta D_1}{2475}
+\frac{64}{99}\delta D_2
-\frac13\delta D_3
+\frac{66}{25}\delta z
+\frac1{24}\delta\kappa_L
-\frac1{24}\delta\kappa_R=0.
}
\tag{3.1}
\]
The normal coordinate can be chosen as
\[
\nu(\delta\theta)=
\nabla d_\infty(\theta_0)\cdot\delta\theta.
\]
Five independent tangential coordinates, together with \(\nu\), form a local coordinate system by the implicit-function theorem because
\[
\partial_{\kappa_R}d_\infty(\theta_0)=-1/24\ne0.
\]
In particular, the static-tie hypersurface can be solved explicitly for \(\kappa_R\):
\[
\boxed{
\kappa_R=
\left[
\frac1{\kappa_L}
+\frac z{D_1}
+\frac{1/2-z}{D_2}
-\frac1{2D_3}
\right]^{-1},
}
\tag{3.2}
\]
whenever the bracket is positive. This formula gives an exact parameterization of the five-dimensional static-tie surface.

## 4. Exact side classification

Since \(\mathcal R_L+\mathcal R_R>0\),
\[
\operatorname{sgn}d_\infty
=\operatorname{sgn}(\mathcal R_R-\mathcal R_L).
\]
The local one-/two-crossing theorem therefore has the exact side assignment
\[
N_{\rm cross}=1\quad\text{on }\mathcal R_R\le\mathcal R_L,
\qquad
N_{\rm cross}=2\quad\text{on }\mathcal R_R>\mathcal R_L,
\]
inside the neighborhood where the filtered-ratio shape and endpoint hypotheses hold.

The normal form (3.1) is useful for choosing a six-dimensional box, but the nonlinear resistance difference, not its linearization, is the exact classification coordinate.

## 5. Consequence for the six-dimensional certification strategy

A rectangular six-dimensional box can be decomposed into:
- a five-dimensional tangential box on the static-tie surface, parameterized by (3.2);
- a one-dimensional normal interval measured by \(d_\infty\).

This separates two distinct certification tasks:
1. prove that the filtered-ratio one-lobe geometry persists over the five tangential directions and a small normal neighborhood;
2. use the exact sign of \(d_\infty\) to determine whether the late crossing exists.

The theorem supplies the exact static geometry. It does not by itself quantify the finite-time curvature radius \(M_{1/3}\), and no new six-dimensional crossing-count radius is claimed here.


## 6. Exact nonlinear normal coordinate

The static imbalance itself can be used as the normal coordinate, not merely its linearization. Let
\[
\nu=d_\infty\in(-1,1),
\]
and choose the five tangential coordinates
\[
\xi=(D_1,D_2,D_3,z,\kappa_L).
\]
Since
\[
\nu=\frac{\mathcal R_R-\mathcal R_L}
{\mathcal R_R+\mathcal R_L},
\]
we solve exactly for the right resistance:
\[
\mathcal R_R=\mathcal R_L\frac{1+\nu}{1-\nu}.
\]
Therefore
\[
\boxed{
\kappa_R(\xi,\nu)=
\left[
\mathcal R_L(\xi)\frac{1+\nu}{1-\nu}
-\frac1{2D_3}
\right]^{-1},
}
\tag{6.1}
\]
whenever the bracket is positive. This is an exact coordinate chart on every region where the right side is positive. Its inverse is precisely \(\nu=d_\infty(\theta)\).

At \(\nu=0\), (6.1) reduces to the tie-surface parameterization (3.2). The crossing-count classification becomes simply
\[
\boxed{
N_{\rm cross}(\xi,\nu)=
\begin{cases}
1,&\nu\le0,\\
2,&\nu>0,
\end{cases}}
\tag{6.2}
\]
throughout any neighborhood where the finite-time filtered-ratio hypotheses of the local classification theorem hold.

Thus the bifurcation geometry is exactly a product coordinate: five tangential physical parameters and one scalar normal coordinate equal to the static capture imbalance. This is preferable to a linearized normal coordinate because the sign classification is exact at every point in the chart.
