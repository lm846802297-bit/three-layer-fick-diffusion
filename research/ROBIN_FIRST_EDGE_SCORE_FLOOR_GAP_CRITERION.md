# First-spectral-edge crossing: score-floor gap criterion

## 1. Exact zero-crossing derivative

For the interpolation family \(f_\theta\), define
\[
h_\theta=\frac{f_\theta}{F_\theta},\qquad
\ell_\theta=(\log f_\theta)',\qquad
A_\theta=-h_\theta',\qquad
C_\theta=-(\log f_\theta)''.
\]
Let \(Q_{u,\theta}(t)=R_{u,\theta}''(t)\). At every zero of \(Q_{u,\theta}\), the exact ODE identity is
\[
\partial_t Q_{u,\theta}
=
\frac{u[(u+h_\theta)h_\theta''-2A_\theta^2]}
{(u+h_\theta)^2+A_\theta}.
\]
The first-edge crossing uses \(u=\rho_2\).

The already established score-factorization identity gives
\[
(u+h_\theta)h_\theta''-2A_\theta^2
=(u+h_\theta)\psi_\theta'
+2A_\theta h_\theta(u+\ell_\theta).
\]
A more useful coordinate is the reverse-hazard gap
\[
r_\theta=h_\theta-\ell_\theta.
\]
Since
\[
h_\theta'=-A_\theta,\qquad
\ell_\theta'=-C_\theta,
\]
we have
\[
r_\theta'=C_\theta-A_\theta,\qquad
A_\theta-C_\theta=-r_\theta'.
\]
Also \(A_\theta=h_\theta r_\theta\), and hence
\[
h_\theta''=h_\theta(r_\theta^2-r_\theta').
\]
Substitution gives the exact factorization
\[
\boxed{
(u+h_\theta)h_\theta''-2A_\theta^2
=h_\theta\bigl[(u-h_\theta)r_\theta^2
-(u+h_\theta)r_\theta'\bigr].
}
\]
Thus, at \(u=\rho_2\), the sign of the first-edge crossing derivative is the sign of
\[
\boxed{
\mathcal N_\theta
=(\rho_2+h_\theta)(A_\theta-C_\theta)
+(\rho_2-h_\theta)r_\theta^2.
}
\tag{1}
\]

## 2. Use the already established score floor

The interpolation score floor is
\[
\ell_\theta>-\rho_2.
\]
It implies
\[
r_\theta=h_\theta-\ell_\theta<h_\theta+\rho_2.
\]

There are two regimes.

### Regime I: \(h_\theta\le\rho_2\)

The second term in (1) is nonnegative. Therefore
\[
A_\theta>C_\theta
\quad\Longrightarrow\quad
\mathcal N_\theta>0.
\]

### Regime II: \(h_\theta>\rho_2\)

Now the second term in (1) is negative. Using \(r_\theta<h_\theta+\rho_2\),
\[
\begin{aligned}
\mathcal N_\theta
&>(\rho_2+h_\theta)(A_\theta-C_\theta)
+(\rho_2-h_\theta)(h_\theta+\rho_2)^2\\
&=(\rho_2+h_\theta)
\bigl[A_\theta-C_\theta-(h_\theta^2-\rho_2^2)\bigr].
\end{aligned}
\]
Consequently a single sufficient condition covering both regimes is
\[
\boxed{
A_\theta(t)-C_\theta(t)>
\bigl(h_\theta(t)^2-\rho_2^2\bigr)_+.
}
\tag{2}
\]
Equivalently,
\[
\boxed{
-r_\theta'(t)>
\bigl(h_\theta(t)^2-\rho_2^2\bigr)_+.
}
\tag{3}
\]

This is the sharpened acceptance target for the first-edge upward crossing. It is local to the zero-crossing derivative and does not require a global negative-Schwarzian theorem.

## 3. Relation to the conditional-moment identities

The exact interpolation identities already available are
\[
h_\theta
=\mathbb E_{\pi^-_{t,\theta}}h_X,
\]
\[
A_\theta
=\mathbb E_{\pi^-_{t,\theta}}A_X
-\operatorname{Var}_{\pi^-_{t,\theta}}(h_X),
\]
and, for \(q_\theta=(\log f_\theta)'\),
\[
q_\theta'
=\mathbb E_{\pi^0_{t,\theta}}q_X'
+\operatorname{Var}_{\pi^0_{t,\theta}}(q_X),
\qquad C_\theta=-q_\theta'.
\]
Therefore the left side of (2) has the exact representation
\[
\begin{aligned}
A_\theta-C_\theta
={}&\mathbb E_{\pi^-_{t,\theta}}A_X
-\operatorname{Var}_{\pi^-_{t,\theta}}(h_X)\\
&+\mathbb E_{\pi^0_{t,\theta}}q_X'
+\operatorname{Var}_{\pi^0_{t,\theta}}(q_X).
\end{aligned}
\]
The remaining mathematical problem is to lower-bound this difference by
\((h_\theta^2-\rho_2^2)_+\) on the first-edge zero set.

## 4. Fixed next task

Prove (2) on the zero set \(Q_{\rho_2,\theta}(t)=0\), uniformly in the interpolation parameter \(\theta\). The proof should retain the two distinct conditional measures \(\pi^-_{t,\theta}\) and \(\pi^0_{t,\theta}\), and exploit the positive variance contribution to \(A_\theta-C_\theta\) together with the Robin score-shape bounds. No global log-convexity or negative-Schwarzian hypothesis is required by this reduction.

The two algebraic factorizations above pass an independent exact SymPy check.