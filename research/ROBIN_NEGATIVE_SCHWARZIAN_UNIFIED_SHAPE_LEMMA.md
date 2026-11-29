# Robin negative-Schwarzian shape lemma: unifying the one-crossing and spectral-edge tests

## 1. Purpose and status

For the continuous Lévy interpolation \(F_\theta(t)=\Pr(X_c+Z_\theta\le t)\), define
\[
h_\theta=\frac{F_\theta'}{F_\theta},\qquad
A_\theta=-h_\theta'.
\]
The conditional-age primitive is
\[
H_{\theta,t}(x)=\frac{F_\theta(x)}{F_\theta(t)}
\left\{[h_\theta(x)-h_\theta(t)]^2
+A_\theta(t)-A_\theta(x)\right\}.
\]
The previous route had two separate intermediate-time hypotheses:

1. \(H_{\theta,t}\) has exactly one sign change, from positive to negative;
2. \(R_{\rho_2,\theta}''(t)\ge0\), where \(R_{u,\theta}(t)=\mathbb E[e^{-uD_{\theta,t}}]\).

This note proves that a single differential shape condition implies both the one-crossing property and a unique-zero theorem for \(R_{u,\theta}''\). The shape condition itself is **not yet proved for the Robin interpolation family**. No global sign theorem is claimed.

## 2. The common shape functional

Assume \(A_\theta>0\) and \(A_\theta'<0\), and define
\[
\boxed{
\mathfrak S_\theta(t)
=3[A_\theta'(t)]^2-2A_\theta(t)A_\theta''(t).
}
\tag{2.1}
\]
It has the equivalent forms
\[
\boxed{
\mathfrak S_\theta>0
\iff
(A_\theta^{-1/2})''>0
\iff
S(h_\theta)<0,
}
\tag{2.2}
\]
where
\[
S(h)=\frac{h'''}{h'}-\frac32\left(\frac{h''}{h'}\right)^2
\]
is the Schwarzian derivative. Indeed,
\[
S(h_\theta)
=\frac{2A_\theta A_\theta''-3(A_\theta')^2}{2A_\theta^2}
=-\frac{\mathfrak S_\theta}{2A_\theta^2}.
\]

The condition \(A_\theta'<0\) can itself be propagated from the optical endpoint: if \(A_\theta'<0\) near zero and \(\mathfrak S_\theta>0\) throughout an interval, then \(A_\theta'\) cannot have a first zero there. At such a first zero one would have \(A_\theta''\ge0\), whereas (2.1) would give \(-2A_\theta A_\theta''>0\), a contradiction.

## 3. Consequence I: strict one-crossing of \(H_{\theta,t}\)

Put
\[
\Lambda_\theta=-\frac{A_\theta'}{A_\theta}
=\frac{h_\theta''}{A_\theta}>0.
\]
Then
\[
\Lambda_\theta'
=-\frac{A_\theta''}{A_\theta}+\Lambda_\theta^2.
\]
Condition (2.1) is equivalent to
\[
\boxed{
\Lambda_\theta'>-\frac12\Lambda_\theta^2.
}
\tag{3.1}
\]

Fix \(x<t\) and write \(\lambda_0=\Lambda_\theta(x)\). Since
\[
\left(\frac1{\Lambda_\theta}\right)'
=-\frac{\Lambda_\theta'}{\Lambda_\theta^2}<\frac12,
\]
we obtain, for \(s\in[x,t]\),
\[
\Lambda_\theta(s)>
\frac{\lambda_0}{1+\lambda_0(s-x)/2}.
\]
Integrating \(A_\theta'=-\Lambda_\theta A_\theta\) gives
\[
A_\theta(s)<
\frac{A_\theta(x)}
{[1+\lambda_0(s-x)/2]^2}.
\tag{3.2}
\]

Define
\[
I_\theta(x,t)
=2\int_x^t\Lambda_\theta(s)A_\theta(s)\,ds
-\lambda_0\int_x^tA_\theta(s)\,ds.
\]
Because \(\int_x^t\Lambda_\theta A_\theta=A_\theta(x)-A_\theta(t)\), comparison with the explicit majorant (3.2) yields
\[
\boxed{
I_\theta(x,t)>
\frac{2A_\theta(x)r}{(1+r)^2}>0,
\qquad
r=\frac{\lambda_0(t-x)}2.
}
\tag{3.3}
\]

Now define
\[
\Xi_{\theta,t}(x)
=\frac{[h_\theta(x)-h_\theta(t)]^2}
{A_\theta(x)-A_\theta(t)}.
\]
Its derivative is
\[
\Xi_{\theta,t}'(x)
=
\frac{h_\theta(x)-h_\theta(t)}
{[A_\theta(x)-A_\theta(t)]^2}
A_\theta(x)
\left[
\Lambda_\theta(x)\int_x^tA_\theta(s)\,ds
-2\int_x^t\Lambda_\theta(s)A_\theta(s)\,ds
\right].
\]
Thus (3.3) implies
\[
\boxed{\Xi_{\theta,t}'(x)<0.}
\tag{3.4}
\]
For the Robin optical endpoint,
\[
h_\theta(x)\sim\frac{\beta_\theta}{x^2},
\qquad
A_\theta(x)\sim\frac{2\beta_\theta}{x^3},
\qquad
\beta_\theta=\frac{d_\theta^2}{4}>0.
\]
Hence
\[
\Xi_{\theta,t}(0+)=+\infty,\qquad
\Xi_{\theta,t}(t-)=0.
\]
Since
\[
\operatorname{sgn}H_{\theta,t}(x)
=\operatorname{sgn}[\Xi_{\theta,t}(x)-1],
\]
we conclude:
\[
\boxed{
\mathfrak S_\theta>0
\quad\Longrightarrow\quad
H_{\theta,t}\text{ has exactly one positive-to-negative crossing.}
}
\tag{3.5}
\]

## 4. Consequence II: a unique zero of every exponential-age curvature

For \(u>0\), let
\[
R_{u,\theta}(t)
=\mathbb E[e^{-uD_{\theta,t}}],
\qquad
Q_{u,\theta}(t)=R_{u,\theta}''(t).
\]
The exact ODE is
\[
R'=h_\theta-(u+h_\theta)R,
\]
and at every zero of \(Q\),
\[
\boxed{
Q'(t)=
\frac{u[(u+h_\theta)h_\theta''-2A_\theta^2]}
{(u+h_\theta)^2+A_\theta}.
}
\tag{4.1}
\]

Introduce the scalar threshold function
\[
\boxed{
K_\theta(t)=
\frac{2A_\theta(t)^2}{h_\theta''(t)}-h_\theta(t)
=\frac{2A_\theta(t)}{\Lambda_\theta(t)}-h_\theta(t).
}
\tag{4.2}
\]
Differentiation gives
\[
\boxed{
K_\theta'(t)
=-A_\theta(t)
\left(1+\frac{2\Lambda_\theta'(t)}{\Lambda_\theta(t)^2}\right)<0
}
\tag{4.3}
\]
under (3.1). Also,
\[
(u+h_\theta)h_\theta''-2A_\theta^2
=h_\theta''(u-K_\theta).
\]
Thus every zero of \(Q_{u,\theta}\) is a downward crossing while \(K_\theta>u\), and an upward crossing while \(K_\theta<u\).

For every fixed \(u>0\), the late-time sign \(Q_{u,\theta}>0\) follows by splitting at the first decay rate \(\eta_2\). Write
\[
I_{u,\theta}(t)=e^{-ut}\int_0^t e^{ux}f_\theta(x)\,dx,
\qquad R_{u,\theta}=I_{u,\theta}/F_\theta.
\]
If \(0<u<\eta_2\), the integral converges to the positive exponential moment \(\mathbb E e^{u(X_c+Z_\theta)}\), so
\[
R_{u,\theta}''(t)\sim
u^2\mathbb E e^{u(X_c+Z_\theta)}e^{-ut}>0.
\]
If \(u=\eta_2\), the integral grows as \(B_\theta t\), giving
\[
R_{u,\theta}''(t)\sim
\eta_2^2B_\theta t e^{-\eta_2t}>0.
\]
If \(u>\eta_2\), the first pole dominates the convolution and
\[
R_{u,\theta}''(t)\sim
\frac{\eta_2^2B_\theta}{u-\eta_2}e^{-\eta_2t}>0.
\]
The \(F_\theta^{-1}\) correction is lower order in all three cases. Thus the positive late-time sign needed below holds for every fixed \(u>0\); the previously established uniform estimate for \(u\ge\rho_2\) is stronger on the Robin spectral support.

The Robin endpoint asymptotics give
\[
K_\theta(t)\sim\frac{\beta_\theta}{3t^2}
\longrightarrow+\infty
\qquad(t\downarrow0),
\]
whereas the first-pole tail gives
\[
K_\theta(t)\sim B_\theta e^{-\eta_2t}
\longrightarrow0
\qquad(t\to\infty).
\]
Therefore, for each \(u>0\), there is exactly one \(t_{\theta,u}\) satisfying
\[
K_\theta(t_{\theta,u})=u.
\]

For fixed \(u\), the optical conditional-age asymptotic is
\[
R_{u,\theta}(t)
=1-\frac{u}{\beta_\theta}t^2+O(t^3),
\]
so
\[
Q_{u,\theta}(t)
=-\frac{2u}{\beta_\theta}+O(t)<0
\]
near zero. The fixed-u first-pole/tail expansion gives \(Q_{u,\theta}(t)>0\) for sufficiently large \(t\).

There can be no zero of \(Q\) before \(t_{\theta,u}\), because every such zero would have negative derivative, contradicting the first-zero property from the initially negative sign. At \(t=t_{\theta,u}\), if \(Q=0\), then \(Q'=0\) and direct differentiation of the ODE gives
\[
\boxed{
Q''(t_{\theta,u})
=-\frac{u h_\theta''(t_{\theta,u})K_\theta'(t_{\theta,u})}
{(u+h_\theta(t_{\theta,u}))^2+A_\theta(t_{\theta,u})}>0.
}
\tag{4.4}
\]
This would force \(Q>0\) immediately to the left, a contradiction. Hence \(Q(t_{\theta,u})<0\). After \(t_{\theta,u}\), every zero is an upward crossing; since \(Q\) is eventually positive, it has exactly one zero.

We have proved the conditional theorem
\[
\boxed{
\mathfrak S_\theta>0
\quad\Longrightarrow\quad
R_{u,\theta}''(t)
\text{ changes sign exactly once, from negative to positive,}
}
\tag{4.5}
\]
for every \(u>0\).

## 5. Connection to the first spectral-edge test

The Robin spectral support begins at \(u=\rho_2\). If (3.5) holds and
\[
R_{\rho_2,\theta}''(t)\ge0,
\]
the exponential-moment comparison from the preceding note gives
\[
J_\theta''(t)\ge0
\]
for the entire infinite spectral integral. The new theorem shows that, under the same shape condition, the first-edge curvature itself has exactly one zero. Thus the first-edge test becomes valid after a unique interpolation-dependent threshold.

There is an important early-time sign:
\[
R_{\rho_2,\theta}''(t)<0
\quad\text{for sufficiently small }t.
\]
Consequently the first-edge test alone does not cover the optical region. The existing short-time Brascamp–Lieb certificate covers \(0<t\le10^{-4}\); the remaining interval before the first-edge zero still requires an aggregate spectral or direct Brascamp–Lieb comparison.

## 6. Endpoint verification of the shape condition

The same scalar condition is compatible with both endpoint regimes.

### Optical endpoint

With
\[
A_\theta(t)\sim2\beta_\theta t^{-3},
\]
we have
\[
A_\theta'(t)\sim-6\beta_\theta t^{-4},
\qquad
A_\theta''(t)\sim24\beta_\theta t^{-5}.
\]
Therefore
\[
\boxed{
\mathfrak S_\theta(t)
\sim\frac{12\beta_\theta^2}{t^8}>0.
}
\tag{6.1}
\]

### First-pole tail

With
\[
A_\theta(t)\sim\eta_2B_\theta e^{-\eta_2t},
\]
we obtain
\[
\boxed{
\mathfrak S_\theta(t)
\sim\eta_2^4B_\theta^2e^{-2\eta_2t}>0.
}
\tag{6.2}
\]

Thus the shape condition holds asymptotically at both ends. The unresolved task is its sign on the finite intermediate-time region, uniformly for \(\theta\in[0,1]\).

## 7. Literature boundary

The Brascamp–Lieb inequality already used in the short-time certificate is the appropriate variance tool:
- H. J. Brascamp and E. H. Lieb, “On extensions of the Brunn-Minkowski and Prékopa-Leindler theorems…,” *J. Funct. Anal.* **22** (1976), 366–389.
- E. A. Carlen, D. Cordero-Erausquin and E. H. Lieb, “Asymmetric Covariance Estimates of Brascamp-Lieb Type and Related Inequalities for Log-concave Measures,” DOI [10.1214/11-AIHP462](https://doi.org/10.1214/11-AIHP462).

The latter gives asymmetric covariance bounds, but no theorem was found that directly supplies the negative-Schwarzian condition (2.1) for this Robin reverse hazard. PF\(_2\) theory gives decreasing reversed hazard; it does not provide the higher-order shape inequality required here.

## 8. Exact remaining target

The two previous intermediate-time hypotheses have been reduced to one model-specific statement:
\[
\boxed{
3[A_\theta'(t)]^2-2A_\theta(t)A_\theta''(t)>0,
\qquad 0\le\theta\le1.
}
\tag{8.1}
\]
It is sufficient for both the one-crossing of \(H_{\theta,t}\) and the unique-zero structure of \(R_{u,\theta}''\).

The final global inequality \(\Delta(t)>0\) is not claimed. The first-edge criterion applies only after the unique first-edge zero; the interval from the end of the existing short-time certificate to that zero remains open.

No numerical scan, new spectral-root computation, or interval certificate was performed in this step.


## 9. Score-coordinate form

The common score-coordinate identities are now recorded in
`ROBIN_SCORE_COORDINATE_NEGATIVE_SCHWARZIAN_AND_EDGE_TEST.md`:
\[
\frac{\mathfrak S_\theta}{h_\theta^2}
=
3\left(q_\theta'+\frac{2h_\theta r_\theta}{3}\right)^2
+r_\theta^2\left(q_\theta^2-\frac43h_\theta^2\right)
+2r_\theta q_\theta'',
\qquad r_\theta=h_\theta-q_\theta.
\]
This gives a sharper pointwise sufficient test than replacing the square term by zero. The companion first-edge crossing numerator is expressed in the same variables there. The intermediate-time sign of these score expressions remains open.
