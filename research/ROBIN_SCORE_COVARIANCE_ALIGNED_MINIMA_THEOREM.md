# Robin interpolation score covariance: aligned-minima reduction

## 1. Alignment time

For the fixed \(\kappa=4\) benchmark, let \(a=u_\psi\) be the unique minimum of \(\psi_X\), and let \(z_*\) be the unique minimum of \(\ell_Z=(\log f_Z)'\), equivalently the unique zero of \(C_Z=-(\log f_Z)''\).

The certified enclosures are
\[
a\in(0.0144,0.0145),\qquad
z_*\in(0.01102,0.01103),
\]
so \(a>z_*\). For
\[
t_*=a+z_*,
\]
the delayed score
\[
g_{t_*}(u)=\ell_Z(t_*-u)
\]
has its unique minimum at \(u=t_*-z_*=a\). Thus the two score profiles have aligned minima. The alignment time is enclosed by
\[
\boxed{t_*\in(0.02542,0.02553).}
\tag{1.1}
\]

## 2. Exact covariance reduction at the aligned time

The interpolation score derivative has the exact representation
\[
\psi_T'(t)=\operatorname{Cov}_{p_t}
\bigl(\psi_X(U),\ell_Z(t-U)\bigr),
\qquad
p_t(u)=\frac{F_X(u)f_Z(t-u)}{F_T(t)}.
\]
At \(t=t_*\), define the nonnegative centered profiles
\[
\phi(u)=\psi_X(u)-\psi_X(a)\ge0,\qquad
\chi(u)=\ell_Z(t_*-u)-\ell_Z(z_*)\ge0.
\]
Then
\[
\boxed{
\psi_T'(t_*)=
\mathbb E_{p_{t_*}}[\phi(U)\chi(U)]
-\mathbb E_{p_{t_*}}[\phi(U)]
 \mathbb E_{p_{t_*}}[\chi(U)].
}
\tag{2.1}
\]
Both functions are U-shaped with the same minimizer \(a\).

## 3. Why aligned minima alone do not determine covariance

For arbitrary probability laws, two nonnegative U-shaped functions with the same minimizer can have negative covariance. Take a two-point random variable
\[
\Pr(U=-1)=\Pr(U=1)=\frac12,
\]
and define two continuous, strictly U-shaped profiles with common unique minimum at zero:
\[
\phi(u)=
\begin{cases}
2u^2,&u\le0,\\
u^2,&u\ge0,
\end{cases}
\qquad
\chi(u)=
\begin{cases}
u^2,&u\le0,\\
2u^2,&u\ge0.
\end{cases}
\]
Then
\[
(\phi(-1),\phi(1))=(2,1),\qquad
(\chi(-1),\chi(1))=(1,2),
\]
and therefore
\[
\boxed{\operatorname{Cov}(\phi(U),\chi(U))=-\frac14<0.}
\]
Thus aligned minima and nonnegative U-shaped profiles do not determine the covariance sign.

The special Robin density matters:
\[
(\log p_{t_*})'(u)=h_X(u)-g_{t_*}(u),
\]
\[
(\log p_{t_*})''(u)=-A_X(u)-C_Z(t_*-u).
\]
A proof must use this structure quantitatively.

## 4. A valid sufficient condition

Let \(R=|U-a|\). If both centered profiles can be represented as nondecreasing functions of the same distance variable,
\[
\phi(U)=\Phi(R),\qquad \chi(U)=\Xi(R),
\]
with \(\Phi,\Xi\) nondecreasing, then
\[
\operatorname{Cov}(\phi(U),\chi(U))
=\operatorname{Cov}(\Phi(R),\Xi(R))\ge0.
\]
This follows from the independent-copy identity for two increasing functions of a scalar random variable.

For the Robin profiles, exact symmetry about \(a\) is not known, so this sufficient condition is not currently available. A possible quantitative replacement is to decompose each profile into an even distance component and an asymmetric remainder, then bound the covariance errors using the conditional density \(p_{t_*}\).

## 5. Current status

Established:
- the exact covariance identity;
- the alignment time \(t_*=u_\psi+z_*\) and its enclosure;
- the centered-profile covariance representation (2.1);
- a sufficient common-distance condition for nonnegative covariance.

Not established:
- the sign of \(\psi_T'(t_*)\);
- a positive lower bound at the alignment time;
- an explicit neighborhood where \(\psi_T'>0\);
- full-time positivity.

The next step is to exploit the Robin-specific asymmetry and conditional density rather than infer covariance positivity from aligned minima alone.
