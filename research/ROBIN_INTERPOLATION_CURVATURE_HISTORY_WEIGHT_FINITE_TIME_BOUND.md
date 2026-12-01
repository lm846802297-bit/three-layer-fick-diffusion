# Finite-time lower bound for the zero-history weight \(I(r)\)

## 1. Setup

At a simple curvature switch \(z=z_\theta\), assume
\[
C_\theta(z)=0,\qquad C_\theta(s)>0\quad(0<s<z),
\]
so \(q_\theta\) is strictly decreasing on \((0,z)\). Define
\[
A(x)=q_\theta(z-x)-q_\theta(z)>0,
\]
\[
W(x)=\frac{f_\theta(z-x)}{f_\theta(z)}\Pi_Z(x)>0,
\qquad
I(r)=\int_0^rW(x)A(x)\,dx.
\]
Then \(I'(r)=W(r)A(r)>0\), so \(I\) is strictly increasing.

The Robin Lévy density has
\[
\Pi_Z(x)=\int_{\rho_2}^{\infty}e^{-ux}m(u)\,du,
\qquad m(u)\ge1\quad\text{on }[\rho_2,\sigma_2].
\]
Write \(\Delta_2=\sigma_2-\rho_2>0\).

## 2. Lower bound on the density ratio

Fix \(0<r<z\) and \(x\in[r/2,r]\). Since \(q_\theta\) is decreasing on \((0,z)\), for every \(s\in[z-r,z]\),
\[
q_\theta(s)\le q_\theta(z-r).
\]
Therefore
\[
\begin{aligned}
\log\frac{f_\theta(z-x)}{f_\theta(z)}
&=-\int_{z-x}^{z}q_\theta(s)\,ds\\
&\ge -xq_\theta(z-r)\\
&\ge-r[q_\theta(z-r)]_+,
\end{aligned}
\]
where \([a]_+=\max(a,0)\). Thus
\[
\boxed{
\frac{f_\theta(z-x)}{f_\theta(z)}
\ge e^{-r[q_\theta(z-r)]_+},
\qquad r/2\le x\le r.
}
\tag{2.1}
\]

## 3. Lower bounds on the score gap and Lévy density

Because \(A\) is increasing,
\[
A(x)\ge A(r/2)
=q_\theta(z-r/2)-q_\theta(z),
\qquad r/2\le x\le r.
\tag{3.1}
\]
The first Robin spectral band gives
\[
\begin{aligned}
\Pi_Z(x)
&\ge\int_{\rho_2}^{\sigma_2}e^{-ux}\,du\\
&\ge\Delta_2e^{-\sigma_2r},
\qquad 0<x\le r.
\end{aligned}
\tag{3.2}
\]

Combining (2.1)–(3.2) and integrating only over \(x\in[r/2,r]\) yields the explicit finite-time lower bound
\[
\boxed{
I(r)\ge
\frac r2\,\Delta_2
\big[q_\theta(z-r/2)-q_\theta(z)\big]
\exp\!\left\{-r\big(\sigma_2+[q_\theta(z-r)]_+\big)\right\}.
}
\tag{3.3}
\]
Every factor on the right is positive. The bound requires only two score evaluations and the first certified Robin spectral band; it does not require a lower bound on \(C_\theta\) over the whole interval.

## 4. Propagation to the full zero-history interval

Choose any fixed \(r_0\in(0,z)\). Since \(I\) is increasing,
\[
I(r)\ge I(r_0),\qquad r_0\le r\le z.
\]
Hence the variance compensation satisfies
\[
\boxed{
\int_0^zI(r)V_\Pi(r)\,dr
\ge I(r_0)\int_{r_0}^{z}V_\Pi(r)\,dr.
}
\tag{4.1}
\]
Using the two-band variance lower bound from the companion note gives
\[
\boxed{
\begin{aligned}
\int_0^zI(r)V_\Pi(r)\,dr
\ge{}& I(r_0)\Delta_{\rm gap}^2
\int_{r_0}^{z}
\frac{
(e^{-\rho_2r}-e^{-\sigma_2r})
(e^{-\rho_3r}-e^{-\sigma_3r})
}{
r^2\Pi_Z(r)^2
}\,dr,
\end{aligned}
}
\tag{4.2}
\]
where \(\Delta_{\rm gap}=\rho_3-\sigma_2>0\). The denominator can in turn be replaced by the explicit Weyl envelope in equation (3.1) of the companion variance-bound note.

Combining (3.3) at \(r=r_0\) with (4.2) gives a completely explicit lower bound for the positive variance correction in terms of
\[
z_\theta,\quad q_\theta(z_\theta),\quad
q_\theta(z_\theta-r_0/2),\quad
q_\theta(z_\theta-r_0),
\]
and the first two Robin spectral bands.

## 5. How this closes the zero-motion test

The exact zero-motion identity is
\[
\partial_\theta C_\theta(z)
=I(z)[q_\theta(z)+M_\Pi(z)]
+\int_0^zI(r)V_\Pi(r)\,dr.
\tag{5.1}
\]
If \(q_\theta(z)+M_\Pi(z)\ge0\), the zero moves right immediately. If it is negative, (4.1)–(4.2) provide a rigorous lower bound for the positive correction.

For a quantitative certificate, the remaining comparison is
\[
\boxed{
I(r_0)\int_{r_0}^{z}V_{\Pi,\mathrm{lower}}(r)\,dr
>
-I(z)[q_\theta(z)+M_\Pi(z)].
}
\tag{5.2}
\]
The left side now has an explicit lower bound. The right side requires either an upper enclosure of \(I(z)\), or direct interval evaluation of the one-dimensional integral defining \(I(z)\). The present note does not claim (5.2) has yet been verified.

## 6. Endpoint consistency

As \(r\downarrow0\), the right side of (3.3) is not intended to reproduce the sharp \(r^{3/2}\) asymptotic: the estimate uses the coarse score value at \(z-r\) and the first spectral band only. The sharper local expansion remains
\[
I(r)=
-\frac{\delta_\ell C_\theta'(z)}{6\sqrt\pi}
r^{3/2}[1+o(1)].
\]
For the finite interval \(r\ge r_0>0\), (3.3) is the useful estimate.

## 7. Status

Established:
- the density-ratio lower bound (2.1);
- the monotone score-gap bound (3.1);
- the first-band Lévy lower bound (3.2);
- the finite-time bound (3.3);
- the propagation and variance-compensation bound (4.1)–(4.2).

Still open:
- interval enclosures of the three score values in (3.3), uniformly over the relevant \(\theta\)-range;
- an upper bound for \(I(z)\), or a direct interval enclosure of it;
- verification of the final comparison (5.2) and exclusion of tangential zero-pair creation.

No spectrum was recomputed and no numerical scan was performed.
