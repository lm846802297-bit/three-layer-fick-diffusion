# Q1 parameter-uniform crossing-count reduction

## 1. Target

For every physical parameter vector \(\theta\in Q1\), define the cumulative captures
\[
A_L(t;\theta),\qquad A_R(t;\theta),
\]
their eventual masses \(a_L(\theta),a_R(\theta)>0\), and
\[
F_i=A_i/a_i,\qquad
G_i=F_i+\frac{F_i'}{\lambda_1},\qquad
P_i=G_i'=F_i'+\frac{F_i''}{\lambda_1}.
\]
Set
\[
\gamma(\theta)=\frac{a_L(\theta)}{a_R(\theta)}>0,
\qquad
r(t,\theta)=\frac{P_R(t,\theta)}{P_L(t,\theta)}.
\]
The physical difference is
\[
\Delta_{\rm cap}=A_L-A_R.
\]

The target is
\[
\boxed{N_{\rm cross}(\theta)\le2\qquad(\theta\in Q1),}
\]
where distinct positive-time zeros are counted, including tangencies.

## 2. Exact first-mode/Rolle reduction

The first-mode transform identity is exact:
\[
J:=(\partial_t+\lambda_1)\Delta_{\rm cap}
=\lambda_1a_L\left(G_L-\frac{G_R}{\gamma}\right).
\]
With \(H=G_R-\gamma G_L\),
\[
H'=P_L(r-\gamma),\qquad
J=-\frac{\lambda_1a_L}{\gamma}H.
\]
For \(Y=e^{\lambda_1t}\Delta_{\rm cap}\),
\[
Y'=e^{\lambda_1t}J.
\]
Also \(H(0)=Y(0)=0\).

Consequently, if for a fixed \(\theta\):

1. \(P_L(t,\theta)>0\) for every \(t>0\);
2. \(r(0+,\theta)=r(t_*(\theta),\theta)=0\) and \(r(t,\theta)<0\) for \(t>t_*(\theta)\);
3. \((\log r)_{tt}<0\) on \((0,t_*(\theta))\);

then for every \(\gamma(\theta)>0\), the superlevel set \(\{t:r(t,\theta)>\gamma(\theta)\}\) is an interval. Since \(r-\gamma<0\) near zero, at \(t_*\), and for \(t>t_*\), the equation \(r=\gamma\) has at most two distinct positive-time solutions. Thus \(H'\), \(H\), \(J\), and finally \(\Delta_{\rm cap}\) have at most two distinct positive-time zeros by the two Rolle steps.

This argument is uniform in the static-mass ratio \(\gamma(\theta)\); it does not require the equal-resistance identity \(\gamma=1\).

## 3. Q1 components already certified

### 3.1 Strict log-concavity on the positive component

The Q1 short-time, central, late compact, and threshold-neighborhood certificates combine to give
\[
(\log r)_{tt}
= g_{tt}<0,
\qquad 0<t<t_*(\theta),\quad\theta\in Q1.
\]
The short-time endpoint and 169-panel ledger are independently replayed and audited in Q1_SHORT_TIME_REPLAY_AUDIT_2026-12-08.md.

### 3.2 Optical endpoint

The Q1 optical path enclosures give
\[
\ell_X\in[0.3181818180825757576,0.3181818182810606061],
\]
\[
\ell_T\in[0.4999999999750000000,0.5000000000250000001].
\]
With \(\beta_X=\ell_X^2/4\) and \(\beta_T=\ell_T^2/4\), outward interval arithmetic gives
\[
\boxed{\beta_T-\beta_X>0.03719008262258953167.}
\]
The optical asymptotic therefore gives
\[
r(t,\theta)=C(\theta)
\exp\!\left[-\frac{\beta_T-\beta_X}{t}\right]
\times(\text{bounded positive factor}),
\]
so \(r(0+,\theta)=0\) uniformly on Q1.

### 3.3 Left transformed derivative

The exact spectral factorization has
\[
P_L=G_L'
=\frac{cM_X}{b}e^{-ct}
\bigl(F_X'+\beta F_X\bigr),
\qquad c=\lambda_2,\quad b=R_1,\quad\beta=b-c.
\]
The half-spectrum interlacing \(\lambda_2<R_1\), positivity of the CDF \(F_X\), and positivity of its density imply
\[
\boxed{P_L(t,\theta)>0\quad(t>0,\theta\in Q1).}
\]

The moving threshold certificate gives a simple root \(t_*(\theta)\) of \(P_R\), with \(P_R>0\) on the certified interval to its left and \(P_R(t_*)=0\). Hence \(r(t_*)=0\).

## 4. Remaining global sign lemma

The remaining condition for the Q1 crossing-count theorem is
\[
\boxed{P_R(t,\theta)<0\qquad(t>t_*(\theta),\ \theta\in Q1).}
\]
Using the exact factorization
\[
P_R=\frac{cM_XM_Z}{a}e^{-ct}F_T(t)(h_T(t)-\alpha),
\qquad \alpha=c-L_1,
\]
this is equivalent to
\[
h_T(t,\theta)<\alpha(\theta)\qquad(t>t_*(\theta)).
\]
A sufficient route is the global reverse-hazard monotonicity
\[
h_T'=h_X'-\Delta<0,
\qquad \Delta=h_X'-h_T'>0.
\]
The Q1 optical certificate currently proves the reverse-hazard gap on \(0<t\le0.025\). The existing central and late Q1 response-jet certificates directly bound \(g_{tt}\), but do not separately publish a Q1 lower bound for \(\Delta\) on \([0.025,\infty)\). The fixed-benchmark full-half-line gap certificate cannot by itself be substituted for a six-dimensional Q1 certificate.

Therefore the next numerical/mathematical task is narrowly defined: establish \(\Delta>0\) uniformly on \([0.025,\infty)\times Q1\), using the existing Q1 modal archive and spectral tail for the late scalar region, or provide a direct Q1 sign certificate for \(P_R\) after the threshold. No spectral roots or modal coefficients need to be recomputed.

## 5. Acceptance criteria

The Q1 at-most-two-crossings theorem is complete when the following are archived:

- A continuous Q1 certificate for \(\Delta>0\) on \([0.025,T]\), with \(T\) fixed by the late-tail proof.
- A uniform spectral-tail sign proof for \(\Delta>0\) or \(P_R<0\) on \([T,\infty)\).
- The exact first-mode transform and both Rolle steps, with \(\gamma(\theta)\) retained as the parameter-dependent positive static-mass ratio.
- A single theorem statement combining these ingredients with the already certified Q1 curvature and optical endpoint results.

The fixed benchmark at-most-two theorem remains the reference proof template; this file records the precise Q1 extension and its only remaining sign dependency.
