# Weighted stable-limit convergence for the curvature zero-motion integral

## 1. Exact scaled representation

Let \(z_\theta\) be a simple curvature zero and put
\[
\bar z_\theta=\frac{z_\theta}{\theta^2},\qquad
g_\theta(\tau)=\theta^2f_\theta(\theta^2\tau),
\]
\[
\bar\Pi_\theta(y)=\theta^3\Pi_Z(\theta^2y),\qquad
\bar q_\theta(\tau)=\theta^2q_\theta(\theta^2\tau),
\qquad
\bar M_\theta(y)=\theta^2M_\Pi(\theta^2y).
\]
The exact zero-motion identity is
\[
\partial_\theta C_\theta(z_\theta)
=\int_0^{z_\theta}
\frac{f_\theta(z_\theta-x)}{f_\theta(z_\theta)}
\Pi_Z(x)
[q_\theta(z_\theta-x)-q_\theta(z_\theta)]
[q_\theta(z_\theta)+M_\Pi(x)]dx.
\]
Changing variables \(x=\theta^2y\) gives
\[
\boxed{
\begin{aligned}
\theta^5\partial_\theta C_\theta(z_\theta)
=\int_0^{\bar z_\theta}
&\frac{g_\theta(\bar z_\theta-y)}{g_\theta(\bar z_\theta)}
\bar\Pi_\theta(y)\\
&\times[\bar q_\theta(\bar z_\theta-y)-\bar q_\theta(\bar z_\theta)]
[\bar q_\theta(\bar z_\theta)+\bar M_\theta(y)]dy.
\end{aligned}
}
\tag{1.1}
\]
No approximation has been used in (1.1).

## 2. Pointwise stable limit

The established stable scaling predicts
\[
\bar z_\theta\to\tau_*=\frac{\delta^2}{3},
\]
\[
g_\theta(\tau)\to
g_\delta(\tau)=\frac{\delta}{2\sqrt\pi}\tau^{-3/2}
e^{-\delta^2/(4\tau)}
\]
locally in \(C^3((0,\infty))\). Also
\[
\bar\Pi_\theta(y)\to
\Pi_\delta(y)=\frac{\delta}{2\sqrt\pi}y^{-3/2},
\]
and
\[
\bar M_\theta(y)\to\frac{3}{2y}.
\]
Therefore the integrand in (1.1) converges pointwise on \(0<y<\tau_*\) to the stable zero-motion integrand. The exact stable calculation in the companion note gives
\[
\int_0^{\tau_*}\mathcal K_\delta(y)dy
=\frac{27}{\delta^4}.
\]

Pointwise convergence alone is insufficient because both endpoints of the integration interval are singular. The following endpoint envelopes are sufficient for dominated convergence.

## 3. Sufficient uniform envelopes at the left endpoint

Choose \(0<\varepsilon<\tau_*/3\). It is sufficient to prove, uniformly for small \(\theta\) and \(0<y\le\varepsilon\),
\[
\bar\Pi_\theta(y)\le C y^{-3/2},\qquad
\bar M_\theta(y)\le C y^{-1},
\tag{3.1}
\]
and
\[
\left|
\bar q_\theta(\bar z_\theta-y)
-\bar q_\theta(\bar z_\theta)
\right|\le C y^2,
\qquad
\left|\bar q_\theta(\bar z_\theta)\right|\le C.
\tag{3.2}
\]
The quadratic difference in (3.2) follows from
\(\bar q_\theta'(\bar z_\theta)=0\) and a uniform bound on
\(\bar q_\theta''\) near \(\tau_*\).

Since \(g_\theta(\bar z_\theta)\) stays bounded away from zero and the numerator is bounded on this compact neighborhood, (3.1)–(3.2) dominate the scaled integrand by
\[
C y^{-3/2}\,y^2\,y^{-1}=C y^{-1/2},
\]
which is integrable at zero.

The spectral Weyl envelope \(m(u)\le a\sqrt u+b\) supplies the upper bound for \(\bar\Pi_\theta\). A matching lower Weyl envelope \(m(u)\ge a_-\sqrt u-b_-\) for sufficiently large \(u\) supplies the denominator bound needed for \(\bar M_\theta\le C/y\).

## 4. Sufficient uniform envelopes at the right optical endpoint

Let \(\tau=\bar z_\theta-y\downarrow0\). It is sufficient to establish, uniformly for small \(\theta\),
\[
g_\theta(\tau)\le C\tau^{-3/2}e^{-c_0/\tau},
\tag{4.1}
\]
\[
|\bar q_\theta(\tau)|\le C(1+\tau^{-2}),
\tag{4.2}
\]
and, for \(y\) in a fixed neighborhood of \(\tau_*\),
\[
\bar\Pi_\theta(y)+\bar M_\theta(y)\le C.
\tag{4.3}
\]
The denominator \(g_\theta(\bar z_\theta)\) is bounded away from zero. Equations (4.1)–(4.3) dominate the scaled integrand near \(y=\bar z_\theta\) by
\[
C\tau^{-3/2}(1+\tau^{-2})^2e^{-c_0/\tau},
\]
which is integrable at zero.

The optical transfer-matrix representation gives the exponential factor in (4.1). The differentiated transfer estimate must be uniform in the scaled parameter to justify (4.2).

## 5. Conditional theorem

**Theorem.** Suppose:
1. \(\bar z_\theta\to\tau_*=\delta^2/3\);
2. \(g_\theta\to g_\delta\) locally in \(C^3((0,\infty))\);
3. \(\bar\Pi_\theta\to\Pi_\delta\) and \(\bar M_\theta\to3/(2y)\) locally uniformly on \(y>0\);
4. the left-endpoint envelopes (3.1)–(3.2) and right-endpoint envelopes (4.1)–(4.3) hold uniformly.

Then dominated convergence in (1.1) yields
\[
\boxed{
\lim_{\theta\downarrow0}
\theta^5\partial_\theta C_\theta(z_\theta)
=\frac{27}{\delta^4}>0.
}
\tag{5.1}
\]
Consequently, there exists \(\theta_0>0\) such that
\[
\partial_\theta C_\theta(z_\theta)>0,\qquad
z_\theta'>0,\qquad 0<\theta<\theta_0,
\]
for the simple zero branch near \(z_\theta\sim\theta^2\delta^2/3\).

## 6. Precise remaining analytic work

The stable limiting integral and the pointwise convergence are already explicit. The only missing step for (5.1) is a uniform endpoint majorant:
- a lower Weyl envelope for \(m(u)\), to control \(\bar M_\theta\);
- a differentiated optical transfer bound uniform under \(t=\theta^2\tau\), to control \(g_\theta\) and \(\bar q_\theta\) near \(\tau=0\);
- a uniform second derivative bound for \(\bar q_\theta\) near \(\tau_*\), to obtain the \(y^2\) cancellation at the left endpoint.

These are finite analytic estimates. No additional spectral roots or time-grid scans are required.

## 7. Status

Established:
- the exact scaling identity (1.1);
- the pointwise stable limit of its integrand away from the endpoints;
- the exact limiting integral \(27/\delta^4\);
- explicit sufficient endpoint envelopes for dominated convergence.

Not yet established:
- the uniform left/right endpoint envelopes for the full Robin family;
- therefore the full Robin conclusion (5.1) remains conditional.

No numerical calculation or spectrum recomputation was performed.
