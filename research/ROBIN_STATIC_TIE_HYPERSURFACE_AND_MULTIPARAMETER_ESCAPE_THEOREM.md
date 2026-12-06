# Static-tie hypersurface and multiparameter escape of the late crossing

## 1. Parameter family

Fix the release point at \(x_0=1/2\), and let
\[
\theta=(D_1,D_2,D_3,z,\kappa_L,\kappa_R),
\qquad D_i>0,\quad 0<z<1/2,\quad \kappa_L,\kappa_R>0,
\]
with layer widths
\[
(w_1,w_2,w_3)=(z,1/2-z,1/2).
\]
The two total resistances are
\[
\mathcal R_L(\theta)=\frac1{\kappa_L}+\frac z{D_1}
+\frac{1/2-z}{D_2},\qquad
\mathcal R_R(\theta)=\frac1{\kappa_R}+\frac1{2D_3}.
\]
The static capture imbalance is
\[
d_\infty(\theta)=
\frac{\mathcal R_R(\theta)-\mathcal R_L(\theta)}
{\mathcal R_R(\theta)+\mathcal R_L(\theta)}.
\]

## 2. The static-tie hypersurface

**Theorem 1 (regularity and explicit equation of the static-tie surface).**
The set
\[
\mathcal S=\{\theta:d_\infty(\theta)=0\}
\]
is a smooth codimension-one hypersurface in the positive six-parameter domain. More explicitly, its equation is
\[
\boxed{
\frac1{\kappa_R}
=\frac1{\kappa_L}+\frac z{D_1}
+\frac{1/2-z}{D_2}-\frac1{2D_3},
}
\tag{2.1}
\]
whenever the right-hand side is positive. Equivalently,
\[
\boxed{
\kappa_R^*(D_1,D_2,D_3,z,\kappa_L)
=
\left[
\frac1{\kappa_L}+\frac z{D_1}
+\frac{1/2-z}{D_2}-\frac1{2D_3}
\right]^{-1}.
}
\tag{2.2}
\]
The surface is regular because
\[
\boxed{
\partial_{\kappa_R}d_\infty
=-\frac{2\mathcal R_L}
{\kappa_R^2(\mathcal R_L+\mathcal R_R)^2}<0.
}
\tag{2.3}
\]
In particular, the static imbalance is a valid local normal coordinate transverse to \(\mathcal S\).

### Proof

Since \(\mathcal R_L,\mathcal R_R>0\), the denominator of \(d_\infty\) is positive, so \(d_\infty=0\) is equivalent to \(\mathcal R_R=\mathcal R_L\). Solving this equality for \(1/\kappa_R\) gives (2.1) and (2.2). Differentiating the quotient gives (2.3), which never vanishes. The implicit-function theorem proves the hypersurface assertion. \(\square\)

At the benchmark
\[
\theta_0=\left(25,\frac14,1,\frac{25}{66},4,4\right),
\]
one has \(\mathcal R_L=\mathcal R_R=3/4\), and
\[
\nabla d_\infty(\theta_0)=
\left(
\frac1{2475},\frac{128}{99},-\frac13,
\frac{66}{25},\frac1{24},-\frac1{24}
\right),
\tag{2.4}
\]
where the coordinate order is \((D_1,D_2,D_3,z,\kappa_L,\kappa_R)\). Thus the normal direction is explicit.

For reference, the full gradient at any point is
\[
\boxed{
\begin{aligned}
\partial_{D_1}d_\infty
&=\frac{2\mathcal R_R z}{D_1^2(\mathcal R_L+\mathcal R_R)^2},\\
\partial_{D_2}d_\infty
&=\frac{2\mathcal R_R(1/2-z)}
{D_2^2(\mathcal R_L+\mathcal R_R)^2},\\
\partial_{D_3}d_\infty
&=-\frac{\mathcal R_L}
{D_3^2(\mathcal R_L+\mathcal R_R)^2},\\
\partial_zd_\infty
&=\frac{2\mathcal R_R(1/D_2-1/D_1)}
{(\mathcal R_L+\mathcal R_R)^2},\\
\partial_{\kappa_L}d_\infty
&=\frac{2\mathcal R_R}
{\kappa_L^2(\mathcal R_L+\mathcal R_R)^2},\\
\partial_{\kappa_R}d_\infty
&=-\frac{2\mathcal R_L}
{\kappa_R^2(\mathcal R_L+\mathcal R_R)^2}.
\end{aligned}}
\tag{2.5}
\]

## 3. Multidimensional late-root escape theorem

Let \(\theta(s)\) be a \(C^2\) parameter path with
\[
\theta(0)=\theta_0\in\mathcal S,\qquad
d_\infty(\theta(s))>0\quad(s>0),
\]
and assume the path crosses \(\mathcal S\) transversely:
\[
c:=\left.\frac{d}{ds}d_\infty(\theta(s))\right|_{s=0}>0.
\]
Suppose the local one-/two-crossing classification holds along this path, and the physical spectral expansion is
\[
\Delta(t;\theta)
=d_\infty(\theta)-a_1(\theta)e^{-\lambda_1(\theta)t}
+O(e^{-\lambda_2(\theta)t}),
\tag{3.1}
\]
uniformly for \(\theta\) near \(\theta_0\), with
\[
a_1(\theta_0)=a_0>0,\qquad
\lambda_1(\theta_0)=\lambda_0>0,\qquad
\lambda_2(\theta_0)>\lambda_1(\theta_0).
\]

**Theorem 2 (logarithmic escape along a transverse parameter path).**
Let \(t_2(s)\) be the late positive-time zero. Then
\[
\boxed{
t_2(s)=\frac1{\lambda_0}
\log\frac{a_0}{cs}+o(1)
\qquad(s\downarrow0).
}
\tag{3.2}
\]
Thus the leading divergence depends only on the normal speed \(c\) at which the path crosses the static-tie hypersurface and on the baseline ground-mode data \((a_0,\lambda_0)\).

### Proof

Transversality gives
\[
d_\infty(\theta(s))=cs+O(s^2).
\]
Smoothness of the simple ground eigenvalue and its coefficient gives
\[
\lambda_1(\theta(s))=\lambda_0+O(s),\qquad
a_1(\theta(s))=a_0+O(s).
\]
At the late root, (3.1) implies
\[
d_\infty=a_1e^{-\lambda_1t_2}
\left[1+O\left(e^{-(\lambda_2-\lambda_1)t_2}\right)\right].
\]
Since \(d_\infty\to0^+\), the late root tends to infinity. Taking logarithms,
\[
t_2(s)=\frac1{\lambda_1(\theta(s))}
\log\frac{a_1(\theta(s))}{d_\infty(\theta(s))}+o(1).
\]
Substitution of the three expansions gives (3.2). \(\square\)

The same argument applies to any smooth path with nonzero normal velocity, not only to a path that varies one Robin coefficient.

## 4. Two-term expansion in the natural normal coordinate

Use
\[
\delta=d_\infty(\theta)>0
\]
as the local normal coordinate. Suppose the path is parameterized by \(\delta\), and write
\[
\lambda_1(\delta)=\lambda_0+\lambda_\delta\delta+O(\delta^2),
\qquad
a_1(\delta)=a_0+a_\delta\delta+O(\delta^2).
\]
Assume additionally
\[
\lambda_2(\theta_0)>2\lambda_1(\theta_0)
\]
and a locally uniform spectral remainder with the corresponding first parameter derivative. Then the second and higher modes contribute \(o(\delta)\) to the root equation after division by the leading ground-mode term. Consequently,
\[
t_2(\delta)=
\frac1{\lambda_1(\delta)}
\log\frac{a_1(\delta)}{\delta}
+o(\delta).
\]
Expanding yields
\[
\boxed{
\begin{aligned}
t_2(\delta)
={}&\frac1{\lambda_0}\log\frac{a_0}{\delta}\\
&-\frac{\lambda_\delta}{\lambda_0^2}
\delta\log\frac{a_0}{\delta}
+\frac{a_\delta}{\lambda_0a_0}\delta
+o(\delta).
\end{aligned}}
\tag{4.1}
\]
This is the coordinate-invariant form of the two-term late-root expansion. For the transverse right-wall path, \(\delta=(4-\kappa_R)/24+O((4-\kappa_R)^2)\), and (4.1) reduces to the expansion in the reactivity coordinate.

## 5. Relation to the crossing-count theorem

The static-tie hypersurface separates the two crossing regimes. Whenever the filtered-response shape theorem and the uniform endpoint hypotheses hold in a neighborhood of a point of \(\mathcal S\),
\[
\boxed{
N_{\rm cross}(\theta)=
\begin{cases}
1,&d_\infty(\theta)\le0,\\
2,&d_\infty(\theta)>0.
\end{cases}}
\tag{5.1}
\]
The first crossing is a regular finite-time root and therefore continues smoothly by the implicit-function theorem. The second crossing is created at infinity on the \(d_\infty>0\) side and obeys the logarithmic law (3.2).

The geometry of the bifurcation is therefore fully specified:

- the codimension-one surface is the equal-resistance surface;
- its normal coordinate is the static capture imbalance \(d_\infty\);
- the finite crossing persists smoothly through the surface;
- the late crossing exists on one side and escapes logarithmically to infinity at the surface.

## 6. Scope

The hypersurface equation, its gradient, and the pathwise monotonicity of capture probabilities under Robin-reactivity changes are exact analytic statements. The local one-/two-crossing classification is conditional on the filtered-ratio shape and uniform endpoint hypotheses. At the present benchmark, the six-dimensional qualitative theorem and the explicit one-dimensional right-wall slice theorem provide the existing model-specific inputs. A quantitative six-dimensional box is a separate extension.
