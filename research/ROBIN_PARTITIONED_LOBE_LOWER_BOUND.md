# Partitioned lobe lower bound for the Robin two-band bridge

## 1. Purpose

The root-free two-band estimate in the existing analytic proof is exact but its one-anchor version is too coarse near the left endpoint: it uses only \(Q_{\rho_3,\theta}\) to lower-bound the entire second band and uses \(Q_{\rho_2,\theta}\) to lower-bound the entire first band. The exact lobe monotonicity permits a sharper bound by partitioning the bands and retaining several left-endpoint curvature values. No band quadrature is needed.

The domain is the remaining curved strip
\[
t_0<t<t_e(\theta),\qquad t_0=0.01103,\quad 0\le\theta\le1.
\]
The already certified results available here are:
\[
Q_{\rho_2,\theta}(t_e(\theta))=0,\quad
Q_{\rho_2,\theta}<0\ (t<t_e(\theta)),
\]
\[
Q_{\rho_3,\theta}(t)>0,\qquad
\lambda_\theta(t_0)<10.8227109726895<11,
\]
and
\[
2.9\le e_\theta(s)\le3.2\quad(0<s\le0.025).
\]

## 2. Exact partitioned lobe lemma

Let \(H_{\theta,t}\) have its certified unique positive-to-negative crossing at \(x_0\), and set
\[
\delta=t-x_0.
\]
Define
\[
G_{\theta,t}(u)=e^{-ux_0}\int_0^t e^{ux}H_{\theta,t}(x)\,dx.
\]
The two-lobe sign pattern gives
\[
G_{\theta,t}'(u)
=\int_0^t(x-x_0)e^{u(x-x_0)}H_{\theta,t}(x)\,dx<0.
\]
Since
\[
\frac{Q_{u,\theta}(t)}u=-e^{-u\delta}G_{\theta,t}(u),
\]
for any \(a<b\) with \(Q_{a,\theta}(t)>0\),
\[
\boxed{
\int_a^b\frac{Q_{u,\theta}(t)}u\,du
\ge
\frac{Q_{a,\theta}(t)}{a\delta}
\left(1-e^{-(b-a)\delta}\right).
}
\tag{2.1}
\]
For the first band, if \(Q_{\rho_2,\theta}(t)<0\), then monotonicity of \(G\) gives for every \(b\in[\rho_2,\sigma_2]\)
\[
\boxed{
\int_{\rho_2}^{b}\frac{Q_{u,\theta}(t)}u\,du
\ge
-\frac{[-Q_{\rho_2,\theta}(t)]}{\rho_2\delta}
\left(1-e^{-(b-\rho_2)\delta}\right).
}
\tag{2.2}
\]
If in addition \(Q_{b,\theta}(t)>0\), the single-crossing property in \(u\) gives \(Q_{u,\theta}(t)>0\) for every \(u\ge b\). The rest of the first band and every band from the second spectral interval onward are then nonnegative.

More generally, choose a partition
\[
\rho_3=a_0<a_1<\cdots<a_N=\sigma_3.
\]
Since \(Q_{\rho_3,\theta}>0\), the tilt lemma gives \(Q_{a_i,\theta}>0\) at every left endpoint. Summing (2.1),
\[
\boxed{
B_3(\theta,t)\ge
\sum_{i=0}^{N-1}
\frac{Q_{a_i,\theta}(t)}{a_i\delta}
\left(1-e^{-(a_{i+1}-a_i)\delta}\right).
}
\tag{2.3}
\]
This is a finite sum of pointwise spectral-edge curvatures; it replaces the full second-band integral.

## 3. Eliminate the moving crossing using the two-sided elasticity certificate

The exact root-location lemma gives
\[
\delta\ge d_{11}t,\qquad
d_{11}=1-r_{11},
\]
where \(r_{11}\) is the unique solution of
\[
\frac{(r^{-29/10}-1)(11/5)^2}
{(r^{-11/5}-1)^2}=11.
\]
Numerically,
\[
r_{11}=0.8004954257708927537\ldots,\qquad
d_{11}=0.1995045742291072463\ldots.
\]
The proof uses the implicit equation and an outward rational enclosure of \(d_{11}\).

For \(w>0\), the function
\[
\delta\longmapsto\frac{1-e^{-w\delta}}{\delta}
\]
is strictly decreasing. Thus the positive terms in (2.3) are bounded below by setting \(\delta=t\), while the negative term in (2.2) is bounded below by setting \(\delta=d_{11}t\).

Choose a first-band cutoff \(b_*\in[\rho_2,\sigma_2]\) with a certified \(Q_{b_*,\theta}(t)>0\). The first-band remainder \(u\ge b_*\) is then nonnegative. Combining (2.2) and (2.3) gives the root-free finite lower bound
\[
\boxed{
\begin{aligned}
J_\theta''(t)\ge\mathcal P(\theta,t):={}&
\sum_{i=0}^{N-1}
\frac{Q_{a_i,\theta}(t)}{a_i t}
\left(1-e^{-(a_{i+1}-a_i)t}\right)\\
&-\frac{[-Q_{\rho_2,\theta}(t)]_+}
{\rho_2d_{11}t}
\left(1-e^{-(b_*-\rho_2)d_{11}t}\right).
\end{aligned}
}
\tag{3.1}
\]
The infinite tail is nonnegative by the already proved single-crossing tilt theorem. Hence \(\mathcal P>0\) is sufficient for positivity of the complete continuous Robin spectral integral.

If no convenient \(b_*\) with \(Q_{b_*}>0\) is available inside the first band, use \(b_*=\sigma_2\) and retain the full first-band negative bound. This is weaker but remains valid.

## 4. Why this improves the one-anchor estimate

The one-anchor estimate replaces the whole second band by
\[
\frac{Q_{\rho_3,\theta}}{\rho_3t}
(1-e^{-(\sigma_3-\rho_3)t}).
\]
The partitioned estimate replaces this by a left Riemann-type lower sum whose \(i\)-th term uses the actual increasing-in-\(u\) curvature scale \(Q_{a_i,\theta}/a_i\) and only the local width \(a_{i+1}-a_i\). The first band is likewise truncated at the first certified positive edge \(b_*\), rather than charging its entire width as negative.

The improvement is rigorous because each interval contribution is bounded separately by the exact monotonicity of \(G_{\theta,t}\); it is not a quadrature approximation to \(B_2+B_3\).

## 5. Fixed computational acceptance plan

Use the already frozen characteristic-root intervals and transfer factors. Do not recompute spectral roots or residues.

1. Reuse the interval enclosures for \(\rho_2,\sigma_2,\rho_3,\sigma_3\). Choose a modest fixed partition of the third band, initially \(N=8\), with rational partition points enclosed outward.
2. Evaluate \(Q_{a_i,\theta}(t)\) on the full curved wedge \(t_0\le t\le t_e(\theta)\), \(0\le\theta\le1\), with the corrected Arb moment engine. The existing first-edge engine can be parameterized by the spectral rate \(a_i\); all common CDF moments and transfer factors are reused.
3. Search only within the first band for a single fixed \(b_*\) with a uniform positive lower bound for \(Q_{b_*,\theta}(t)\). If none is found, set \(b_*=\sigma_2\).
4. Enclose \(\mathcal P(\theta,t)\) by outward interval arithmetic on the curved wedge. Accept only if its lower endpoint is strictly positive on every terminal box.
5. Archive source, exact inputs, native output, source/input hashes, runtime and hardware.

The fixed acceptance threshold is \(\inf\mathcal P>0\). If the first \(N=8\) partition fails only through interval width, bisect the spectral partition; do not add unrelated criteria.

## 6. Current status

The analytic partitioned lower bound (2.1)–(3.1) is established. It turns the remaining infinite spectral problem into a finite set of pointwise edge-curvature enclosures and one scalar margin. The required all-\(\theta\), curved-time Arb calculation has not yet been run. The existing \(\theta=1\) finite-mode band scans are used only to guide partition selection, not as proof inputs.

The first-spectral-edge continuation theorem, third-edge positivity theorem, two-sided elasticity theorem, and short-time Brascamp–Lieb theorem remain independently closed in their stated domains.
