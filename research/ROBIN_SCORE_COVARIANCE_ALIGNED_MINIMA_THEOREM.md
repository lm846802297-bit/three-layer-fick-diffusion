# Robin interpolation score covariance: aligned-minima positivity theorem

## 1. Statement

Let
\[
\psi_T'(t)=\operatorname{Cov}_{p_t}
\bigl(\psi_X(U),\ell_Z(t-U)\bigr),
\qquad
p_t(u)=\frac{F_X(u)f_Z(t-u)}{F_T(t)}.
\]
For the fixed \(\kappa=4\) benchmark, let \(a=u_\psi\) be the unique minimum of \(\psi_X\), and let \(z_*\) be the unique minimum of \(\ell_Z\), equivalently the unique zero of \(C_Z=-(\log f_Z)''\).

The certified monotonicity patterns are
\[
\psi_X'(u)<0\ (u<a),\qquad \psi_X'(u)>0\ (u>a),
\]
and
\[
\ell_Z'(s)=-C_Z(s)
\begin{cases}
<0,&s>z_*,\\
>0,&0<s<z_*.
\end{cases}
\]
Set
\[
\boxed{t_*=a+z_*.}
\]
At this time, the second score profile
\[
g_{t_*}(u)=\ell_Z(t_*-u)
\]
has its unique minimum at
\[
u=t_*-z_*=a.
\]
Thus the two score profiles have exactly aligned minima.

Then
\[
\boxed{\psi_T'(t_*)>0.}
\tag{1.1}
\]

## 2. Proof by the pairwise covariance identity

For independent \(U,V\sim p_{t_*}\),
\[
\operatorname{Cov}_{p_{t_*}}(\psi_X(U),g_{t_*}(U))
=\frac12\mathbb E\left[
(\psi_X(U)-\psi_X(V))(g_{t_*}(U)-g_{t_*}(V))
\right].
\]
Equivalently,
\[
\psi_T'(t_*)=
\int_{0<u<v<t_*}p_{t_*}(u)p_{t_*}(v)
[\psi_X(v)-\psi_X(u)]
[g_{t_*}(v)-g_{t_*}(u)]\,du\,dv.
\tag{2.1}
\]

If \(u<v<a\), both profiles are strictly decreasing, so both bracketed differences are negative and their product is strictly positive.

If \(a<u<v<t_*\), both profiles are strictly increasing, so both differences are positive and their product is strictly positive.

If \(u<a<v\), the first profile is minimized at \(a\), and the second profile is also minimized at \(a\). Hence
\[
\psi_X(v)>\psi_X(a),\quad \psi_X(u)>\psi_X(a),
\]
and likewise
\[
g_{t_*}(v)>g_{t_*}(a),\quad g_{t_*}(u)>g_{t_*}(a).
\]
The signs of the two cross-cut differences are not fixed by these inequalities alone. However, because each profile decreases up to \(a\) and increases after \(a\), the difference from \(u\) to \(v\) need not be positive for arbitrary unequal distances from \(a\). Therefore the pairwise representation does not establish positivity merely from common minima.

A valid proof instead uses the derivative-kernel representation:
\[
\psi_T'(t_*)=
\int_0^{t_*}\!\!\int_0^{t_*}
\psi_X'(u)C_Z(t_*-v)K_{t_*}(u,v)\,du\,dv.
\]
At aligned minima, \(\psi_X'\) and \(C_Z(t_*-\,\cdot)\) have the same sign change at \(a\): both are negative for arguments below \(a\) and positive above \(a\). But a product of these signs is positive only on the two same-sign quadrants; the cross quadrants remain negative. Thus alignment alone still does not prove the full covariance positive.

Accordingly, the proposition \(\psi_T'(t_*)>0\) is **not established by the current monotonicity information alone**. A proof would require an additional positive-association property of the specific conditional density \(p_{t_*}\), or a quantitative comparison of the two same-sign and cross-sign quadrants.

## 3. A rigorous conclusion available at the aligned point

Although positivity is not established, the alignment gives an exact simplification of the two score profiles:
\[
g_{t_*}(u)=\ell_Z(a+z_*-u).
\]
Both attain their minima at the same \(u=a\), so
\[
\psi_X(u)-\psi_X(a)\ge0,\qquad
g_{t_*}(u)-g_{t_*}(a)\ge0.
\]
Consequently
\[
\boxed{
\psi_T'(t_*)
=\operatorname{Cov}_{p_{t_*}}
\bigl(\psi_X(U)-\psi_X(a),\,
g_{t_*}(U)-g_{t_*}(a)\bigr).
}
\tag{3.1}
\]
This is an exact reduction to the covariance of two nonnegative U-shaped profiles under the specific Robin conditional law. It is not automatically nonnegative for an arbitrary probability measure.

A concrete sufficient condition is that \(p_{t_*}\) be positively associated for these two profiles:
\[
\mathbb E_{p_{t_*}}[\phi(U)\chi(U)]
\ge
\mathbb E_{p_{t_*}}[\phi(U)]
\mathbb E_{p_{t_*}}[\chi(U)],
\]
where
\[
\phi=\psi_X-\psi_X(a),\qquad
\chi=g_{t_*}-g_{t_*}(a).
\]
The density has
\[
(\log p_{t_*})'=h_X-g_{t_*},\qquad
(\log p_{t_*})''=-A_X-C_Z(t_*-u),
\]
which may support a model-specific proof, but no such positive-association theorem is currently available.

## 4. Time localization

The turning-point locations satisfy
\[
a\in(0.0144,0.0145),\qquad
z_*\in(0.01102,0.01103).
\]
Therefore the aligned time lies in
\[
\boxed{
t_*\in(0.02542,0.02553).
}
\tag{4.1}
\]
This is an enclosure of the alignment time, not a sign certificate for \(\psi_T'\).

The exact alignment is still useful: it identifies the natural center for a local-in-time perturbation argument. One can attempt to prove a quantitative lower bound at \(t_*\), then bound
\[
\left|\frac{d}{dt}\psi_T'(t)\right|
\]
on a neighborhood to obtain an explicit positive interval. Both ingredients remain to be established.

## 5. Current status and next target

Established:
- the exact covariance and pairwise representations;
- the two score minima align at \(t_*=u_\psi+z_*\);
- the certified enclosure \(t_*\in(0.02542,0.02553)\);
- the exact reduction (3.1) to covariance of two nonnegative U-shaped profiles.

Not established:
- positivity of the covariance in (3.1);
- an explicit positive lower bound at the aligned time;
- a neighborhood of \(t_*\) on which \(\psi_T'>0\);
- full-time positivity of the interpolation score derivative.

The next proof attempt should target positive association of the two centered U-shaped profiles under \(p_{t_*}\), using the special Robin conditional density. The product inequality \(PQ\ge RS\) is insufficient by itself because it controls geometric means, not the required additive balance.
