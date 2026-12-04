# Final capture-rate curvature: componentwise reduction

## 1. Exact decomposition

On the positive domain \(0<t<t_\star\), write
\[
r(t)=C_0\frac{F_T(t)}{F_X(t)}
\frac{h_T(t)-\alpha}{h_X(t)+\beta},
\qquad
\alpha=c-a,\quad \beta=b-c.
\]
Then
\[
(\log r)''=-\Delta+\mathcal R,\qquad
\Delta=h_X'-h_T',
\]
and
\[
\mathcal R=
\underbrace{\frac{h_T''}{h_T-\alpha}
-\frac{(h_T')^2}{(h_T-\alpha)^2}}_{R_T}
+
\underbrace{-\frac{h_X''}{h_X+\beta}
+\frac{(h_X')^2}{(h_X+\beta)^2}}_{R_X}.
\]
Equivalently,
\[
R_T=(\log(h_T-\alpha))'',\qquad
R_X=-(\log(h_X+\beta))''.
\]

Put \(A_\theta=-h_\theta'>0\) and \(e_\theta=t h_\theta''/A_\theta\). Then the two components have the exact forms
\[
\boxed{
R_T=\frac{A_T}{(h_T-\alpha)^2}
\left(\frac{e_T(h_T-\alpha)}{t}-A_T\right),
}
\]
\[
\boxed{
R_X=\frac{A_X}{(h_X+\beta)^2}
\left(A_X-\frac{e_X(h_X+\beta)}{t}\right).
}
\]
Thus
\[
R_X<0
\iff e_X>\frac{tA_X}{h_X+\beta},
\]
and
\[
R_T<0
\iff e_T<\frac{tA_T}{h_T-\alpha}.
\]

This is the preferred final-curvature reduction. It isolates the two mechanisms: convexity of the shifted X reverse hazard, and concavity of the shifted T reverse hazard.

## 2. Corrected CDF point diagnostics

Using the corrected CDF transfer \(R_\theta=R_XR_Z^\theta\), the mpmath.iv 60-digit point checker gives the following component values. The raw-moment radius \(1.3\times10^{-10}\) is inherited from the archived contour setup; its alias/tail derivation was not rerun in this execution. These are point diagnostics only.

| \(t\) | \(R_T\) | \(R_X\) | \(\mathcal R=R_T+R_X\) |
|---:|---:|---:|---:|
| 0.025 | 3074.2215 | -3336.8346 | -262.6130 |
| 0.040 | 934.9957 | -1291.8896 | -356.8938 |
| 0.060 | 115.5003 | -610.8587 | -495.3584 |
| 0.065 | 0.0052 | -533.4329 | -533.4278 |
| 0.070 | -112.4459 | -469.3956 | -581.8415 |
| 0.080 | -407.6325 | -365.1117 | -772.7442 |
| 0.100 | -3754.9502 | -211.3052 | -3966.2554 |
| 0.110 | -36158.1378 | -155.7922 | -36313.9300 |

The sign change of \(R_T\) is isolated by point interval bisection:
\[
t_{R_T=0}\in(0.065000228882,\,0.065000236511).
\]
The interval root bracket uses the same inherited raw-moment radius, so it is a diagnostic bracket pending a fresh contour-error derivation.

## 3. Efficient proof split

The point structure suggests the following proof architecture:

1. On the initial compact segment, where \(R_T\) can be positive, prove the direct dominance inequality
   \[
   R_T<-R_X.
   \]
   This is the only region where cancellation between the two components is needed.

2. After the unique zero of \(R_T\), prove separately
   \[
   R_T\le0,\qquad R_X<0.
   \]
   Then \(\mathcal R<0\) follows without comparing magnitudes.

3. Use the already derived optical-origin and threshold asymptotics to close the two endpoint neighborhoods.

The exact compact acceptance condition remains \(\mathcal R<\Delta\); proving \(\mathcal R<0\) is the stronger preferred route.

## 4. What remains to prove

The following are the precise mathematical targets:

- Establish \(R_X<0\), equivalently
  \[
  h_X''(h_X+\beta)>(h_X')^2,
  \]
  on the relevant compact interval. This is log-convexity of \(h_X+\beta\).

- Establish a single sign change of \(R_T=(\log(h_T-\alpha))''\), or use a direct continuous cover to bound \(R_T+R_X\).

- On the initial segment, certify \(R_T<-R_X\) with a continuous interval cover.

The 13-point negative-curvature diagnostics and the isolated \(R_T\) root bracket are useful for selecting subdivisions, but they are not continuous proofs. No final capture-rate unimodality theorem is claimed in this note.
