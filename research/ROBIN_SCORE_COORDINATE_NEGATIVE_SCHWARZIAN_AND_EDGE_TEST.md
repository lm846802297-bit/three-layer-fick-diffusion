# Robin score coordinates for the negative-Schwarzian and first-edge criteria

## 1. Purpose

The two useful shape conditions already obtained are

\[
\mathfrak S_\theta
=3(A_\theta')^2-2A_\theta A_\theta''>0
\]
and, at a zero of \(Q_{u,\theta}=R_{u,\theta}''\),
\[
(u+h_\theta)h_\theta''-2A_\theta^2>0.
\]

This note rewrites both conditions in the same density-score coordinates. It does not assume either condition and does not claim their global positivity.

Put
\[
q_\theta=(\log f_\theta)',\qquad
r_\theta=h_\theta-q_\theta.
\]
Since
\[
h_\theta' = h_\theta(q_\theta-h_\theta),
\]
we have
\[
A_\theta=-h_\theta'=h_\theta r_\theta.
\]

## 2. Exact score-coordinate formula for the Schwarzian shape functional

Differentiating \(h'=-hr\), and using \(r'= -hr-q'\), gives
\[
A'=-h(r^2+hr+q'),
\]
\[
A''=h\{r(r^2+hr+q')+3hr^2+h^2r+(2r+h)q'-q''\}.
\]
Substitution into \(3(A')^2-2AA''\), followed by cancellation, yields
\[
\boxed{
\frac{\mathfrak S_\theta}{h_\theta^2}
=
r_\theta^2q_\theta^2
+4h_\theta r_\theta q_\theta'
+3(q_\theta')^2
+2r_\theta q_\theta''.
}
\tag{2.1}
\]
Completing the square gives the more useful form
\[
\boxed{
\frac{\mathfrak S_\theta}{h_\theta^2}
=
3\left(q_\theta'
+\frac{2h_\theta r_\theta}{3}\right)^2
+r_\theta^2\left(q_\theta^2-\frac43h_\theta^2\right)
+2r_\theta q_\theta''.
}
\tag{2.2}
\]

This is an exact identity, not an asymptotic expansion.

### 2.1 Pointwise sufficient conditions

Equation (2.2) immediately gives:

- If \(q_\theta''\ge0\) and \(q_\theta^2\ge\frac43h_\theta^2\), then \(\mathfrak S_\theta>0\).
- In the complementary region \(q_\theta^2<\frac43h_\theta^2\), it is sufficient that
  \[
  q_\theta''>
  \frac{r_\theta}{2}
  \left(\frac43h_\theta^2-q_\theta^2\right)
  -\frac{3}{2r_\theta}
  \left(q_\theta'+\frac{2h_\theta r_\theta}{3}\right)^2.
  \tag{2.3}
  \]
- A simpler, stronger condition in that region is
  \[
  q_\theta''\ge
  \frac{r_\theta}{2}
  \left(\frac43h_\theta^2-q_\theta^2\right).
  \tag{2.4}
  \]

Thus the negative-Schwarzian condition can be checked through the score curvature \(q_\theta''\), the score magnitude \(q_\theta^2\), and the reverse-hazard scale \(h_\theta\). The square term in (2.2) should be retained whenever possible; discarding it leads to the unnecessarily strong condition (2.4).

## 3. Exact score-coordinate formula for the first-edge crossing derivative

Recall
\[
\psi_\theta=\frac{f_\theta'}{F_\theta}=h_\theta q_\theta,
\qquad
A_\theta=h_\theta(h_\theta-q_\theta)=h_\theta r_\theta.
\]
The zero-crossing numerator from the first-edge ODE is
\[
N_{u,\theta}
=(u+h_\theta)h_\theta''-2A_\theta^2.
\]
Using \(h_\theta''=h_\theta(q_\theta'+r_\theta^2+h_\theta r_\theta)\) gives
\[
\boxed{
N_{u,\theta}
=h_\theta\left[
(u+h_\theta)q_\theta'
+(u-2h_\theta)r_\theta^2
+h_\theta(u+h_\theta)r_\theta
\right].
}
\tag{3.1}
\]
Using \(r_\theta'=-h_\theta r_\theta-q_\theta'\), this simplifies to
\[
\boxed{
N_{u,\theta}
=h_\theta\left[
-(u+h_\theta)r_\theta'
+(u-2h_\theta)r_\theta^2
\right].
}
\tag{3.2}
\]

For \(u=\rho_2\), if
\[
0<h_\theta<\rho_2,\qquad -\rho_2<q_\theta<0,
\]
then
\[
2h_\theta\rho_2+(h_\theta-\rho_2)q_\theta
=
2h_\theta\rho_2+(\rho_2-h_\theta)|q_\theta|>0.
\]
Hence the first-edge zero is an upward crossing whenever
\[
\boxed{
q_\theta'
>
-\frac{r_\theta[2h_\theta\rho_2+
(h_\theta-\rho_2)q_\theta]}
{\rho_2+h_\theta}.
}
\tag{3.3}
\]
This is the score-coordinate version of the previous \(\psi_\theta'\) compensation condition.

## 4. The two shape tests in one coordinate system

The negative-Schwarzian test and the first-edge test are now the following two scalar inequalities:
\[
\boxed{
\mathcal R_\theta
:=
3\left(q_\theta'
+\frac{2h_\theta r_\theta}{3}\right)^2
+r_\theta^2\left(q_\theta^2-\frac43h_\theta^2\right)
+2r_\theta q_\theta''>0,
}
\tag{4.1}
\]
\[
\boxed{
\mathcal C_{u,\theta}
:=
(u+h_\theta)q_\theta'
+r_\theta[2h_\theta u+(h_\theta-u)q_\theta]>0.
}
\tag{4.2}
\]
They have distinct roles:

- \(\mathcal R_\theta>0\) implies the one-crossing property of \(H_{\theta,t}\) and the unique negative-to-positive zero of every \(R_{u,\theta}''\).
- \(\mathcal C_{\rho_2,\theta}>0\) makes each zero of the first-edge curvature an upward crossing.

The common variables \(h_\theta,q_\theta,q_\theta',q_\theta''\) make it possible to seek a joint score estimate rather than two unrelated global convexity assumptions.

In particular, if \(h_\theta<u\) and \(r_\theta'<0\), then (4.2) is strictly positive. If \(h_\theta\ge u\), the exact compensation condition is
\[
-r_\theta'>
\frac{h_\theta-u}{u+h_\theta}r_\theta^2.
]


## 5. Endpoint checks in these coordinates

At the optical endpoint,
\[
h_\theta(t)\sim\frac{\beta_\theta}{t^2},\qquad
A_\theta(t)\sim\frac{2\beta_\theta}{t^3},
\]
so
\[
\mathfrak S_\theta(t)
\sim\frac{12\beta_\theta^2}{t^8}>0.
\]
The score-coordinate terms in (2.2) have cancellations at their leading orders; the positive coefficient is most safely obtained from the \(A_\theta\)-asymptotic rather than by truncating \(q_\theta\) one order too early.

At the first-pole endpoint,
\[
h_\theta(t)\sim B_\theta e^{-\eta_2t},\qquad
A_\theta(t)\sim\eta_2B_\theta e^{-\eta_2t},
\]
and
\[
\mathfrak S_\theta(t)
\sim\eta_2^4B_\theta^2e^{-2\eta_2t}>0.
\]
Thus the score-coordinate criterion has the correct sign at both endpoints. The finite intermediate interval remains the only unresolved part.

## 6. Literature boundary and proof target

The literature search revisited reversed-hazard ordering, PF\(_2\)/variation-diminishing convolution, and asymmetric Brascamp–Lieb covariance estimates. These tools control first- and second-order ordering or covariance, but do not directly imply (4.1) for the Robin interpolation family. We therefore retain (4.1) as a model-specific inequality.

The next analytic target is to prove (4.1) using the score structure of the Robin spectral product, preferably by:

1. using the already identified one-turning-point shape of \(q_X'\) and the positivity of \(q_X''\) before that turning point;
2. retaining the square term in (2.2), rather than bounding \(q_X'\) by its absolute value;
3. transferring the resulting estimate to \(q_\theta\) through the conditional score identities only where the covariance term has a controlled sign.

For the first-edge route, the companion target is the corrected residual (4.2) at \(u=\rho_2\). In particular, \(h_\theta<\rho_2/2\) together with \(r_\theta'<0\) is a simple sufficient condition.

No numerical scan, spectrum recomputation, or interval certificate is claimed in this note.


## 7. Conditional-cumulant transport of the density score

There are two natural conditional laws for the convolution \(X_\theta=X_c+Z_\theta\). For \(0<\theta\le1\), define
\[
\pi^0_{t,\theta}(du)
=\frac{f_X(u)f_{Z_\theta}(t-u)}{f_\theta(t)}\,du,
\qquad
\pi^-_{t,\theta}(du)
=\frac{F_X(u)f_{Z_\theta}(t-u)}{F_\theta(t)}\,du.
\]
The optical endpoint suppression makes the boundary terms vanish. With \(q_X=(\log f_X)'\), differentiation in the delay coordinate \(z=t-u\) gives the exact score identities
\[
\boxed{
q_\theta(t)=\mathbb E_{\pi^0_{t,\theta}}[q_X(U)].
}
\tag{7.1}
\]
For any smooth \(\varphi\),
\[
\frac{d}{dt}\mathbb E_{\pi^0_{t,\theta}}[\varphi(U)]
=
\mathbb E_{\pi^0_{t,\theta}}[\varphi'(U)]
+\operatorname{Cov}_{\pi^0_{t,\theta}}(\varphi(U),q_X(U)).
\tag{7.2}
\]
Applying (7.2) successively to \(q_X\) and \(q_X'\) yields
\[
\boxed{
q_\theta'
=
\mathbb E_{\pi^0}[q_X']
+\operatorname{Var}_{\pi^0}(q_X),
}
\tag{7.3}
\]
\[
\boxed{
q_\theta''
=
\mathbb E_{\pi^0}[q_X'']
+3\operatorname{Cov}_{\pi^0}(q_X,q_X')
+\kappa_{3,\pi^0}(q_X),
}
\tag{7.4}
\]
where \(\kappa_{3,\pi^0}\) is the third centered cumulant of \(q_X(U)\).

The reverse-hazard side is transported by the truncated law:
\[
\boxed{
h_\theta=\mathbb E_{\pi^-}[h_X(U)],
\qquad
A_\theta
=\mathbb E_{\pi^-}[A_X(U)]
-\operatorname{Var}_{\pi^-}(h_X(U)).
}
\tag{7.5}
\]
The second identity follows by differentiating the first and using the conditional score \(h_X-h_\theta\).

Equations (7.3)–(7.5) give an exact representation of every variable in the score residual (4.1) through conditional moments of the original \(X_c\) score and reverse hazard. In particular, the interpolation changes \(q_X'\) by a positive variance term, while the third derivative contains a covariance and a third-cumulant correction. This identifies the precise terms that must be controlled to transfer the negative-Schwarzian condition from \(X_c\) to \(X_c+Z_\theta\).

At \(\theta=0\), both conditional laws collapse to \(U=t\), and (7.1)–(7.5) reduce to the corresponding \(X_c\) identities.
