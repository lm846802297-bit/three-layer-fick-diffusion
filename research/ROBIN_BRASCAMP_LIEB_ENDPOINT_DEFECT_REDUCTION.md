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


## 7. Endpoint comparison closed by cross-time spectral bounds (2026-12-03)

The scalar comparison (3.2) closes without a term-by-term comparison of the two infinite spectra. The proof reuses three archived interval outputs and the established global convexity of the X reverse hazard.

### 7.1 A lower bound for A_X(t_0)

The exact identity is
\[
A_X(t)=-h_X'(t)=h_X(t)^2-\frac{f_X'(t)}{F_X(t)}.
\tag{7.1}
\]
Set \(t_1=0.02\). The archived late-time X certificate gives
\[
(f_X')_{\{2,3\}}(t_1)
\le -1356.2070172520368,
\qquad
\left|(f_X')_{\ge4}(t_1)\right|<292.874<293.
\]
The second bound includes all remaining finite modes and the analytic infinite tail. Hence
\[
f_X'(t_1)<-1356.2070172520368+293<-1063.
\]
Since \(0<F_X(t_1)<1\), (7.1) gives
\[
A_X(t_1)>1063.
\]
The established score-convexity theorem gives \(h_X''(t)\ge0\) for all \(t>0\), so
\[
A_X'(t)=-h_X''(t)\le0.
\]
Because \(t_0=0.01103<t_1\),
\[
\boxed{A_X(t_0)\ge A_X(t_1)>1063.}
\tag{7.2}
\]

This step reuses the first-pair dominance certificate; no new X roots or residues are computed.

### 7.2 An upper bound for -C_Z(t_0)

The Q30 interval certificate gives
\[
Q_{30}(t_0)<22018.00722172170818
\]
and
\[
\sup_{[0.010,0.012]}|Q_Z-Q_{30}|<1.654\times10^{-25}.
\]
Therefore the conservative bound
\[
\boxed{0<Q_Z(t_0)<22019}
\tag{7.3}
\]
holds.

The exact transfer factorization is
\[
f_Z(t)=K_Ze^{ct}g_Z(t)M_Z(t),
\qquad
g_Z(t)=\frac{1}{11\sqrt{\pi}\,t^{3/2}}
\exp\left(-\frac{1}{121t}\right).
\]
The stored endpoint normalization intervals give
\[
K_Z>3,\qquad M_Z(t_0)>\frac12,\qquad c>0.
\]
Also
\[
\frac1{110}<t_0<\frac1{90}.
\]
Using \(\pi<4\), \(e<3\), and \(\sqrt{90}>9\), we obtain
\[
\begin{aligned}
g_Z(t_0)
&>\frac1{22}\,(90)(9)\,\frac13\\
&=\frac{135}{11}>10.
\end{aligned}
\]
Consequently
\[
\boxed{f_Z(t_0)>3\cdot1\cdot\frac12\cdot10=15.}
\tag{7.4}
\]
Combining (7.3) and (7.4),
\[
\begin{aligned}
-C_Z(t_0)
&=(\log f_Z)''(t_0)
=\frac{Q_Z(t_0)}{f_Z(t_0)^2}\\
&<\frac{22019}{225}<98.
\end{aligned}
\]
Thus
\[
\boxed{-C_Z(t_0)<98.}
\tag{7.5}
\]

### 7.3 Endpoint comparison and uniform conditional convexity

Equations (7.2) and (7.5) give the explicit comparison
\[
\boxed{-C_Z(t_0)<98<1063<A_X(t_0).}
\tag{7.6}
\]
In particular, the endpoint defect has a strict margin greater than \(965\).

The analytic monotonicity result in Section 6 shows that \(-C_Z(s)\) is increasing on \((z_*,t_0]\), while \(C_Z(s)>0\) on \((0,z_*)\). Therefore
\[
-C_Z(s)\le -C_Z(t_0)<98,
\qquad 0<s\le t_0.
\]
Since \(A_X\) is nonincreasing,
\[
A_X(u)\ge A_X(t_0)>1063,
\qquad 0<u\le t_0.
\]
For every \(0<t\le t_0\), \(0<u<t\), and \(\theta\in[0,1]\), it follows that
\[
\boxed{
V_{t,\theta}''(u)
=A_X(u)+C_Z(t-u)>965.
}
\tag{7.7}
\]
A uniform relative bound is
\[
\boxed{
V_{t,\theta}''(u)>
\frac{965}{1063}A_X(u)
>0.9078\,A_X(u).
}
\tag{7.8}
\]

The conditional-potential convexity condition is therefore closed with a quantitative margin, uniformly in the interpolation parameter.

### 7.4 Reused certificates and reproducibility

No spectral roots, residues, or time scans were recomputed. The proof uses:

1. Q30 full-spectrum curvature and Gaussian-tail certificate;
2. X late-time first-pair dominance and analytic-tail certificate;
3. the archived endpoint normalization intervals for \(K_Z\) and \(M_Z(t_0)\);
4. the global score-convexity theorem \(h_X''\ge0\).

The scalar arithmetic is independently checked by the file
robin_brascamp_lieb_endpoint_defect_comparison.py. Its input, native output, and provenance record are stored alongside the source.

The endpoint normalization source, input, and native output are present on the current research branch. Its original provenance sidecar was absent; a repository-audit sidecar is added with the exact Git blob identifiers and the runtime information recorded in the native output. This is an audit record, not a fresh execution.

### 7.5 Status

The following items are closed:

- analytic proof of \(f_Z'(s)<0\) for \(s>z_*\);
- endpoint maximization of \(-C_Z\) at \(t_0\);
- strict endpoint comparison \(-C_Z(t_0)<A_X(t_0)\);
- uniform strict convexity of \(V_{t,\theta}\) on \(0<t\le t_0\);
- strict Brascamp--Lieb comparison \(\Delta(t)>0\) on the full interval \(0<t\le t_0\), using the negative-strip estimate in the separate T0 extension certificate.

The remaining capture-rate problem is now in the later-time region \(t>t_0\), where the first-spectral-edge crossing and interpolation-score structure become the relevant route.


## 8. Extension of the weighted Brascamp--Lieb inequality through \(t_0\)

Let
\[
\mathcal H_t(u)=
\frac{A_X(u)C_Z(t-u)}{A_X(u)+C_Z(t-u)},
\qquad A_X=-h_X'.
\]
The one-dimensional Brascamp--Lieb estimate gives
\[
\Delta(t)=h_X'(t)-h_T'(t)
\ge \mathbb E_{\pi_t}\mathcal H_t(U)-A_X(t).
\]
The endpoint comparison above ensures \(A_X+C_Z>0\) uniformly for \(0<t\le t_0\).

The new exact-rational checker proves
\[
\boxed{\Delta(t)>22.726634>0,\qquad 0<t\le t_0=0.01103.}
\]
The complete argument and reproducibility record are in the separate T0 extension report.

This replaces the earlier stopping point \(t\le z_*\): the negative-curvature strip for \(t>z_*\) is explicitly absorbed by the central positive contribution and the endpoint curvature bound. No new spectral roots, residues, or time scans are used.
