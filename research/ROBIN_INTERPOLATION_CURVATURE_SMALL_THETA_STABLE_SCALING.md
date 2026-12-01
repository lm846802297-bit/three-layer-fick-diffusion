# Small-interpolation asymptotics of the Robin curvature switch

## 1. Lévy exponent at high frequency

For the fixed Robin benchmark,
\[
\Pi_Z(x)=\frac{\delta}{2\sqrt\pi}x^{-3/2}+O(x^{-1}),
\qquad x\downarrow0,
\]
where the optical-length gap is
\[
\delta=\ell_R-\ell_L=\frac12-\frac7{22}=\frac2{11}.
\]
The subordinator Laplace exponent
\[
\phi_Z(s)=\int_0^\infty(1-e^{-sx})\Pi_Z(x)\,dx
\]
therefore satisfies
\[
\boxed{\phi_Z(s)=\delta\sqrt{s}+O(\log s),\qquad s\to\infty,}
\tag{1.1}
\]
in every closed sector \(|\arg s|\le\pi/2-\varepsilon\). The leading term follows from
\[
\frac{\delta}{2\sqrt\pi}
\int_0^\infty(1-e^{-sx})x^{-3/2}\,dx
=\delta\sqrt{s}.
\]
The \(O(x^{-1})\) remainder contributes at most logarithmically.

The interpolation \(Z_\theta\) has Laplace transform
\[
\mathbb E e^{-sZ_\theta}=e^{-\theta\phi_Z(s)}.
\]

## 2. Stable scaling limit as \(\theta\downarrow0\)

Define the rescaled random variable
\[
Y_\theta=\frac{Z_\theta}{\theta^2}.
\]
For every \(s>0\),
\[
\mathbb E e^{-sY_\theta}
=\exp\{-\theta\phi_Z(s/\theta^2)\}
\longrightarrow e^{-\delta\sqrt{s}},
\tag{2.1}
\]
because
\[
\theta\phi_Z(s/\theta^2)
=\delta\sqrt{s}+O(\theta|\log\theta|+\theta|\log s|).
\]
Thus \(Y_\theta\) converges in distribution to the positive \(1/2\)-stable law with Laplace transform \(e^{-\delta\sqrt{s}}\).

Its density is explicit:
\[
\boxed{
g_\delta(\tau)
=\frac{\delta}{2\sqrt\pi}\tau^{-3/2}
\exp\!\left(-\frac{\delta^2}{4\tau}\right),
\qquad \tau>0.
}
\tag{2.2}
\]

### Derivative convergence

For curvature, weak convergence alone is insufficient. The needed strengthening is local \(C^3\) convergence of the densities
\[
g_\theta(\tau):=\theta^2f_{Z_\theta}(\theta^2\tau)
\longrightarrow g_\delta(\tau).
\tag{2.3}
\]
A direct Fourier-inversion route is available. The characteristic functions are
\[
\chi_\theta(\xi)
=\exp\{-\theta\phi_Z(-i\xi/\theta^2)\}.
\]
The sectorial form of (1.1) gives, for sufficiently small \(\theta\) and large \(|\xi|\),
\[
|\chi_\theta(\xi)|\le e^{-c\sqrt{|\xi|}}
\]
with a constant \(c>0\) independent of \(\theta\). The same bound multiplied by any fixed power \(|\xi|^k\) is integrable. Dominated Fourier inversion therefore gives uniform convergence of the densities and their first three derivatives on compact \(\tau\)-intervals. This is the precise regularity input needed below.

The sectorial estimate and the Fourier domination should be inserted as a short explicit lemma from the Robin transfer-matrix expansion in the final proof; the distributional limit (2.1) alone is not used to infer derivative convergence.

## 3. Limiting curvature profile

Let
\[
C_\theta(t)=-(\log f_{Z_\theta}(t))''.
\]
Since
\[
g_\theta(\tau)=\theta^2f_{Z_\theta}(\theta^2\tau),
\]
we have the exact scaling identity
\[
\theta^4C_\theta(\theta^2\tau)
=-(\log g_\theta(\tau))''.
\tag{3.1}
\]
Using the \(C^2\) consequence of (2.3),
\[
\theta^4C_\theta(\theta^2\tau)
\longrightarrow
-(\log g_\delta(\tau))''.
\]
Now
\[
\log g_\delta(\tau)
=\mathrm{const}-\frac32\log\tau-\frac{\delta^2}{4\tau},
\]
so
\[
\boxed{
C_{1/2}(\tau):=-(\log g_\delta)''(\tau)
=\frac{\delta^2-3\tau}{2\tau^3}.
}
\tag{3.2}
\]
The limiting profile has exactly one simple zero:
\[
\boxed{\tau_*=\frac{\delta^2}{3}.}
\tag{3.3}
\]
At the zero,
\[
C_{1/2}'(\tau_*)
=-\frac{\delta^2}{2\tau_*^4}<0.
\tag{3.4}
\]

Consequently, for every fixed pair
\[
0<\tau_-<\frac{\delta^2}{3}<\tau_+,
\]
the signs are, for all sufficiently small \(\theta\),
\[
C_\theta(\theta^2\tau_-)>0,\qquad
C_\theta(\theta^2\tau_+)<0.
\tag{3.5}
\]
Thus at least one curvature zero lies between these two scaled times.

Moreover, \(C^3\) convergence in (2.3) gives \(C^1\) convergence of the scaled curvature. By (3.4), there is a fixed neighborhood of \(\tau_*\) in which the scaled curvature is strictly decreasing for all sufficiently small \(\theta\). Hence there is exactly one zero in that neighborhood, with
\[
\boxed{
z_\theta^{\mathrm{loc}}
=\theta^2\left(\frac{\delta^2}{3}+o(1)\right),
\qquad \theta\downarrow0.
}
\tag{3.6}
\]

For the present geometry,
\[
\delta=\frac2{11},\qquad
\boxed{
z_\theta^{\mathrm{loc}}
=\frac4{363}\theta^2+o(\theta^2).
}
\tag{3.7}
\]

This is a local unique-zero branch. It does not by itself exclude additional curvature zeros outside the scaled neighborhood.

## 4. Fixed-time small-\(\theta\) curvature

At every fixed \(t>0\), the one-large-jump limit gives
\[
\frac{f_{Z_\theta}(t)}{\theta}\longrightarrow\Pi_Z(t),
\]
with the corresponding first two \(t\)-derivatives, provided the differentiated density limit is justified by the same Lévy-generator/contour estimates. Hence
\[
C_\theta(t)\longrightarrow-(\log\Pi_Z(t))''.
\]
The spectral representation
\[
\Pi_Z(t)=\int_{\rho_2}^\infty e^{-ut}m(u)\,du,
\qquad m(u)\ge0,
\]
gives
\[
(\log\Pi_Z(t))''
=\operatorname{Var}_{\nu_t}(U)>0,
\qquad
\nu_t(du)=\frac{m(u)e^{-ut}}{\Pi_Z(t)}\,du.
\]
Therefore
\[
\boxed{
C_\theta(t)\longrightarrow
-\operatorname{Var}_{\nu_t}(U)<0
\quad\text{for every fixed }t>0.
}
\tag{4.1}
\]
The convergence is uniform on compact subsets of \((0,\infty)\) once the differentiated one-large-jump limit is established. Thus, for any \(0<a<b<\infty\), \(C_\theta<0\) on \([a,b]\) for all sufficiently small \(\theta\).

Equations (3.7) and (4.1) show that the positive-curvature region collapses toward the optical endpoint as \(\theta\downarrow0\). They also explain why a fixed time grid is poorly conditioned for small \(\theta\): the relevant zero is on the scale \(t\asymp\theta^2\).

## 5. Literature and reusable method

The stable scaling is the standard domain-of-attraction mechanism for subordinators whose Laplace exponent is regularly varying at infinity with index \(1/2\). A useful density-level reference is:

- T. Grzywny, Ł. Leżaj and B. Trojan, “Transition densities of subordinators of positive order,” *Journal of the Institute of Mathematics of Jussieu* **22** (2023), 1119–1179, DOI [10.1017/S1474748021000360](https://doi.org/10.1017/S1474748021000360).

Their results establish density existence, asymptotics and two-sided estimates under scaling assumptions on the Laplace exponent. The present Robin application additionally needs derivative convergence in the rescaled variable; the Fourier domination above is the model-specific route to that strengthening.

## 6. Consequence for the uniform curvature-switch problem

The full one-zero theorem for all \(0<\theta\le1\) remains open. The small-\(\theta\) problem is now sharply localized:

1. Prove the sectorial transfer-matrix estimate needed for the \(C^3_{\mathrm{loc}}\) stable density limit.
2. Obtain a uniform negative-curvature bound in the mesoscopic overlap region \(\theta^2\ll t\ll1\), joining the stable scaling region to the fixed-time one-large-jump region.
3. On any remaining compact parameter strip \(\theta\in[\theta_0,1]\), use the existing \(\theta=1\) curvature certificate as the endpoint and certify the continuous parameter dependence without recomputing the Robin spectrum.

The asymptotic root law (3.7) is the new analytic anchor. It supplies the correct \(\theta\)-dependent time scale and a simple limiting crossing, while leaving the global exclusion of extra zeros as the explicit remaining task.
