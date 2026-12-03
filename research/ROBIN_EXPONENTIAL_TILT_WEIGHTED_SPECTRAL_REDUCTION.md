# Exponential-tilt reduction of the weighted Robin spectral integral

## 1. Target

For fixed \(\theta,t\) in the theorem window, define
\[
I_\theta(t)=\int_0^t\Pi_Z(t-x)H_{\theta,t}(x)\,dx.
\]
The Robin Lévy density has the positive spectral-mixture representation
\[
\Pi_Z(y)=\int_{\rho_2}^{\infty}e^{-uy}m(u)\,du,\qquad m(u)\ge0.
\]
By Tonelli,
\[
I_\theta(t)=\int_{\rho_2}^{\infty}m(u)e^{-ut}M_\theta(u,t)\,du,
\qquad
M_\theta(u,t)=\int_0^t e^{ux}H_{\theta,t}(x)\,dx.
\]

## 2. Single-crossing monotonicity in the exponential tilt

Assume the already established theorem-window shape:
\[
H_{\theta,t}(x)>0\quad(0<x<x_0),\qquad
H_{\theta,t}(x)<0\quad(x_0<x<t).
\]
For \(u_2>u_1\), let \(c=e^{(u_2-u_1)x_0}\). Then
\[
\begin{aligned}
M_\theta(u_2,t)
&=\int_0^t e^{u_1x}e^{(u_2-u_1)x}H_{\theta,t}(x)\,dx\\
&\le c\int_0^t e^{u_1x}H_{\theta,t}(x)\,dx\\
&=cM_\theta(u_1,t).
\end{aligned}
\]
The inequality follows because the exponential multiplier is at most \(c\) on the positive lobe and at least \(c\) on the negative lobe. Consequently,
\[
\boxed{
M_\theta(\rho_2,t)<0
\quad\Longrightarrow\quad
M_\theta(u,t)<0\quad(u\ge\rho_2).
}
\]
Since \(m(u)\ge0\), this gives
\[
\boxed{M_\theta(\rho_2,t)<0
\quad\Longrightarrow\quad I_\theta(t)<0.}
\]
This removes the need to estimate the infinitely many spectral bands separately.

## 3. Exact scalar reduction

The primitive representation is
\[
H_{\theta,t}(x)=\frac1{F_\theta(t)}
\int_0^x S_{\theta,t}(s)\,ds,
\]
where
\[
S_{\theta,t}(x)=f_\theta''(x)-2h f_\theta'(x)+(h^2+A)f_\theta(x),
\quad h=h_\theta(t),\quad A=A_\theta(t).
\]
Because \(H_{\theta,t}(0)=H_{\theta,t}(t)=0\), integration by parts gives
\[
M_\theta(u,t)=-\frac1{uF_\theta(t)}
\int_0^t e^{ux}S_{\theta,t}(x)\,dx.
\]
A second integration by parts, using
\[
\frac{f_\theta'(t)}{f_\theta(t)}
=h-\frac Ah,
\]
yields
\[
\boxed{
F_\theta(t)M_\theta(u,t)=
\frac1u\left[
e^{ut}f_\theta(t)\left(u+h+\frac Ah\right)
-\big((u+h)^2+A\big)
\int_0^t e^{ux}f_\theta(x)\,dx
\right].
}
\]
Therefore the single scalar inequality
\[
\boxed{
\frac{\int_0^t e^{u(x-t)}f_\theta(x)\,dx}{f_\theta(t)}
>
\frac{u+h+A/h}{(u+h)^2+A}
}
\tag{3.1}
\]
at \(u=\rho_2\) is sufficient for the full weighted spectral integral to be negative.

## 4. Dimensionless form

Set
\[
\alpha=ut,\qquad H=th_\theta(t),\qquad \mathcal A=t^2A_\theta(t).
\]
Then (3.1) becomes
\[
\boxed{
\frac{\int_0^1 e^{\alpha(y-1)}
\,f_\theta(ty)/f_\theta(t)\,dy}{1}
>
\frac{\alpha+H+\mathcal A/H}
{(\alpha+H)^2+\mathcal A}.
}
\tag{4.1}
\]
This form is convenient for interval arithmetic: all quantities are dimensionless, and the integral is over a fixed interval.

## 5. Next computational task and acceptance criteria

For the actual frozen Robin benchmark, compute
\[
\mathcal Q_\theta(t)=
\frac{\int_0^1 e^{\rho_2t(y-1)}
f_\theta(ty)/f_\theta(t)\,dy}
{\left[\rho_2t+th_\theta(t)+t^2A_\theta(t)/(th_\theta(t))\right]/
\left[(\rho_2t+th_\theta(t))^2+t^2A_\theta(t)\right]}.
\]
The sufficient condition is \(\mathcal Q_\theta(t)>1\).

The first calculation should be an outward-rounded interval evaluation on the already certified finite-time bridge, using the frozen \(\rho_2\), exact transfer factor and the same raw CDF error control. If the lower endpoint is positive uniformly after subtracting one, the weighted spectral integral is closed on that bridge. If not, the interval output will identify the parameter box where a sharper analytic estimate is needed.

No numerical value for \(\mathcal Q_\theta(t)\) is asserted in this note. The reduction is exact; the scalar inequality (3.1) remains to be certified.


## 6. Equivalence to the existing first-spectral-edge test

The scalar inequality (3.1) is exactly the first-edge curvature condition already isolated in ROBIN_SPECTRAL_EDGE_MOMENT_TEST_AND_UNIFORM_LATE_TIME_PROOF.md; it is not a separate sufficient mechanism.

Indeed, set
\[
I_{\rho_2,\theta}(t)=\int_0^t e^{-\rho_2(t-x)}f_\theta(x)\,dx,
\qquad R_{\rho_2,\theta}=I_{\rho_2,\theta}/F_\theta.
\]
The exact ODE gives
\[
R_{\rho_2,\theta}''
=[(\rho_2+h_\theta)^2+A_\theta]R_{\rho_2,\theta}
-[h_\theta(\rho_2+h_\theta)+A_\theta].
\]
Writing \(D=(\rho_2+h_\theta)^2+A_\theta\), the dimensionless ratio in (3.1) satisfies
\[
\boxed{
R_{\rho_2,\theta}''(t)
=h_\theta(t)D
\left[
\frac{\int_0^t e^{\rho_2(x-t)}f_\theta(x)\,dx}{f_\theta(t)}
-\frac{\rho_2+h_\theta+A_\theta/h_\theta}{D}
\right].
}
\]
Thus
\[
\boxed{
\mathcal Q_\theta(t)>1
\iff R_{\rho_2,\theta}''(t)>0
\iff M_\theta(\rho_2,t)<0.
}
\]
The single-crossing argument then transfers this one-edge sign to all \(u\ge\rho_2\).

## 7. Finite-mode diagnostic and the remaining bridge

For the frozen \(\kappa=4\), \(\theta=1\) benchmark, the 400- and 800-mode residue calculations give first-edge zeros
\[
t_{\rm edge}^{(400)}=0.0176533967815958445,
\]
\[
t_{\rm edge}^{(800)}=0.01767216928739081871047\ldots.
\]
The 800-mode root was refined by bisection using the cached spectral arrays. At \(N=800\),
\[
\begin{array}{c|c}
t&\mathcal Q_1(t)\\\hline
0.01103&0.9980048983\\
0.014&0.9977790103\\
0.016&0.9985555773\\
0.017&0.9993240212\\
0.01765&0.9999755851\\
0.018&1.0003782208\\
0.020&1.0034030122\\
0.0231&1.0105680390\\
0.025&1.0163727986
\end{array}
\]
These are finite-mode point diagnostics. They show that the sufficient first-edge criterion fails for \(\theta=1\) on the lower part of the remaining bridge and turns on only after approximately \(0.01767217\). In particular, this criterion alone does not close \(0.01103\le t\le0.01767217\).

Exploratory finite-transfer-product inversions at \(\theta=1/2\) place the first-edge sign change between \(0.0140\) and \(0.0142\); at \(\theta=3/4\), it lies between \(0.0150\) and \(0.0160\). These samples suggest that the first-edge threshold increases with \(\theta\), but they do not establish that monotonicity.

The exact scalar reduction is therefore useful for the upper part of the finite-time bridge, while the lower part still requires a quantitative theta-average or a stronger spectral-lobe estimate. Source, input, outputs and runtime provenance are archived in robin_first_edge_exponential_tilt_*.


## 6. Necessary time-region split: the spectral-edge test does not cover the optical endpoint

The sign relation
\[
M_\theta(\rho_2,t)
=-\frac{e^{\rho_2t}}{\rho_2}R_{\rho_2,\theta}''(t)
\]
shows that the sufficient edge condition is \(R_{\rho_2,\theta}''(t)>0\).

For fixed \(u>0\), the optical endpoint asymptotic is
\[
R_{u,\theta}(t)=1-\frac{u}{\beta_\theta}t^2+O(t^3),
\qquad
R_{u,\theta}''(t)=-\frac{2u}{\beta_\theta}+O(t)<0.
\]
Consequently \(M_\theta(\rho_2,t)>0\) for sufficiently small \(t\). The first-edge criterion therefore cannot prove the weighted-kernel sign at the optical endpoint. This is consistent with the Weyl-scale calculation: for small \(t\), the decisive contribution comes from \(u\asymp t^{-2}\), not from fixed \(u=\rho_2\).

The correct division of labour is:

1. **Short-time region:** retain the high-frequency Weyl contribution and use the existing short-time Brascamp--Lieb / optical estimate. The archived proof currently reaches \(z_*<0.01103\).
2. **Intermediate region:** \(z_*<t<t_{\rm edge}(\theta)\). Here the first-edge moment is not negative, so the edge monotonicity lemma is unavailable. The aggregate spectral integral or the variance-preserving Green identity must be controlled directly.
3. **After the first-edge zero:** if \(R_{\rho_2,\theta}''(t)>0\), the single-crossing property of \(H_{\theta,t}\) implies \(M_\theta(u,t)<0\) for every \(u\ge\rho_2\), hence \(I_\theta(t)<0\).

At \(\theta=1\), the existing 400-mode diagnostic locates the finite-product first-edge zero at
\[
t_{\rm edge}^{(400)}=0.01765339678159584449878916798455\ldots,
\qquad
\rho_2^{(400)}=87.70854632582988940373619\ldots.
\]
These are finite-mode exploratory values: the first-edge root, root/residue intervals, and infinite-product tail have not yet been certified. They are useful for locating the remaining interval, not for claiming its sign.

Thus the immediate computational task is to determine the first-edge zero curve \(t_{\rm edge}(\theta)\) with interval enclosures and test whether it lies beyond the already established short-time endpoint uniformly in \(\theta\). The unresolved strip is then handled by a direct aggregate/variance estimate, rather than forcing the edge criterion into a region where its hypothesis has the wrong sign.


## 6. Two-band reduction using the second spectral edge

The first-edge test \(Q_{\rho_2,\theta}(t)>0\) is sufficient but stronger than necessary. The single-crossing tilt lemma gives a sharper reduction.

If
\[
M_\theta(\rho_3,t)<0,
\]
then
\[
M_\theta(u,t)<0\qquad(u\ge\rho_3),
\]
and hence
\[
Q_{u,\theta}(t)>0\qquad(u\ge\rho_3).
\]
The Robin spectral measure is supported on the interlacing bands
\[
[\rho_2,\sigma_2],\ [\rho_3,\sigma_3],\ [\rho_4,\sigma_4],\ldots.
\]
Thus \(Q_{u,\theta}/u\) is positive on every band from the second band onward. Define
\[
B_j(\theta,t)=\int_{\rho_j}^{\sigma_j}\frac{Q_{u,\theta}(t)}u\,du.
\]
Then
\[
\boxed{
J_\theta(t)=\sum_{j\ge2}B_j(\theta,t)>0
}
\]
follows from the two finite inequalities
\[
\boxed{
Q_{\rho_3,\theta}(t)>0,\qquad
B_2(\theta,t)+B_3(\theta,t)>0.
}
\]
Indeed, the first inequality makes every \(B_j\), \(j\ge3\), positive; the second absorbs the only possibly negative contribution, \(B_2\). This is the selected finite-band route for the remaining bridge.

## 7. New \(\theta=1\), 2000-mode diagnostic

A chunked band quadrature was executed with \(N=2000\) X/Z modes, 6-point Gauss-Legendre quadrature per band, and 31 equally spaced time points on
\[
0.01103\le t\le0.01769.
\]
The results are:
\[
\begin{aligned}
\min Q_{\rho_3,1}(t)&=369.8703648295,\\
\min B_3(1,t)&=2131.159387294,\\
\min [B_2(1,t)+B_3(1,t)]&=1760.797301099,\\
\min J_{2000,1}(t)&=16486.4656881.
\end{aligned}
\]
All four minima occur at the left endpoint of the sampled grid, \(t=0.01103\). The first band alone ranges from \(-370.3620862\) to \(181.7726218\), changing sign near \(t=0.0148\). The second band remains positive throughout the sampled grid and dominates the negative first-band contribution by a factor exceeding \(5.7\) at the worst sampled point.

At the left endpoint:
\[
Q_{\rho_2,1}=-697.2056<0,\qquad
Q_{\rho_3,1}=369.8704>0,
\]
while
\[
B_2+B_3=1760.7973>0.
\]
Thus the full weighted spectral sum is already positive while the first-edge sufficient test at \(\rho_2\) still fails substantially. This confirms that the first-edge-only criterion was unnecessarily restrictive for the bridge.

These are finite-mode point diagnostics, not a continuous interval certificate. The next acceptance task is to certify \(Q_{\rho_3,1}>0\) and \(B_2(1,t)+B_3(1,t)>0\) continuously on the bridge, including root/residue intervals and the finite-band quadrature remainder. After the \(\theta=1\) proof, the same reduction should be extended uniformly in \(\theta\).
