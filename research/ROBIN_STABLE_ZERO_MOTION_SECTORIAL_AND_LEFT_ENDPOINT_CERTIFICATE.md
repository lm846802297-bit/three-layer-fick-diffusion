# Uniform sectorial transfer estimate and left-endpoint domination for the stable zero-motion limit

## 1. Exact scaled Laplace transform

Let \(\Phi_Z(s)=\mathbb E e^{-sZ_1}\). The interpolated density satisfies
\[
\widehat f_{Z_\theta}(s)=\Phi_Z(s)^\theta.
\]
For \(g_\theta(\tau)=\theta^2 f_{Z_\theta}(\theta^2\tau)\), its Laplace transform is exactly
\[
\boxed{\widehat g_\theta(s)=\Phi_Z(s/\theta^2)^\theta.}
\tag{1.1}
\]

The archived transfer-matrix factorization is
\[
\Phi_Z(s)=K e^{-\delta q}H(q)\frac{N_L(q)}{N_R(q)},
\qquad q=\sqrt{s-c},
\]
where \(\delta=2/11\), \(K>0\), \(H(q)\to1\), and the reflection factors approach one exponentially in \(\Re q\).

Substituting \(s/\theta^2\) gives
\[
q_\theta(s)=\frac1\theta\sqrt{s-c\theta^2}.
\]
Consequently,
\[
\begin{aligned}
\log\widehat g_\theta(s)
={}&\theta\log K-\delta\sqrt{s-c\theta^2}\\
&+\theta\log H\!\left(\frac{\sqrt{s-c\theta^2}}{\theta}\right)\\
&+\theta\log\frac{N_L(q_\theta(s))}{N_R(q_\theta(s))}.
\end{aligned}
\tag{1.2}
\]

Since \(H(q)=1+O(q^{-1})\), and the reflection factors differ from one exponentially in \(\Re q\), the transfer formula yields, uniformly for \(0<\theta\le\theta_0\) and \(|s|\ge S_0\) in a fixed closed sector \(|\arg s|\le\pi/2+\varepsilon\),
\[
\boxed{
\log\widehat g_\theta(s)
=-\delta\sqrt{s}
+O(\theta)+O(\theta^2|s|^{-1/2})
+O\!\left(\theta e^{-c_1\sqrt{|s|}/\theta}\right).
}
\tag{1.3}
\]
The logarithm is continued from the positive real axis; for sufficiently large \(|s|\), all factors \(H,N_L,N_R\) lie in a disk around one that excludes zero.

Along the Fourier axis \(s=-i\xi\), \(\Re\sqrt{-i\xi}=\sqrt{|\xi|/2}\). After increasing \(S_0\) and decreasing \(\theta_0\) if necessary, (1.3) implies
\[
\boxed{
|\widehat g_\theta(-i\xi)|
\le C e^{-c_2\sqrt{|\xi|}},
\qquad |\xi|\ge S_0,\quad0<\theta\le\theta_0.
}
\tag{1.4}
\]

## 2. Derivative convergence of the stable-scaled density

For fixed \(\xi\),
\[
\widehat g_\theta(-i\xi)\longrightarrow e^{-\delta\sqrt{-i\xi}},
\]
the characteristic function of
\[
g_\delta(\tau)=\frac{\delta}{2\sqrt\pi}\tau^{-3/2}
e^{-\delta^2/(4\tau)}.
\]
The bound (1.4) implies that \(|\xi|^k|\widehat g_\theta(-i\xi)|\) is dominated by an integrable function for every fixed integer \(k\ge0\). Fourier inversion and dominated convergence give
\[
\boxed{
g_\theta^{(k)}\longrightarrow g_\delta^{(k)}
\quad\text{uniformly on }\mathbb R,
\quad k=0,1,2,\ldots
}
\tag{2.1}
\]
where the densities are extended by zero to negative times.

In particular, the local \(C^3\) convergence required for the curvature-zero branch follows from the transfer factorization. Since the limiting curvature has a simple zero at \(\tau_*=\delta^2/3\), there is a unique zero in a fixed neighborhood of \(\tau_*\) for all sufficiently small \(\theta\), and
\[
\bar z_\theta:=z_\theta/\theta^2\longrightarrow\tau_*.
\]
This is a local branch statement and does not exclude additional zeros outside that neighborhood.

## 3. Uniform Lévy-kernel bounds from the Robin counting function

The Robin interval-counting density obeys
\[
m(u)=a_0\sqrt u+O(1),\qquad a_0=\delta/\pi.
\]
Hence there are constants \(U_0,a_-,a_+,b>0\) such that
\[
a_-\sqrt u\le m(u)\le a_+\sqrt u+b,\qquad u\ge U_0.
\]
The upper bound gives, for \(0<x\le x_0\),
\[
\Pi_Z(x)=\int_{\rho_2}^\infty e^{-ux}m(u)du\le Cx^{-3/2}.
\tag{3.1}
\]
The lower bound gives
\[
\Pi_Z(x)\ge a_-\int_{U_0}^\infty e^{-ux}\sqrt u\,du\ge c x^{-3/2}
\tag{3.2}
\]
after reducing \(x_0\) if necessary. Likewise,
\[
-\Pi_Z'(x)=\int_{\rho_2}^\infty ue^{-ux}m(u)du\le Cx^{-5/2}.
\]
Combining with (3.2),
\[
\boxed{
0<M_\Pi(x)=-\frac{\Pi_Z'(x)}{\Pi_Z(x)}
\le \frac{C}{x},\qquad0<x\le x_0.
}
\tag{3.3}
\]

For
\[
\bar\Pi_\theta(y)=\theta^3\Pi_Z(\theta^2y),
\qquad
\bar M_\theta(y)=\theta^2M_\Pi(\theta^2y),
\]
we therefore have, uniformly for \(0<y\le y_0\) and sufficiently small \(\theta\),
\[
\boxed{
\bar\Pi_\theta(y)\le Cy^{-3/2},
\qquad
\bar M_\theta(y)\le Cy^{-1}.
}
\tag{3.4}
\]
On compact subsets of \(y>0\),
\[
\bar\Pi_\theta(y)\to\frac{\delta}{2\sqrt\pi}y^{-3/2},
\qquad
\bar M_\theta(y)\to\frac{3}{2y}.
\tag{3.5}
\]

## 4. Uniform domination at the left endpoint of the zero-motion integral

The exact scaled zero-motion identity is
\[
\begin{aligned}
\theta^5\partial_\theta C_\theta(z_\theta)
=\int_0^{\bar z_\theta}
&\frac{g_\theta(\bar z_\theta-y)}{g_\theta(\bar z_\theta)}
\bar\Pi_\theta(y)\\
&\times[\bar q_\theta(\bar z_\theta-y)-\bar q_\theta(\bar z_\theta)]\\
&\times[\bar q_\theta(\bar z_\theta)+\bar M_\theta(y)]dy,
\end{aligned}
\tag{4.1}
\]
where \(\bar q_\theta=(\log g_\theta)'\).

Choose \(0<\varepsilon<\tau_*/3\). By (2.1), \(g_\theta(\bar z_\theta)\) stays bounded away from zero and \(\bar q_\theta''\) is uniformly bounded near \(\bar z_\theta\). Since \(\bar q_\theta'(\bar z_\theta)=0\), Taylor's theorem gives
\[
|\bar q_\theta(\bar z_\theta-y)-\bar q_\theta(\bar z_\theta)|
\le Cy^2,\qquad0<y\le\varepsilon.
\tag{4.2}
\]
The remaining score factor is bounded by \(C/y\), so (3.4) and (4.2) dominate the absolute integrand by
\[
\boxed{Cy^{-3/2}y^2y^{-1}=Cy^{-1/2}.}
\tag{4.3}
\]
This is integrable at zero, uniformly in \(\theta\).

## 5. Compact interior convergence

For every fixed \(\varepsilon>0\), on
\[
\varepsilon\le y\le\bar z_\theta-\varepsilon,
\]
Sections 2 and 3 give uniform convergence of all factors in (4.1) to their stable counterparts. Thus the scaled integrand converges uniformly on compact interior subintervals.

The stable limiting integral over the full interval was evaluated exactly in the companion note:
\[
\int_0^{\tau_*}\mathcal K_\delta(y)dy=\frac{27}{\delta^4}>0.
\]

## 6. Remaining endpoint

The only endpoint not controlled here is \(y\uparrow\bar z_\theta\), equivalently \(\tau=\bar z_\theta-y\downarrow0\). A sufficient estimate is a uniform optical saddle bound
\[
g_\theta(\tau)\le C\tau^{-A}e^{-c/\tau},
\qquad
|\bar q_\theta(\tau)|\le C(1+\tau^{-B}),
\]
for fixed \(A,B,c>0\), uniformly for \(0<\tau\le\varepsilon\) and \(0<\theta\le\theta_0\). The exponential then dominates all polynomial factors in (4.1).

The fixed-\(\theta=1\) fourth-order reflection certificate does not by itself establish this uniform scaled estimate. The interpolation power changes the transfer factor to \(\Phi_Z^\theta\), and the contour must be controlled uniformly after \(s\mapsto s/\theta^2\).

## 7. Status

Established from the transfer representation and the Robin Weyl counting law:
- the exact scaled Laplace transform (1.1);
- the sectorial high-frequency expansion (1.3);
- uniform Fourier decay (1.4);
- local \(C^k\) convergence of the scaled densities for every fixed \(k\);
- the scaled Lévy bounds (3.4);
- a uniform integrable majorant \(Cy^{-1/2}\) at the left endpoint;
- uniform convergence on compact interior subintervals.

Still open:
- the uniform two-sided optical saddle estimate at \(\tau\downarrow0\);
- dominated convergence over the full moving interval in (4.1);
- the finite-\(\theta\) Robin positivity theorem beyond the small-\(\theta\) result that will follow once the right endpoint is closed.

No spectral roots were recomputed and no numerical scan was performed.
