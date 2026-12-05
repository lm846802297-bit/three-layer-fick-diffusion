# Two-band reduction of the weighted Robin spectral integral

## 1. Exact spectral-band representation

Let
\[
J_\theta(t)=\mathbb E[\overline\Pi_Z(D_{\theta,t})],
\qquad
\Delta(t)=\int_0^1J_\theta''(t)\,d\theta.
\]
The Robin spectral representation is
\[
\Pi_Z(y)=\sum_{j\ge2}\frac{e^{-\rho_jy}-e^{-\sigma_jy}}{y}
=\int_0^\infty e^{-uy}m(u)\,du,
\]
where
\[
m(u)=\sum_{j\ge2}\mathbf1_{[\rho_j,\sigma_j)}(u)\ge0.
\]
For
\[
R_{u,\theta}(t)=\frac1{F_\theta(t)}
\int_0^t e^{-u(t-x)}f_\theta(x)\,dx,
\]
differentiation of the tail-Lévy expectation gives
\[
\boxed{
J_\theta''(t)=
\int_0^\infty \frac{m(u)}u Q_{u,\theta}(t)\,du,
\qquad Q_{u,\theta}(t)=R_{u,\theta}''(t).
}
\]
Equivalently,
\[
\boxed{
J_\theta''(t)=\sum_{j\ge2}B_j(\theta,t),\qquad
B_j(\theta,t)=\int_{\rho_j}^{\sigma_j}
\frac{Q_{u,\theta}(t)}u\,du.
}
\tag{1.1}
\]
Overlapping spectral intervals are automatically counted with their multiplicity.

## 2. One-crossing in the exponential tilt

Define
\[
M_\theta(u,t)=\int_0^t e^{ux}H_{\theta,t}(x)\,dx.
\]
The exact identity is
\[
\boxed{
Q_{u,\theta}(t)=-u e^{-ut}M_\theta(u,t).
}
\tag{2.1}
\]
On the already certified theorem window, \(H_{\theta,t}\) has one positive-to-negative crossing at \(x=x_0\). For \(u_2>u_1\), let \(c=e^{(u_2-u_1)x_0}\). Since \(e^{(u_2-u_1)x}\le c\) on the positive lobe and is at least \(c\) on the negative lobe,
\[
M_\theta(u_2,t)\le cM_\theta(u_1,t).
\]
Hence
\[
\boxed{
Q_{u_0,\theta}(t)>0
\Longrightarrow
Q_{u,\theta}(t)>0\quad\text{for every }u\ge u_0.
}
\tag{2.2}
\]
This is the key tail sign-propagation result.

## 3. Two-band sufficient criterion

Apply (2.2) at the left edge of the third spectral band, \(u_0=\rho_3\). If
\[
\boxed{
Q_{\rho_3,\theta}(t)>0
}
\tag{3.1}
\]
then every spectral contribution with \(u\ge\rho_3\) is nonnegative. Therefore
\[
\boxed{
J_\theta''(t)\ge
B_2(\theta,t)+B_3(\theta,t).
}
\tag{3.2}
\]
Consequently the two finite conditions
\[
\boxed{
Q_{\rho_3,\theta}(t)>0,\qquad
B_2(\theta,t)+B_3(\theta,t)>0
}
\tag{3.3}
\]
imply
\[
J_\theta''(t)>0
\]
for the full infinite Robin spectral integral. No bound on the infinitely many higher bands is required.

This criterion permits the first band \(B_2\) to be negative. The second band can compensate it, while the single-crossing theorem controls the entire remaining spectral tail.

## 4. Frozen \(\kappa=4\), \(\theta=1\) diagnostics

The finite-mode calculation uses the cached \(N=400\) and \(N=800\) Robin roots/residues and evaluates each band by Gauss-Legendre quadrature. The time bridge is \(0.01103\le t\le0.025\).

On a 201-point time grid, the \(N=800\), 24-point-per-band calculation gives:
\[
\begin{array}{c|r|r}
\text{quantity}&\text{minimum}&\text{location}\\\hline
B_2&-368.99334097&t=0.01103\\
B_3&1200.40896184&t=0.025\\
B_2+B_3&1572.14931653&t=0.025\\
Q_{\rho_3,1}&374.06605322&t=0.01103
\end{array}
\]
The \(N=400\), 12-point calculation gives corresponding minima
\[
B_2=-366.71985389,\quad
B_3=1198.36028346,\quad
B_2+B_3=1570.24960807,\quad
Q_{\rho_3,1}=381.02406812.
\]
The \(N=800\) band integrals agree between 12- and 24-point quadrature to the displayed precision.

At the left endpoint \(t=0.01103\), the first band is negative while the second is strongly positive:
\[
B_2=-368.9933,\qquad B_3=2134.3326.
\]
At \(t=0.025\), both are positive:
\[
B_2=371.7404,\qquad B_3=1200.4090.
\]
The point grid also gives \(Q_{\rho_3,1}>0\) throughout. Thus the two-band lower bound is strongly positive in this finite-mode diagnostic.

## 5. Next continuous certification target

The proof task is now finite and explicit. On the remaining bridge, certify uniformly in \((\theta,t)\):
\[
\boxed{
Q_{\rho_3,\theta}(t)>0,\qquad
B_2(\theta,t)+B_3(\theta,t)>0,
\quad
0\le\theta\le1,\quad 0.01103\le t\le0.025.
}
\tag{5.1}
\]
Once (5.1) is certified, equations (2.2)–(3.2) prove \(J_\theta''(t)>0\) for every \(\theta\), and hence \(\Delta(t)>0\) on the full bridge.

The current numerical diagnostics are only for \(\theta=1\), with finite spectral truncations and pointwise time sampling. They do not yet establish (5.1). The next implementation should evaluate \(Q_{u,\theta}\) from the full interpolation transfer factor, use interval enclosures for the first three spectral edges, and certify only the two finite bands plus the \(\rho_3\) endpoint. The infinite spectral tail is handled analytically by (2.2).


## 6. A scalar lobe bound requiring no band quadrature

Let \(x_0=x_0(\theta,t)\) be the unique zero of \(H_{\theta,t}\), and put
\[
\delta=t-x_0,\qquad G(u)=e^{-ux_0}M_\theta(u,t).
\]
Differentiation gives
\[
G'(u)=\int_0^t(x-x_0)e^{u(x-x_0)}H_{\theta,t}(x)\,dx<0,
\]
because both lobes contribute negatively. Hence \(G\) is strictly decreasing.

Since
\[
\frac{Q_{u,\theta}(t)}u=-e^{-u\delta}G(u),
\]
the negative part of the first band is bounded by its left endpoint:
\[
\boxed{
B_2(\theta,t)\ge
-\frac{[-Q_{\rho_2,\theta}(t)]_+}{\rho_2\delta}
\left[1-e^{-(\sigma_2-\rho_2)\delta}\right].
}
\tag{6.1}
\]
If \(Q_{\rho_3,\theta}(t)>0\), then \(G(\rho_3)<0\). For any fixed \(u_0\in[\rho_3,\sigma_3]\), monotonicity gives \(-G(u)\ge-G(u_0)\) for \(u\ge u_0\). Therefore
\[
\boxed{
B_3(\theta,t)\ge
\frac{Q_{u_0,\theta}(t)}{u_0\delta}
\left[1-e^{-(\sigma_3-u_0)\delta}\right].
}
\tag{6.2}
\]
All bands \(j\ge3\) are nonnegative by the same sign propagation. Combining (6.1)–(6.2),
\[
\boxed{
J_\theta''(t)\ge
\frac{Q_{u_0,\theta}(t)}{u_0\delta}
\left[1-e^{-(\sigma_3-u_0)\delta}\right]
-
\frac{[-Q_{\rho_2,\theta}(t)]_+}{\rho_2\delta}
\left[1-e^{-(\sigma_2-\rho_2)\delta}\right].
}
\tag{6.3}
\]
This replaces the two band integrals by three pointwise curvature values and the single crossing location.

### 6.1 Eliminating the crossing location with a fixed cutoff

If a uniform \(\epsilon>0\) can be certified such that
\[
H_{\theta,t}(\epsilon)<0,
\]
then the one-crossing theorem gives \(x_0<\epsilon\), hence
\[
t-\epsilon<\delta<t.
\]
Both functions \(\delta\mapsto(1-e^{-a\delta})/\delta\) are decreasing for \(a>0\). Thus (6.3) implies the explicit sufficient condition
\[
\boxed{
\begin{aligned}
\mathcal L_\epsilon(\theta,t):={}&
\frac{Q_{u_0,\theta}(t)}{u_0t}
\left[1-e^{-(\sigma_3-u_0)t}\right]\\
&-
\frac{[-Q_{\rho_2,\theta}(t)]_+}{\rho_2(t-\epsilon)}
\left[1-e^{-(\sigma_2-\rho_2)(t-\epsilon)}\right]>0.
\end{aligned}
}
\tag{6.4}
\]
The continuous certification target can therefore be reduced to:
\[
H_{\theta,t}(\epsilon)<0,\quad
Q_{\rho_3,\theta}(t)>0,\quad
\mathcal L_\epsilon(\theta,t)>0.
\]
This avoids interval Newton localization of the moving zero \(x_0(\theta,t)\). The optimal fixed \(\epsilon\) is to be selected from a preliminary parameter enclosure, then frozen before the final interval run.


## 7. Independent 41-point reproduction

A separate local implementation now reproduces the two-band reduction using the archived theta=1 spectral builder, with \(N=400,800\), a 41-point time grid on \([0.01103,0.025]\), and 16-point Gauss-Legendre quadrature on each of the first two bands.

The results are:
\[
\begin{array}{c|cc}
N & \min Q_{\rho_3,1}(t) & \min(B_2+B_3)\\ \hline
400 & 381.0240665591 & 1570.2496080654\\
800 & 374.0660505155 & 1572.1493165208
\end{array}
\]
The first minimum occurs at the left grid endpoint \(t=0.01103\), and the second at the right grid endpoint \(t=0.025\). At \(t=0.01103\), the first band is negative:
\[
B_2=-368.9933449311\quad(N=800),
\]
while the second band contributes
\[
B_3=2134.3326069421,
\]
leaving \(B_2+B_3=1765.339262011>0\).

This independently reproduces the 201-point/24-node diagnostics in Section 4 to the displayed precision. The source, input, output and provenance are archived as robin_theta1_two_band_edge_diagnostic.py and robin_theta1_two_band_edge_*.

The high-frequency cutoff \(u_0=5000\) explored in an earlier diagnostic is unnecessary here: the exact sign propagation can start at the sharper edge \(u_0=\rho_3\), reducing the finite part to just the first two bands.

**Scope:** this is still a finite-mode point-grid check at \(\theta=1\). The continuous \((\theta,t)\) certification in (5.1), including root/residue intervals and finite-product tails, remains the next proof task.
