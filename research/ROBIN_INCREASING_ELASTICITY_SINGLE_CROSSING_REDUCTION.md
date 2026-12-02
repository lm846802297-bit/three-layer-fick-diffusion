# Increasing elasticity criterion for the Robin conditional-age one-crossing problem

## 1. Setup and exact target

For the Lévy interpolation \(F_\theta(t)=\Pr(X_c+Z_\theta\le t)\), set
\[
h_\theta(t)=\frac{f_\theta(t)}{F_\theta(t)},\qquad
A_\theta(t)=-h_\theta'(t),\qquad
\Lambda_\theta(t)=-\frac{A_\theta'(t)}{A_\theta(t)}.
\]
The conditional-age primitive is
\[
H_{\theta,t}(x)=\frac{F_\theta(x)}{F_\theta(t)}
\left\{[h_\theta(x)-h_\theta(t)]^2+A_\theta(t)-A_\theta(x)\right\}.
\]
When \(A_\theta\) is strictly decreasing, its sign is the sign of
\[
\Xi_{\theta,t}(x)-1,\qquad
\Xi_{\theta,t}(x)=
\frac{[h_\theta(x)-h_\theta(t)]^2}{A_\theta(x)-A_\theta(t)}.
\]
The exact derivative identity is
\[
\Xi_{\theta,t}'(x)
=
\frac{h_\theta(x)-h_\theta(t)}
{[A_\theta(x)-A_\theta(t)]^2}
\left\{
[h_\theta(x)-h_\theta(t)]h_\theta''(x)
-2A_\theta(x)[A_\theta(x)-A_\theta(t)]
\right\}.
\]
Thus \(\Xi'<0\) follows from
\[
2\int_x^t\Lambda_\theta(s)A_\theta(s)\,ds
>
\Lambda_\theta(x)\int_x^tA_\theta(s)\,ds.
\tag{1.1}
\]
This is the exact one-crossing target.

## 2. A scale-adapted sufficient condition

Define the logarithmic decay elasticity
\[
\boxed{
e_\theta(t)=t\Lambda_\theta(t)
=-t\frac{A_\theta'(t)}{A_\theta(t)}.
}
\tag{2.1}
\]
It is the local power-law exponent of \(A_\theta\) under a change of time scale.

**Lemma (increasing-elasticity criterion).** Suppose \(A_\theta>0\) and
\[
e_\theta'(t)\ge0,\qquad e_\theta(0+)\ge2.
\tag{2.2}
\]
Then (1.1) holds strictly for every \(0<x<t\).

### Proof

Fix \(x<t\), and put \(p=e_\theta(x)\ge2\), \(y=x/t\in(0,1)\). Since \(e_\theta\) is nondecreasing,
\[
\Lambda_\theta(s)=\frac{e_\theta(s)}s\ge\frac ps,
\qquad s\ge x.
\]
Integrating \(-(\log A_\theta)'=\Lambda_\theta\) gives
\[
\boxed{
A_\theta(s)\le A_\theta(x)\left(\frac xs\right)^p,
\qquad x\le s\le t.
}
\tag{2.3}
\]
Consequently,
\[
\frac{A_\theta(t)}{A_\theta(x)}\le y^p,
\qquad
\frac1{A_\theta(x)}\int_x^t A_\theta(s)\,ds
\le\frac{x}{p-1}(1-y^{p-1}).
\]
Since \(\Lambda_\theta(x)=p/x\), the normalized margin in (1.1) is bounded below by
\[
\begin{aligned}
&2\left(1-\frac{A_\theta(t)}{A_\theta(x)}\right)
-\frac{\Lambda_\theta(x)}{A_\theta(x)}
 \int_x^t A_\theta(s)\,ds\\
&\quad\ge
2(1-y^p)-\frac{p}{p-1}(1-y^{p-1})\\
&\quad=
\frac{p-2+py^{p-1}-2(p-1)y^p}{p-1}.
\end{aligned}
\tag{2.4}
\]
Let
\[
g_p(y)=p-2+py^{p-1}-2(p-1)y^p.
\]
Then
\[
g_p'(y)=p(p-1)y^{p-2}(1-2y).
\]
Thus \(g_p\) increases on \((0,1/2)\), decreases on \((1/2,1)\), and satisfies \(g_p(0)=p-2\ge0\), \(g_p(1)=0\). It is strictly positive for \(0<y<1\), including the case \(p=2\), where \(g_2(y)=2y(1-y)\). Hence (1.1) is strict. \(\square\)

## 3. Application to the Robin optical and spectral endpoints

The established optical asymptotics give
\[
h_\theta(t)\sim\frac{\beta_\theta}{t^2},
\qquad
A_\theta(t)\sim\frac{2\beta_\theta}{t^3},
\qquad \beta_\theta>0.
\]
Therefore
\[
\boxed{e_\theta(0+)=3.}
\tag{3.1}
\]
The first-pole asymptotics give
\[
A_\theta(t)\sim\eta_2B_\theta e^{-\eta_2t},
\]
and hence
\[
\boxed{e_\theta(t)\sim\eta_2t\longrightarrow\infty.}
\tag{3.2}
\]
Both endpoints are consistent with the increasing-elasticity criterion. In particular, if
\[
\boxed{e_\theta'(t)\ge0
\quad\text{for all }\theta\in[0,1],\ t>0,}
\tag{3.3}
\]
then \(e_\theta(t)\ge3\), \(A_\theta'(t)<0\), and the conditional-age primitive \(H_{\theta,t}\) has exactly one positive-to-negative crossing.

This is a sufficient criterion, not yet a proved property of the full Robin interpolation family.

## 4. Exact scalar form of the remaining model-specific inequality

Differentiating (2.1),
\[
e_\theta'(t)
=
\frac{t(A_\theta')^2-tA_\theta A_\theta''-A_\theta A_\theta'}
{A_\theta^2}.
\]
Thus the entire remaining shape problem is reduced to the sign of
\[
\boxed{
\mathcal K_\theta(t)
=t(A_\theta')^2-tA_\theta A_\theta''-A_\theta A_\theta'.
}
\tag{4.1}
\]
Equivalently, because \(A_\theta=-h_\theta'\),
\[
\boxed{
\mathcal K_\theta(t)
=t(h_\theta'')^2
-t h_\theta'h_\theta'''
-h_\theta'h_\theta''.
}
\tag{4.2}
\]
The exact acceptance target is
\[
\mathcal K_\theta(t)>0
\quad\text{for all }\theta\in[0,1],\ t>0.
\tag{4.3}
\]
Only \(h_\theta\) through its third time derivative is required. This can be evaluated from the existing Robin transfer representation and its derivatives; no new spectral-root calculation is needed.

For comparison, the negative-Schwarzian functional satisfies
\[
\mathfrak S_\theta
=3(A_\theta')^2-2A_\theta A_\theta''
=A_\theta^2(\Lambda_\theta^2+2\Lambda_\theta').
\]
The increasing-elasticity criterion is a scale-adapted sufficient condition that directly proves (1.1) through the power envelope (2.3).

### 4.1 Direct density/CDF formula for the interval certificate

The scalar \(\mathcal K_\theta\) can be evaluated without differentiating \(A_\theta\) numerically. Write \(f=f_\theta\), \(F=F_\theta\), and \(h=f/F\). Then
\[
h'=\frac{f'}F-\frac{f^2}{F^2},
\]
\[
h''=\frac{f''}F-\frac{3ff'}{F^2}+\frac{2f^3}{F^3},
\]
\[
h'''=\frac{f'''}F-\frac{4ff''+3(f')^2}{F^2}
+\frac{12f^2f'}{F^3}-\frac{6f^4}{F^4}.
\]
Consequently,
\[
\boxed{\mathcal K_\theta=t(h'')^2-t h'h'''-h'h''.}
\]
The existing transfer-matrix density jets provide \(f,f',f'',f'''\); the existing CDF contour moments provide \(F\). Thus a direct outward-Arb implementation can reuse the archived spectra, transfer factors, and endpoint expansions. It requires no new spectral-root isolation.

### 4.2 Endpoint signs for the elasticity derivative

The optical expansion can be differentiated to the order needed here. If
\[
F_\theta(t)=C_\theta t^{-1/2}e^{-\beta_\theta/t}
\left(1+c_\theta t+O(t^2)\right),
\]
with the corresponding differentiated remainder bounds, then
\[
h_\theta(t)=\frac{\beta_\theta}{t^2}-\frac1{2t}+c_\theta+O(t),
\]
and
\[
A_\theta(t)=\frac{2\beta_\theta}{t^3}-\frac1{2t^2}+O(1).
\]
It follows that
\[
\log A_\theta(t)
=\log(2\beta_\theta)-3\log t-\frac{t}{4\beta_\theta}+O(t^2),
\]
so
\[
\boxed{
e_\theta(t)=3+\frac{t}{4\beta_\theta}+O(t^2),
\qquad
e_\theta'(t)=\frac1{4\beta_\theta}+O(t).
}
\tag{4.4}
\]
Thus the optical endpoint has a strictly positive elasticity derivative, uniformly in \(\theta\) once the reflection remainder is enclosed.

At the first-pole endpoint,
\[
A_\theta(t)=\eta_2B_\theta e^{-\eta_2t}
\left(1+O(e^{-\delta t})\right),
\]
with differentiated uniform remainders, and hence
\[
e_\theta(t)=\eta_2t+O(te^{-\delta t}),
\qquad
\boxed{e_\theta'(t)=\eta_2+O(te^{-\delta t})>0}
\tag{4.5}
\]
for sufficiently large \(t\).

Therefore the only unresolved part of (4.3) is a finite intermediate-time region. The exact endpoints and their leading positive margins are already determined analytically; the finite region can reuse the existing transfer-matrix and spectral-tail data.

### 4.3 Exact leading-optical calculation and perturbation identity

The leading optical CDF profile is
\[
F_{\theta,0}(t)=C_\theta t^{-1/2}e^{-\beta_\theta/t},
\qquad
\beta_\theta=\frac{(d_X+\theta\delta_\ell)^2}{4}.
\]
Its reverse hazard is
\[
h_{\theta,0}(t)=(\log F_{\theta,0})'
=\frac{\beta_\theta}{t^2}-\frac1{2t}.
\]
Writing \(A_{\theta,0}=-h_{\theta,0}'\), direct exact algebra gives
\[
A_{\theta,0}(t)=\frac{4\beta_\theta-t}{2t^3},
\]
\[
e_{\theta,0}(t)
=-t\frac{A_{\theta,0}'(t)}{A_{\theta,0}(t)}
=\frac{2(6\beta_\theta-t)}{4\beta_\theta-t},
\]
and
\[
\boxed{
e_{\theta,0}'(t)=\frac{4\beta_\theta}{(4\beta_\theta-t)^2}>0,
\qquad
\mathcal K_{\theta,0}(t)
=A_{\theta,0}(t)^2e_{\theta,0}'(t)
=\frac{\beta_\theta}{t^6}>0.
}
\tag{4.6}
\]
In particular \(e_{\theta,0}(0+)=3\) and its first correction is
\[
e_{\theta,0}(t)=3+\frac{t}{4\beta_\theta}+O(t^2).
\]
This is an exact calculation for the leading optical profile, uniform in the interpolation parameter through the explicit \(\beta_\theta\).

For the full CDF write
\[
F_\theta(t)=F_{\theta,0}(t)e^{\ell_\theta(t)}.
\]
Then
\[
h_\theta=h_{\theta,0}+\ell_\theta',
\quad
h_\theta'=h_{\theta,0}'+\ell_\theta'',
\quad
h_\theta''=h_{\theta,0}''+\ell_\theta''',
\quad
h_\theta'''=h_{\theta,0}'''+\ell_\theta''''.
\]
Consequently the exact perturbation identity is
\[
\boxed{\begin{aligned}
\mathcal K_\theta-\mathcal K_{\theta,0}
={}&2t h_{\theta,0}''\ell_\theta'''
+t(\ell_\theta''')^2
-t h_{\theta,0}'\ell_\theta''''
-t\ell_\theta''h_{\theta,0}'''\\
&-t\ell_\theta''\ell_\theta''''
-h_{\theta,0}'\ell_\theta'''
-\ell_\theta''h_{\theta,0}''
-\ell_\theta''\ell_\theta'''.
\end{aligned}}
\tag{4.7}
\]
Thus a sufficient optical certificate is
\[
\boxed{
|\mathcal K_\theta-\beta_\theta t^{-6}|
<\beta_\theta t^{-6}
}
\tag{4.8}
\]
on the chosen short-time interval, uniformly in \(\theta\).

The existing certify_interpolation.py supplies the shared transfer factors and the CDF normalization is fixed explicitly by cdf_factor in certify_first_edge_continuation.py. A separate certify_elasticity_fourth_moment.py now implements the five CDF moments \(J_0,\ldots,J_4\) with power-zero Gaussian weight on the compact saddle band \(0.65\le u\le4\). Its exact Gaussian terms and \(1.3\times10^{-10}\) quadrature budget have passed independent Fraction/Decimal checks; the Arb parameter-box calculation has not yet been run. The optical tail \(u>4\) still needs its own differentiated reflection/transfer remainder bound. Therefore full Robin positivity of \(\mathcal K_\theta\) remains open.

## 5. Consequence for the spectral proof

Once (4.3) is established, \(H_{\theta,t}\) has one positive-to-negative crossing. The existing first-edge theorem gives
\[
R_{\rho_2,\theta}''(t)\ge0
\quad\text{for }t\ge t_{\rm e}(\theta),
\]
with
\[
t_{\rm e}(1)\in(0.017690,0.017692).
\]
The one-crossing moment comparison then yields
\[
J_\theta''(t)\ge0
\quad\text{for }t\ge t_{\rm e}(\theta),
\]
controlling the complete continuous Robin spectral integral, not only its first edge.

The interval \(z_*<t<0.017692\) remains a separate finite-time task for the final \(\Delta(t)>0\) theorem.

## 6. Literature boundary

Related shape theory includes:

- Á. Baricz, “Geometrically concave univariate distributions,” *Journal of Mathematical Analysis and Applications* (2009), DOI [10.1016/j.jmaa.2009.08.029](https://doi.org/10.1016/j.jmaa.2009.08.029).
- Á. Baricz, “Mills' ratio: Reciprocal convexity and functional inequalities” (2010), arXiv:1010.3267. It gives sufficient conditions for reciprocal convexity/concavity of Mills ratios for continuous distributions on the positive half-line.
- Á. Baricz, “Mills' ratio: Monotonicity patterns and functional inequalities,” *Journal of Mathematical Analysis and Applications* (2008), DOI [10.1016/j.jmaa.2007.09.063](https://doi.org/10.1016/j.jmaa.2007.09.063).

These works motivate geometric-concavity and reciprocal-ratio techniques. They do not establish the model-specific inequality (4.3) for the Robin reverse hazard. The new task is precisely to prove this inequality from the Robin transfer/spectral structure.

## 7. Fixed next-stage acceptance

The next stage closes only when:

1. The optical endpoint expansion gives a rigorous positive lower bound or a sign proof for \(\mathcal K_\theta\) near \(t=0\), uniformly in \(\theta\).
2. The existing spectral-tail expansion gives a rigorous positive sign for \(\mathcal K_\theta\) for sufficiently large \(t\), uniformly in \(\theta\).
3. The finite intermediate \((\theta,t)\)-region is covered by an analytic estimate or outward Arb interval boxes proving \(\mathcal K_\theta(t)>0\).

No numerical scan is accepted as a proof. Existing root intervals, transfer matrices, and spectral tails are to be reused.


## 8. Correction: the global increasing-elasticity condition fails

The CDF power-zero contour moments use the centered multiplier \(st-u^2\). Their cumulants of orders two through four are scaled:
\[
\widehat\kappa_2=t^2(\log F_\theta)'',\quad
\widehat\kappa_3=t^3(\log F_\theta)''',\quad
\widehat\kappa_4=t^4(\log F_\theta)''''.
\]
The correct sign numerator is
\[
D_\theta=\widehat\kappa_3^2-\widehat\kappa_2\widehat\kappa_4
-\widehat\kappa_2\widehat\kappa_3,
\qquad
e_\theta'(t)=\frac{D_\theta}{t\widehat\kappa_2^2}.
\]
A 60-digit mpmath.iv interval evaluation with the archived \(1.3\times10^{-10}\) moment radius gives
\[
D_\theta\in[-2.109426,-0.982518]<0
\]
on \(\theta\in[0.999999,1]\), \(u\in[0.799999,0.800001]\). Thus the sufficient condition \(e_\theta'\ge0\) does not hold globally for this Robin family.

The same interval implementation gives a conditional-age bracket sign sequence \(+,-,+\) at \(\theta=1,t=0.14\), evaluated at \(x=0.02,0.04,0.12\). Hence an unrestricted one-crossing theorem for \(H_{\theta,t}\) is also unavailable.

The lemma in Section 2 remains a valid sufficient theorem. Its hypotheses are not properties of the full interpolation family on the unrestricted time domain. The original unimodality problem remains open and should now be attacked through the weighted spectral integral, not by imposing global monotonicity of \(e_\theta\).


## 9. Replacement sufficient condition: two-sided elasticity bounds

The global monotonicity condition \(e_\theta'(t)\ge0\) fails on part of the theorem time window. The corrected fourth-moment interval calculation gives negative \(D_\theta\) boxes already for \(0.0231\le t\le0.025\). The one-crossing route can instead use a two-sided bound on \(e_\theta\), without requiring \(e_\theta\) to be monotone.

For \(A_\theta>0\), let \(\Lambda_\theta=-A_\theta'/A_\theta\) and \(e_\theta=t\Lambda_\theta\). If, for every \(0<s\le t\),
\[
\frac{29}{10}\le e_\theta(s)\le\frac{16}{5},
\]
then the exact estimate
\[
-\frac{B_{\theta,t}(x)}{A_\theta(x)^2}
\ge
\left(2-\frac{(16/5)}{(29/10)-1}\right)
\left[1-\left(\frac xt\right)^{19/10}\right]
=
\frac6{19}\left[1-\left(\frac xt\right)^{19/10}\right]>0
\]
holds for every \(0<x<t\). Hence \(\Xi_{\theta,t}'(x)<0\), and the optical endpoint limits imply exactly one positive-to-negative crossing of \(H_{\theta,t}\).

The model-specific task is now the uniform ratio enclosure
\[
\boxed{2.9\le\frac{\kappa_3(\theta,u)}{-\kappa_2(\theta,u)}\le3.2,}
\qquad
\kappa_2=t^2(\log F_\theta)'',\quad
\kappa_3=t^3(\log F_\theta)'''.
\]
This requires only \(J_0,\ldots,J_3\). A new Arb driver, certify_elasticity_ratio_bounds.py, covers the compact wedge \(u\ge d_\theta/(2\sqrt{0.025})\), \(u\le4\). The optical tail \(u\ge4\) is reduced to the transfer-jet bounds \(q_2<0.022\), \(q_3<0.013\), which imply \(2.968<e_\theta<3.050\).

The current 58-point compact-plus-optical ratio interval grid lies inside \([2.9435319,3.0954564]\), and 42 direct \(B_{\theta,t}(x)\) point intervals are negative. These are diagnostics only; the continuous Arb cover and complete optical-tail transfer bounds remain pending.
