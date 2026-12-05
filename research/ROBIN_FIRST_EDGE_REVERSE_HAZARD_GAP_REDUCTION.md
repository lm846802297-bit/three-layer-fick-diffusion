# Robin first-edge criterion: reverse-hazard-gap reduction

## 1. Exact reduction

For the interpolation family \(f_\theta\), write
\[
h_\theta=\frac{f_\theta}{F_\theta},\qquad
q_\theta=(\log f_\theta)',\qquad
r_\theta=h_\theta-q_\theta.
\]
Then
\[
h_\theta'=-h_\theta r_\theta,\qquad
A_\theta=h_\theta r_\theta.
\]
At a zero of \(Q_{u,\theta}=R_{u,\theta}''\), the exact crossing numerator is
\[
N_{u,\theta}
=(u+h_\theta)h_\theta''-2A_\theta^2.
\]
The score-coordinate expression already established is
\[
\frac{N_{u,\theta}}{h_\theta}
=(u+h_\theta)q_\theta'
+r_\theta\{2h_\theta u+(h_\theta-u)q_\theta\}.
\]
Since
\[
r_\theta'=h_\theta'-q_\theta'
=-h_\theta r_\theta-q_\theta',
\]
substitution and collection of terms give the exact identity
\[
\boxed{
N_{u,\theta}
=h_\theta\left[
(u-h_\theta)r_\theta^2
-(u+h_\theta)r_\theta'
\right].
}
\tag{1.1}
\]
Equivalently,
\[
\boxed{
\frac{N_{u,\theta}}{h_\theta}
=(u+h_\theta)(\log h_\theta)''
+(u-h_\theta)\bigl((\log h_\theta)'\bigr)^2.
}
\tag{1.2}
\]
This is an algebraic identity for every \(u>0\), \(t>0\), and interpolation parameter for which the densities are defined.

## 2. Consequence at the first spectral edge

Set \(u=\rho_2\). On any region where
\[
h_\theta(t)<\rho_2,\qquad r_\theta'(t)<0,
\]
both terms in (1.1) are strictly positive. Hence every zero of \(Q_{\rho_2,\theta}\) in that region is a strict upward crossing.

This reduces the previous compensation inequality to two scalar shape questions:
\[
h_\theta<\rho_2,\qquad
(\log h_\theta)''>0.
\]
The region \(h_\theta\ge\rho_2\) remains separate. There the squared-gap term in (1.1) is nonpositive, and one needs the quantitative inequality
\[
\boxed{
-r_\theta'(t)>
\frac{h_\theta(t)-\rho_2}{h_\theta(t)+\rho_2}
r_\theta(t)^2.
}
\tag{2.1}
\]
The proof strategy should therefore be split at the level set \(h_\theta=\rho_2\), rather than trying to prove \(N_{\rho_2,\theta}>0\) everywhere.

## 3. Exact conditional representation of the interpolation gap

Let
\[
\pi^-_{t,\theta}(du)
=\frac{F_X(u)f_{Z_\theta}(t-u)}{F_\theta(t)}\,du,
\]
and
\[
\pi^0_{t,\theta}(du)
=\frac{f_X(u)f_{Z_\theta}(t-u)}{f_\theta(t)}\,du.
\]
Because \(f_X=h_XF_X\) and
\[
\int h_X(u)\,\pi^-_{t,\theta}(du)=h_\theta(t),
\]
the two laws satisfy the exact size-bias relation
\[
\boxed{
\pi^0_{t,\theta}(du)
=\frac{h_X(u)}{h_\theta(t)}\,\pi^-_{t,\theta}(du).
}
\tag{3.1}
\]
Also
\[
q_\theta(t)=\mathbb E_{\pi^0}[q_X(U)],
\qquad
h_\theta(t)=\mathbb E_{\pi^-}[h_X(U)].
\]
Since \(q_X=h_X-r_X\), size bias gives
\[
\mathbb E_{\pi^0}[h_X]
=\frac{\mathbb E_{\pi^-}[h_X^2]}{h_\theta}
=h_\theta+\frac{\operatorname{Var}_{\pi^-}(h_X)}{h_\theta}.
\]
Therefore
\[
\boxed{
r_\theta(t)
=\mathbb E_{\pi^0_{t,\theta}}[r_X(U)]
-\frac{\operatorname{Var}_{\pi^-_{t,\theta}}(h_X(U))}
{h_\theta(t)}.
}
\tag{3.2}
\]

Differentiating the conditional expectation identities gives
\[
h_\theta'
=-\mathbb E_{\pi^-}[A_X]
+\operatorname{Var}_{\pi^-}(h_X),
\]
\[
q_\theta'
=\mathbb E_{\pi^0}[q_X']
+\operatorname{Var}_{\pi^0}(q_X).
\]
Hence
\[
r_\theta'
=-\mathbb E_{\pi^-}[A_X]
+\operatorname{Var}_{\pi^-}(h_X)
-\mathbb E_{\pi^0}[q_X']
-\operatorname{Var}_{\pi^0}(q_X).
\]
Using \(q_X'=-A_X-r_X'\) and (3.1), we obtain the refined exact identity
\[
\boxed{
r_\theta'
=\mathbb E_{\pi^0}[r_X']
+\frac{\operatorname{Cov}_{\pi^-}(h_X,A_X)}{h_\theta}
+\operatorname{Var}_{\pi^-}(h_X)
-\operatorname{Var}_{\pi^0}(q_X).
}
\tag{3.3}
\]
For the fixed benchmark, if \(h_X''\ge0\) is completed, then \(A_X'=-h_X''\le0\). Since \(h_X\) is decreasing, both \(h_X\) and \(A_X\) are decreasing, so
\[
\operatorname{Cov}_{\pi^-}(h_X,A_X)\ge0.
\]
The first two correction terms in (3.3) are therefore nonnegative; the final variance has the opposite sign. A sufficient condition for \(r_\theta'<0\) is
\[
\boxed{
\operatorname{Var}_{\pi^0}(q_X)
>
\mathbb E_{\pi^0}[r_X']
+\frac{\operatorname{Cov}_{\pi^-}(h_X,A_X)}{h_\theta}
+\operatorname{Var}_{\pi^-}(h_X).
}
\tag{3.4}
\]
This is a quantitative target, not an established inequality.

Equations (3.2)--(3.4) show why \(r_X'<0\) alone cannot simply be transferred to \(r_\theta'<0\): the two conditional laws differ by the size-bias factor \(h_X\), and the variance corrections have competing signs.

## 4. Relation to the established score-shape result

For the fixed \(\kappa=4\) benchmark, the archived \(Q_2\) certificate proves
\[
q_X'(t)>0,\qquad t\ge0.0231,
\]
and the score value at the bridge endpoint is strictly negative. The middle \(Q_3\) interval certificate proves
\[
q_X''(t)>0,\qquad 0.0015\le t\le0.0231.
\]
The short-time transfer-matrix derivation proposes \(q_X''>0\) on \(0<t\le0.0015\), but the third-derivative reflected-tail constants have not yet been checked by a separate outward-rounded checker. Thus the full score-shape theorem should retain that short-time verification as a distinct proof obligation.

Even after \(h_X''\ge0\) is established, the interpolation identities (3.2)--(3.4) require a separate estimate to infer the sign of \(r_\theta'\).

## 5. Fixed next proof targets

The first-edge route should now be pursued in two regions:

1. **Below the edge level:** prove that any zero of \(Q_{\rho_2,\theta}\) satisfies \(h_\theta<\rho_2\), and certify \(r_\theta'<0\) there. Then (1.1) gives an upward crossing.
2. **Above the edge level:** establish the no-crossing statement \(Q_{\rho_2,\theta}<0\) while \(h_\theta\ge\rho_2\), or prove the explicit compensation bound (2.1) at any possible zero.

For the interpolation estimate, start from the size-bias identities (3.1)--(3.4). Preserve the two conditional measures separately; replacing them by one common expectation would discard the variance correction and is not valid.

No numerical scan, spectrum recomputation, or unverified all-\(\theta\) sign claim is made in this note.


### 1.1 Direct verification of the factor two

Differentiating
\[
R'=h-(u+h)R
\]
once gives
\[
R''=h'(1-R)-(u+h)R'.
\]
Differentiating this expression carefully gives
\[
\boxed{
R'''=h''(1-R)-2h'R'-(u+h)R''.
}
\]
At a zero of \(R''\), put \(D=(u+h)^2+A\). Solving \(R''=0\) together with the first-order ODE yields
\[
1-R=\frac{u(u+h)}{D},\qquad
R'=-\frac{uA}{D}.
\]
Since \(h'=-A\), substitution gives
\[
R'''=
\frac{u[(u+h)h''-2A^2]}{D}.
\]
The coefficient is therefore exactly two. In the earlier temporary factor-three calculation, the term from differentiating \(-(u+h)R'\) was counted twice in addition to the derivative of \(h'(1-R)\); the corrected expression above keeps the product rule terms exactly once.
