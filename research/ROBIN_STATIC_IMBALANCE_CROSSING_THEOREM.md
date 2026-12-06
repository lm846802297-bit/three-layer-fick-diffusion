# Static-imbalance classification of cumulative-capture crossings

## 1. Purpose

This note isolates the mathematical mechanism behind the local parameter-stability result. It separates the abstract crossing theorem from the model-specific work needed to verify its hypotheses. The theorem is not a numerical scan: once its shape and endpoint hypotheses hold, the crossing count follows from two exact filter identities, generalized Rolle, and the static limit.

## 2. Filter identities

Let \(A_L,A_R\) be cumulative capture functions with
\[
A_L(0)=A_R(0)=0.
\]
Let \(\lambda_1>0\) be a distinguished decay rate and define
\[
G_i(t)=A_i(t)+\frac{A_i'(t)}{\lambda_1},\qquad i=L,R.
\]
Set
\[
\Delta(t)=A_L(t)-A_R(t),\qquad
H(t)=G_L(t)-G_R(t),\qquad
r(t)=\frac{G_R'(t)}{G_L'(t)}.
\]
Assume \(G_L'(t)>0\) for \(t>0\). Direct differentiation gives
\[
\frac{d}{dt}\left(e^{\lambda_1t}\Delta(t)\right)
=\lambda_1e^{\lambda_1t}H(t),
\tag{2.1}
\]
and
\[
H'(t)=G_L'(t)\,[1-r(t)].
\tag{2.2}
\]
These identities are the only model-specific algebra used in the abstract zero-counting argument.

## 3. Theorem

**Theorem (static-imbalance classification).** Suppose \(A_L,A_R\) and the filtered functions above are sufficiently smooth on \((0,\infty)\), continuous at \(t=0\), and satisfy:

1. \(G_L(0)=G_R(0)=0\) and \(G_L'(t)>0\) for every \(t>0\);
2. the equation \(r(t)=1\) has at most two positive roots counted with multiplicity;
3. \(\Delta(t)>0\) for all sufficiently small \(t>0\);
4. there is \(T<\infty\) such that
   \[
   \Delta(T)<0,\qquad \Delta'(t)>0\quad(t\ge T);
   \]
5. the finite static limit \(d_\infty=\lim_{t\to\infty}\Delta(t)\) exists.

Then every positive-time zero of \(\Delta\) is simple, and the number of positive-time zeros is
\[
\boxed{
N_+(\Delta)=
\begin{cases}
1,&d_\infty\le0,\\[1mm]
2,&d_\infty>0.
\end{cases}}
\tag{3.1}
\]

### Proof

Write \(F(t)=e^{\lambda_1t}\Delta(t)\). Since \(F(0)=0\), if the positive zeros of \(\Delta\) have total multiplicity \(m\), generalized Rolle's theorem applied to the \(m+1\) zeros of \(F\), including the zero at the origin, implies that \(F'\) has at least \(m\) positive zeros counted with multiplicity. By (2.1), these are zeros of \(H\).

Since \(H(0)=0\), a second application of generalized Rolle implies that \(H'\) has at least \(m\) positive zeros counted with multiplicity. By (2.2) and \(G_L'>0\), these are zeros of \(1-r\). Hypothesis 2 therefore gives \(m\le2\).

Hypotheses 3 and 4 imply that \(\Delta\) has at least one positive zero before \(T\). If \(d_\infty\le0\), strict increase on \([T,\infty)\) and convergence to \(d_\infty\) imply
\[
\Delta(t)<d_\infty\le0,\qquad t\ge T.
\]
There is no late zero, so the unique earlier zero is the only one.

If \(d_\infty>0\), continuity, \(\Delta(T)<0\), and the positive limiting value give a late zero. Strict increase makes this late zero unique and simple. The multiplicity bound \(m\le2\) excludes any other positive zero. The earlier zero must also be simple: it changes sign from positive to negative, and the total multiplicity is at most two. This proves (3.1). \(\square\)

## 4. Robin-diffusion specialization

For the three-layer Fick--Robin problem with source at \(x_0=1/2\), layer widths
\[
(w_1,w_2,w_3)=(z,1/2-z,1/2),
\]
diffusivities \((D_1,D_2,D_3)\), and wall reaction rates \((\kappa_L,\kappa_R)\), the branch resistances are
\[
\mathcal R_L=\frac1{\kappa_L}+\frac{z}{D_1}
+\frac{1/2-z}{D_2},\qquad
\mathcal R_R=\frac1{\kappa_R}+\frac1{2D_3}.
\]
The zero-frequency splitting probabilities give
\[
\boxed{
d_\infty=
\lim_{t\to\infty}(A_L-A_R)
=\frac{\mathcal R_R-\mathcal R_L}
{\mathcal R_R+\mathcal R_L}.}
\tag{4.1}
\]
Consequently, whenever hypotheses 1--4 of the theorem hold, the crossing count is controlled exactly by the sign of the static resistance imbalance.

At the equal-resistance benchmark
\[
(D_1,D_2,D_3)=\left(25,\frac14,1\right),\quad
(w_1,w_2,w_3)=\left(\frac{25}{66},\frac4{33},\frac12\right),\quad
\kappa_L=\kappa_R=4,
\]
both branch resistances equal \(3/4\), so \(d_\infty=0\) and there is exactly one positive-time crossing.

If only \(\kappa_R\) varies, then
\[
d_\infty(\kappa_R)=\frac{4-\kappa_R}{4+5\kappa_R}.
\]
Thus the local classification is
\[
N_+(\Delta_{\kappa_R})=
\begin{cases}
2,&\kappa_R<4,\\
1,&\kappa_R\ge4,
\end{cases}
\]
throughout any parameter interval on which the filtered-ratio shape and endpoint hypotheses have been established.

## 5. Logarithmic escape of the additional crossing

Suppose, on the two-crossing side, the late-time expansion is
\[
\Delta(t)=d_\infty-a_1e^{-\lambda_1t}
+O(e^{-\lambda_2t}),\qquad
a_1>0,\quad \lambda_2>\lambda_1,
\]
with a remainder uniform along the parameter path. Let \(t_2\) denote the late zero. Then
\[
e^{-\lambda_1t_2}
=\frac{d_\infty}{a_1}\left[1+
O\left(d_\infty^{\lambda_2/\lambda_1-1}\right)\right],
\]
and hence
\[
\boxed{
t_2=\frac1{\lambda_1}\log\frac{a_1}{d_\infty}
+O\left(d_\infty^{\lambda_2/\lambda_1-1}\right).}
\tag{5.1}
\]
In particular, the second crossing escapes to infinity logarithmically as the static-tie surface \(d_\infty=0\) is approached from the side \(d_\infty>0\).

For the transverse right-wall path with all other benchmark parameters fixed,
\[
d_\infty(\kappa_R)
=\frac{4-\kappa_R}{24}+O((4-\kappa_R)^2),
\]
so
\[
t_2(\kappa_R)
=\frac1{\lambda_{1,0}}
\log\frac{24a_{1,0}}{4-\kappa_R}+o(1)
\quad(\kappa_R\uparrow4).
\]

## 6. What remains to be proved for the model

The abstract theorem is complete under its stated hypotheses. The substantive model theorem is therefore reduced to proving, on the desired parameter set:

1. \(G_L'(t)>0\) for all \(t>0\);
2. \(r(t)=1\) has at most two positive roots counted with multiplicity; a sufficient route is a single positive lobe of \(r\) with one nondegenerate maximum;
3. a uniform short-time sign \(\Delta(t)>0\);
4. a common late-time cutoff \(T\) with \(\Delta(T)<0\) and \(\Delta'(t)>0\) thereafter;
5. the spectral expansion and its remainder are uniform in the parameter set, so that (5.1) follows with controlled error.

The fixed \(\kappa=4\) theorem supplies the seed case. The six-dimensional qualitative continuation supplies local existence of a parameter neighborhood. The existing \(10^{-10}\) right-wall slice work supplies a computer-assisted route to one explicit slice. A general quantitative theorem should replace repeated parameter scans by analytic derivative bounds, implicit-function estimates, and a uniform spectral-tail inequality.

No numerical claim is added by this note. The \(10^{-10}\) slice remains subject to its separate native-output and provenance audit.
