# Signed optical curvature comparison on the bridge interval

## 1. Result

The complete optical bridge is now certified by endpoint-specific signed jet bounds:
\[
\boxed{\mathcal R(t)<-256.1658530,\quad 1/6400\le t\le t_X,}
\]
\[
\boxed{\mathcal R(t)<-445.3382252,\quad t_X\le t\le1/256,}
\]
where
\[
t_X=\frac{\beta_X}{16}=\frac{49}{30976}.
\]
The two intervals use different estimates for the X endpoint, with the split exactly matching the certified saddle domains.

## 2. Curvature identity and scaled jets

Write the endpoint CDF as
\[
F_\theta(t)=F_{\theta,0}(t)(1+W_\theta(t)),\qquad
\ell_\theta=\log(1+W_\theta).
\]
Set
\[
A_\theta=\beta_\theta\ell_\theta'=u_\theta^2t\ell_\theta',\quad
Q_{2,\theta}=t^2\ell_\theta'',\quad
Q_{3,\theta}=t^3\ell_\theta'''.
\]
For
\[
z_\theta=-\frac{t}{2\beta_\theta}
+\frac{\lambda_\theta t^2}{\beta_\theta}
+\frac{t^2\ell_\theta'}{\beta_\theta},
\]
one has
\[
\phi_\theta=(\log(1+z_\theta))''
=\frac{z_\theta''}{1+z_\theta}
-\left(\frac{z_\theta'}{1+z_\theta}\right)^2,
\]
and the exact scaled second-derivative identity
\[
\boxed{\beta_\theta^2z_\theta''
=2\lambda_\theta\beta_\theta+2A_\theta
+u_\theta^2(4Q_{2,\theta}+Q_{3,\theta}).}
\]
The target remainder is \(\mathcal R=\phi_T-\phi_X\).

## 3. Inverse-Laplace coefficient and derivative bounds

The non-reflected optical main path has
\[
W_{\theta,\mathrm{main}}=\sum_{n\ge1}c_n(\theta)r_n(t),
\]
with endpoint-specific rational interval enclosures for \(c_1,\ldots,c_{16}\) and the Cauchy tail \(|c_n|\le9\,8^n\). The positive inverse-Laplace representation gives
\[
t^k|r_n^{(k)}(t)|\le
\left(\frac{\sqrt{\beta_\theta}}{u_\theta^2}\right)^n C_{n,k}.
\]
The exact \(C_{n,k}\) are summed with a tail ratio below \(0.182\). The complete reflected CDF jets at \(u=4\), after adding the first-reflection family, all higher powers of \(n_1\), and the remaining transmission paths, are bounded by
\[
(|W_0|,|W_1|,|W_2|,|W_3|)
<(0.000046778,0.000059374,0.000187107,0.001216124),
\]
where \(W_k=t^kW^{(k)}\). The reflection scaling uses the shortest path \(L_1=5/33\) and \(d_\theta\le1/2\), hence
\[
z_0=16\left[\left(1+\frac{L_1}{1/2}\right)^2-1\right]
=16\left[\left(1+\frac{10}{33}\right)^2-1\right]=\frac{12160}{1089}>8.
\]
For \(k\le3\), the envelope \(z^{k+2}(z+1)^3e^{-z}\) decreases for \(z\ge z_0\). This propagates the reflected jet bounds with the required \(u^{-4}\) decay.

## 4. Signed inverse-Laplace derivative structure

For \(Z\sim\Gamma(n/2,1)\),
\[
r_n(t)=\frac{(t/\sqrt\beta)^n}{\Gamma(n/2)}
\mathbb E\left[(1+tZ/\beta)^{-(n+1)/2}\right].
\]
Differentiation gives the following sign facts:

- \(r_n'>0\) for \(n\le16\) and \(u\ge4\), since
  \[
  \frac{r_n'}{r_n}\ge\frac{n}{\beta}\left(u^2-\frac{n+1}{4}\right)>0.
  \]
- \(r_n''>0\) for all \(n\ge2\). For \(n\ge3\), the exact polynomial is
  \[
  P_{n,2}(y)=n(n-1)+n(n-3)y+\frac{(n-1)(n-3)}4y^2,
  \]
  whose coefficients are nonnegative. For \(n=2\), the Gamma(1,1) integral with \(P_{2,2}=2-2y-y^2/4\) is positive: the contribution from \(Z\le8\) is at least \(5(1-e^{-8})/27\), while the negative tail is bounded by \(2e^{-14}\). Exact Taylor lower bounds give a net lower bound greater than \(0.184998\).
- \(r_n'''>0\) for \(n\ge5\), because the coefficients of
  \[
  P_{n,3}(y)=n(n-1)(n-2)
  +\frac32n(n-1)(n-5)y
  +\frac34n(n-3)(n-5)y^2
  +\frac18(n-1)(n-3)(n-5)y^3
  \]
  are nonnegative. The cases \(n=2,3,4\) are enclosed absolutely.
- \(r_1'>0\), \(r_1''<0\), and \(r_1'''>0\) follow directly from the Gamma(1/2,1) representation. The degree-15 Taylor lower bound for \((1+y)^{-2}\) preserves the sign of the first logarithmic jet.

These sign facts allow positive and negative transfer coefficients to be summed separately in \(W_2\) and \(W_3\), retaining the leading cancellations.

## 5. Endpoint signed jet bounds

The endpoint-specific signed first-logarithmic-jet intervals are:
\[
A_X\in(-0.177814608,-0.117405336),\quad u_X\ge4,
\]
\[
A_T\in(-1.071047973,-0.892192595),\quad u_T\ge44/7,
\]
\[
A_T\in(-1.076428381,-0.827195122),\quad u_T\ge4.
\]
At \(u=4\), the signed second- and third-logarithmic-jet bounds are:

| Endpoint | \(Q_2\) lower | \(Q_2\) upper | \(Q_3\) lower | \(Q_3\) upper |
|---|---:|---:|---:|---:|
| X, \(\theta=0\) | -0.003283713 | 0.000818224 | -0.002845205 | 0.002697785 |
| T, \(\theta=1\) | -0.002057974 | 0.009383511 | -0.008870067 | 0.006879181 |

All four jets scale with at least \((4/u)^4\) on \(u\ge4\). The T early interval uses the sharper lower saddle bound \(u_T\ge44/7\).

## 6. X curvature lower bound on the double-optical interval

For \(x_X=1/u_X^2\in[121/19600,1/16]\), the endpoint bounds imply
\[
\beta_X^2 z_X''>0.4495195132,
\qquad |z_X'|<19.584358885,
\qquad |z_X|<0.034016522.
\]
Consequently
\[
\boxed{\phi_X=(\log(1+z_X))''>267.6047658.}
\]

## 7. T curvature upper bounds and total comparison

On the early optical interval, \(u_T\ge44/7\), and
\[
\boxed{\phi_T<11.43891282.}
\]
Therefore
\[
\boxed{\mathcal R=\phi_T-\phi_X<-256.1658530.}
\]
On the mixed interval, \(u_T\ge4\), and
\[
\boxed{\phi_T<167.2249348.}
\]
The independently completed X continuous cover gives
\[
\phi_X>612.56316\quad
\left(\frac{49}{30976}\le t\le\frac1{256}\right),
\]
so
\[
\boxed{\mathcal R<-445.3382252.}
\]
Thus the entire bridge is certified:
\[
\boxed{\mathcal R(t)<0,\qquad 1/6400\le t\le1/256.}
\]

## 8. Scope and remaining interval

Combining with the optical-origin certificate
\[
\mathcal R(t)<-798.56,\qquad0<t\le1/6400,
\]
now closes
\[
\boxed{\mathcal R(t)<0,\qquad0<t\le1/256.}
\]
The interval \((1/256,0.114]\) and the threshold neighborhood still require a fresh executable continuous certificate. The older compact-cover PASS output is superseded because its corrected natural-interval driver did not complete; it is not used in this result. No full positive-domain theorem is claimed here.

## 9. Runtime and reproducibility

- ChatGPT Linux container; Python 3.13.5; AMD EPYC 9V74 80-Core Processor.
- Exact rational arithmetic (`fractions.Fraction`); 80-digit Decimal rendering.
- GPU unused; no spectral roots or residues recomputed.
- Source, input, output and provenance are stored alongside this report.