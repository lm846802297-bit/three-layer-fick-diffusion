# Endpoint reduction for the negative-curvature defect in the Robin Brascamp--Lieb bound

## 1. Exact geometry of the defect at the bridge endpoint

For
\[
\pi^-_{t,\theta}(du)
=\frac{F_X(u)f_{Z_\theta}(t-u)}{F_\theta(t)}\,du,
\]
the conditional potential curvature is
\[
V_{t,\theta}''(u)=A_X(u)+C_{Z_\theta}(t-u),
\]
where \(A_X=-h_X'>0\) and \(C_Z=-(\log f_Z)''\).

The fixed Robin benchmark has the exact one-zero curvature theorem
\[
C_Z(s)>0\quad(0<s<z_*),\qquad
C_Z(s)<0\quad(s>z_*),
\qquad z_*\in(0.01102,0.01103).
\]
Set \(t_0=0.01103\). For every \(0<t\le t_0\), the negative part of \(C_Z(t-u)\) is supported in
\[
0<u<(t-z_*)_+.
\]
Thus the conditional potential can lose convexity only in a short optical endpoint interval.

## 2. A root-free sufficient condition for conditional log-concavity

The score-shape theorem for the fixed \(X\)-Robin law gives \(h_X''>0\), hence
\[
A_X'(u)=-h_X''(u)<0.
\]
Therefore
\[
A_X(u)\ge A_X(t)\qquad(0<u<t).
\]
If
\[
\boxed{
\sup_{z_*\le s\le t_0}[-C_Z(s)]_+
<
A_X(t_0),
}
\tag{2.1}
\]
then, for every \(0<t\le t_0\) and \(0<u<t\),
\[
C_Z(t-u)\ge-A_X(t_0)\eta
\ge-\eta A_X(u),
\]
where the sharp endpoint ratio is
\[
\boxed{
\eta_*=
\frac{\sup_{z_*\le s\le t_0}[-C_Z(s)]_+}{A_X(t_0)}<1.
}
\tag{2.2}
\]
Consequently
\[
\boxed{
V_{t,\theta}''(u)\ge(1-\eta_*)A_X(u)>0
}
\tag{2.3}
\]
uniformly in \(\theta\in[0,1]\), \(0<t\le t_0\).

This reduces the global conditional log-concavity check on the entire short-time bridge to one fixed-\(X\), one-dimensional endpoint comparison. It does not require a two-parameter \((t,\theta,u)\) search.

## 3. Further reduction of the numerator in \(\eta_*\)

Write
\[
Q_Z(s)=f_Z(s)f_Z''(s)-f_Z'(s)^2
=f_Z(s)^2(\log f_Z(s))''.
\]
Then
\[
[-C_Z(s)]_+=\frac{[Q_Z(s)]_+}{f_Z(s)^2}.
\]
On the interval \([z_*,t_0]\), the archived Q30 certificate gives
\[
Q_Z'(s)>0.
\]
If \(f_Z'(s)<0\) on this same interval, then
\[
\frac{d}{ds}\left(\frac{Q_Z(s)}{f_Z(s)^2}\right)
=\frac{Q_Z'(s)}{f_Z(s)^2}
-\frac{2Q_Z(s)f_Z'(s)}{f_Z(s)^3}>0
\]
for \(s>z_*\). In that case the numerator in (2.2) is attained at the right endpoint:
\[
\boxed{
\sup_{z_*\le s\le t_0}[-C_Z(s)]_+
=-C_Z(t_0)
=\frac{Q_Z(t_0)}{f_Z(t_0)^2}.
}
\tag{3.1}
\]
Thus (2.1) reduces to the single scalar comparison
\[
\boxed{
\frac{Q_Z(t_0)}{f_Z(t_0)^2}<A_X(t_0).
}
\tag{3.2}
\]
The monotonicity \(f_Z'<0\) on \([z_*,t_0]\), and the strict numerical-free comparison (3.2), are not asserted here; they are the two explicit endpoint facts to establish from the existing spectral product.

## 4. Consequence for the asymmetric Brascamp--Lieb estimate

Once (2.3) is established, the swapped one-dimensional asymmetric Brascamp--Lieb inequality gives
\[
A_\theta(t)
\le \frac{1}{1-\eta_*}
\mathbb E_{\pi^-_{t,\theta}}|C_Z(t-U)|.
\]
The exact integration-by-parts identity is
\[
\mathbb E_{\pi^-}C_Z(t-U)=h_\theta(t)^2-A_\theta(t).
\]
With
\[
N_\theta(t)=\mathbb E_{\pi^-}[(-C_Z(t-U))_+],
\]
we therefore obtain
\[
\boxed{
A_\theta(t)
\le
\frac{h_\theta(t)^2+2N_\theta(t)}{2-\eta_*}.
}
\tag{4.1}
\]
Moreover the support localization gives
\[
N_\theta(t)
=\frac1{F_\theta(t)}
\int_0^{(t-z_*)_+}
F_X(u)f_{Z_\theta}(t-u)[-C_Z(t-u)]\,du.
\tag{4.2}
\]
The defect is weighted by \(F_X(u)\), whose optical endpoint behavior is exponentially suppressed. The exact estimate (4.2), rather than a global supremum of \(|C_Z|\), is the correct way to retain that suppression.

## 5. What this achieves and what remains

The negative-curvature issue in the conditional potential has been reduced to the endpoint comparison (3.2), plus the localized weighted defect (4.2). No new spectral roots or mode scans are needed: the Q30 curvature certificate already provides the sign-change location and \(Q_Z'>0\) on the relevant bridge.

The remaining bound needed for the root-free two-band proof is
\[
t_0^2A_\theta(t_0)\le\Lambda.
\]
By (4.1), it is sufficient to derive analytic bounds on
\[
t_0h_\theta(t_0),\qquad
t_0^2N_\theta(t_0),
\]
with the latter evaluated only over \(0<u<t_0-z_*\).

The exact endpoint reduction is established. The inequalities \(f_Z'<0\), (3.2), and the final uniform \(h_\theta,N_\theta\) estimates remain to be proved from the transfer product.


## 6. Analytic closure of the monotonicity prerequisite

The previously listed prerequisite \(f_Z'(s)<0\) on \([z_*,t_0]\) follows directly from the already established full-time curvature theorem and does not require a separate spectral estimate.

Put \(\phi(s)=\log f_Z(s)\). The unique-zero theorem gives
\[
\phi''(s)>0\qquad(s>z_*).
\]
The spectral expansion with \(\rho_2>0\) gives \(f_Z(s)\to0\), hence \(\phi(s)\to-\infty\), as \(s\to\infty\).

If \(\phi'(s_0)\ge0\) at any \(s_0>z_*\), strict convexity implies \(\phi'(s)>0\) for every \(s>s_0\), contradicting \(\phi(s)\to-\infty\). Thus
\[
\boxed{f_Z'(s)<0\qquad(s>z_*).}
\]

The Q30 certificate already gives \(Q_Z'(s)>0\) on \([0.010,0.012]\), which contains \([z_*,t_0]\). Since
\[
-C_Z(s)=\frac{Q_Z(s)}{f_Z(s)^2},
\]
we obtain
\[
\frac{d}{ds}[-C_Z(s)]
=\frac{Q_Z'(s)}{f_Z(s)^2}
-\frac{2Q_Z(s)f_Z'(s)}{f_Z(s)^3}>0
\qquad(z_*<s\le t_0).
\]
Therefore the negative-curvature magnitude is strictly increasing on the entire defect interval, and
\[
\boxed{
\sup_{z_*\le s\le t_0}[-C_Z(s)]_+
=-C_Z(t_0).
}
\]

Consequently, the conditional-potential convexity condition is reduced exactly to the single endpoint comparison
\[
\boxed{-C_Z(t_0)<A_X(t_0),\qquad t_0=0.01103.}
\]
If this holds, then
\[
V_{t,\theta}''(u)\ge
\left(1-\frac{-C_Z(t_0)}{A_X(t_0)}\right)A_X(u)>0
\]
for every \(\theta\in[0,1]\), \(0<t\le t_0\), and \(0<u<t\).

The monotonicity prerequisite is now proved analytically. The endpoint comparison itself remains open; it is the only remaining condition for this particular conditional log-concavity step.
