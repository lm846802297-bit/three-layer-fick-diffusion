> **Audit status (2026-12-04): RECOMPUTATION REQUIRED.** This projection uses the old first-edge endpoint bracket and inherits the superseded transfer-factor calculation. Do not use its margin as a current certificate until the corrected first-edge interval run supplies a new edge bracket. See [ROBIN_FIRST_EDGE_TRANSFER_FACTOR_AUDIT.md](ROBIN_FIRST_EDGE_TRANSFER_FACTOR_AUDIT.md).

# Polynomial-projection lower bound for the first-edge conditional score variance

## 1. Purpose

The first-edge upward-crossing condition at the first Robin spectral edge is
\[
C_\theta(t)<\Gamma_{\rho_2,\theta}(t),
\]
where the exact conditional-curvature identity is
\[
C_\theta(t)
=\mathbb E_{\pi^0_{t,\theta}}[C_X(U)]
-\operatorname{Var}_{\pi^0_{t,\theta}}(q_X(U)).
\]
At the exploratory \(\theta=1\) first-edge root, the positive-curvature expectation
is larger than \(\Gamma\). The variance term must be retained.

The existing monotone 2000-bin bound is
\[
\operatorname{Var}_{\pi^0}(q_X)
\ge\sum_{i<j}p_ip_j[q_X(x_i)-q_X(x_{j-1})]^2.
\]
This note introduces a finite-dimensional projection bound that requires only
five scalar moments.

## 2. Exact projection inequality

Let \(\mu=\pi^0_t\), and let \(J\subset(0,t)\) be a compact interval with
\[
m_0=\mu(J)>0.
\]
Write \(\mu_J=\mu(\cdot\mid J)\). The independent-copy identity gives
\[
\operatorname{Var}_{\mu}(q_X)
=\frac12\iint(q_X(u)-q_X(v))^2\,d\mu(u)d\mu(v)
\ge m_0^2\operatorname{Var}_{\mu_J}(q_X).
\]
For any nonconstant deterministic test function \(P\), Cauchy--Schwarz gives
\[
\operatorname{Var}_{\mu_J}(q_X)
\ge
\frac{\operatorname{Cov}_{\mu_J}(q_X,P)^2}
{\operatorname{Var}_{\mu_J}(P)}.
\]
Define the unnormalised moments
\[
m_0=\int_Jw(u)\,du,\quad
m_P=\int_JP(u)w(u)\,du,\quad
m_{P^2}=\int_JP(u)^2w(u)\,du,
\]
\[
m_q=\int_Jq_X(u)w(u)\,du,\qquad
m_{qP}=\int_Jq_X(u)P(u)w(u)\,du,
\]
where \(w\) is the full conditional density \(\pi^0_t\). Direct simplification yields
\[
\boxed{
\operatorname{Var}_{\pi^0_t}(q_X)
\ge
\frac{(m_0m_{qP}-m_qm_P)^2}
{m_0m_{P^2}-m_P^2}.
}
\tag{1}
\]
The denominator is \(m_0^2\operatorname{Var}_{\mu_J}(P)>0\).

This bound uses the full variance, while all five moments are integrated only on \(J\). It is therefore compatible with separate upper bounds on the omitted optical endpoint contributions to \(I_X\).

A useful computational feature is
\[
q_X(u)f_X(u)=f_X'(u).
\]
Thus the two score moments are evaluated from the original spectral density and its first derivative, without division by a small density.

## 3. Frozen degree-eight test polynomial

For the fixed \(\kappa=4\), \(\theta=1\) benchmark, use
\[
J=[0.001,t_{\rm edge}-0.001],\qquad
x=\frac{u-0.0108}{0.005},
\]
and freeze
\[
P(u)=\sum_{k=0}^{8}c_kx^k
\]
with
\[
\begin{aligned}
(c_0,\ldots,c_8)=(&2.6609162840824561,
-93.842698969499367,
28.372972601044857,\\
&20.705339968338670,
247.51625531479780,
-181.55598578108706,\\
&-251.21947752755295,
71.425173803176563,
112.73417753099214).
\end{aligned}
\]
The coefficients were selected by a finite-mode weighted least-squares fit at
\(N=400\), then held fixed for every subsequent truncation. The inequality (1)
holds for this polynomial independently of how its coefficients were selected.

## 4. Finite-mode transfer

The same frozen polynomial was evaluated at four finite-mode truncations.
The variance lower bound is computed from the five-moment determinant in (1).

| Modes \(N\) | Variance lower bound | \(I_X\) compact | Endpoint contributions | \(\Gamma\) | Margin |
|---:|---:|---:|---:|---:|---:|
| 100 | 33215.6105 | 48342.3012 | 0.4549875 | 16147.4739 | 1020.3283 |
| 200 | 33154.7085 | 47984.6880 | 0.4420898 | 16147.0914 | 1316.6698 |
| 400 | 33122.8138 | 47805.4556 | 0.4357284 | 16147.0428 | 1463.9652 |
| 800 | 33106.4744 | 47715.6917 | 0.4325683 | 16147.0367 | 1537.3868 |

Here
\[
\text{Margin}=V_P-I_X^{\rm upper}+\Gamma.
\]
The endpoint contributions consist of the two numerically integrated strips and
the monotonicity-based optical tail envelopes from the existing finite-mode
diagnostic. They are not yet outward interval bounds.

At \(N=400\), independent point quadrature checks give:

| Bins | Gauss order | \(V_P\) | \(I_X^{\rm compact}\) |
|---:|---:|---:|---:|
| 500 | 16 | 33122.8137812636 | 47805.4555900576 |
| 1000 | 8 | 33122.8137812632 | 47805.4555900568 |
| 1000 | 12 | 33122.8137812637 | 47805.4555900584 |
| 2000 | 8 | 33122.8137812637 | 47805.4555900581 |
| 2000 | 12 | 33122.8137812633 | 47805.4555900572 |
| 4000 | 8 | 33122.8137812635 | 47805.4555900577 |

The projection lower bound is about \(175.62\) above the archived 2000-bin
pairwise lower bound at \(N=400\), while requiring only five integrated moments.

## 5. Relation to variance lower-bound literature

Goodarzi, Amini and Mohtashami Borzadaran, *On lower bounds for the variance of
functions of random variables*, Applications of Mathematics 66 (2021), 767--788,
DOI [10.21136/am.2021.0042-20](https://doi.org/10.21136/am.2021.0042-20),
develop lower bounds for variances through covariance identities and weighted
functions. The present finite-dimensional projection is the direct
Cauchy--Schwarz inequality applied to a chosen test function \(P\), together
with restriction of the independent-copy variance identity to \(J\times J\).



## 6. Exact link to the crossing numerator

At a zero of \(Q_{\rho_2,\theta}=R_{\rho_2,\theta}''\), the previously
verified reverse-hazard factorization is
\[
\boxed{
N_{\rho_2,\theta}
=h_\theta(\rho_2+h_\theta)
\bigl[\Gamma_{\rho_2,\theta}-C_\theta\bigr].
}
\]
The variance-preserving identity is
\[
C_\theta
=I_X-\operatorname{Var}_{\pi^0}(q_X),
\qquad
I_X=\mathbb E_{\pi^0}[C_X(U)].
\]
Consequently, (1) supplies the sufficient lower bound
\[
\boxed{
\Gamma_{\rho_2,\theta}-C_\theta
\ge
V_P-I_X+\Gamma_{\rho_2,\theta}.
}
\]
Thus the finite-dimensional projection is aimed directly at the sign of the
first-edge crossing numerator, rather than merely estimating an auxiliary
variance.

For the present \(\theta=1\) point calculation, the right-hand side has
exploratory margin \(1463.9652\) at \(N=400\), after adding the two endpoint
strips and the optical tail envelopes.


## 7. Next certification task

The next interval certificate should enclose, on a common time box containing
the true first-edge root:

1. the five moments in (1), using outward interval quadrature;
2. the positive denominator \(m_0m_{P^2}-m_P^2\);
3. the first-edge value \(\Gamma_{\rho_2,1}\);
4. the positive-curvature expectation \(I_X\), including both optical endpoints;
5. the final interval
\[
\boxed{
\frac{(m_0m_{qP}-m_qm_P)^2}{m_0m_{P^2}-m_P^2}
-I_X^{\rm upper}+\Gamma_{\rho_2,1}^{\rm lower}>0.
}
\]

The finite-mode results show a positive margin of order \(10^3\), leaving room
for outward-rounding and tail errors. The result remains exploratory until the
root, residues, five moments and endpoint terms have interval enclosures.


## 8. Updated endpoint split at epsilon=0.0015

A new outward interval lemma proves
\[
(f_XC_X)'(u)>0,\qquad 0<u\le0.0015.
\]
Consequently the left optical strip can be bounded by its right endpoint:
\[
I_L(t)\le
\frac{\epsilon f_X(\epsilon)C_X(\epsilon)f_Z(t-\epsilon)}
{f_T(t)}.
\]
On the right optical strip, \(q_X(t-\epsilon)<0\) and \(C_X\) is decreasing, so
\[
I_R(t)\le
\frac{f_X(t-\epsilon)C_X(t-\epsilon)F_Z(\epsilon)}
{f_T(t)}.
\]
The monotonicity lemma and its 70-digit interval checker are archived in
ROBIN_FIRST_EDGE_LEFT_ENDPOINT_MONOTONICITY_CERTIFICATE.md.

For the 400-mode point diagnostic, the compact interval is now
\[
J=[0.0015,t_{\rm edge}-0.0015].
\]
The same frozen polynomial gives
\[
V_P\simeq32941.99198,\qquad I_{X,J}\simeq47792.29550.
\]
The two endpoint upper-bound formulas evaluate to approximately
\[
I_L\simeq56.96733,\qquad I_R\simeq10.14063.
\]
With \(\Gamma_{\rho_2,1}\simeq16147.04278\), the resulting point-diagnostic
margin is
\[
\boxed{
V_P-I_{X,J}-I_L-I_R+\Gamma_{\rho_2,1}
\simeq1229.63130>0.
}
\]
The endpoint monotonicity itself is certified; the numerical factors above
remain point evaluations pending outward interval propagation.

The same frozen polynomial and cut were also evaluated with 800 X/Z modes:
\[
V_P\simeq32926.21655,\quad I_{X,J}\simeq47702.60484,\quad
I_L\simeq56.84903,\quad I_R\simeq9.46463,
\]
\[
\Gamma_{\rho_2,1}\simeq16147.03666,\qquad
\mathfrak M_{\rm point}\simeq1304.33469>0.
\]
The 400- and 800-mode point margins are both positive and of order \(10^3\).

## 9. Exact spectral evaluation of the five moments

The five compact moments now also have an exact finite double-spectral
representation, using the exponential-moment formulas in
ROBIN_FIRST_EDGE_EXACT_SPECTRAL_MOMENT_REDUCTION.md. A 100-mode, 60-digit
finite-sum evaluation agrees with an independent 32-point Gauss--Legendre
calculation to \(6.43\times10^{-7}\) in the projection lower bound.

This removes spatial quadrature from the compact five-moment calculation.
The next interval implementation can therefore focus on interval roots,
residues, exponential moments, and the remaining spectral tails.
