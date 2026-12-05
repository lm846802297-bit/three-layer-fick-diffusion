# Exact double-spectral reduction of the first-edge projection moments

## 1. Result

For the finite spectral expansions
\[
f_X(u)=\sum_i B_i e^{-\eta_i u},\qquad
f_Z(s)=\sum_j A_j e^{-\rho_j s},
\]
all five moments in the polynomial projection lower bound can be evaluated as finite double sums of elementary exponential moments. This removes spatial quadrature from the compact-interval moment calculation.

The identity uses
\[
q_X(u)f_X(u)=f_X'(u)
=-\sum_i\eta_iB_i e^{-\eta_i u},
\]
so the two score moments are obtained by replacing \(B_i\) with
\(-\eta_iB_i\).

## 2. Exact termwise integration

Let \(J=[a,b]\), \(x=(u-u_0)/s_0\), \(x_a=(a-u_0)/s_0\),
\(x_b=(b-u_0)/s_0\), and \(L=x_b-x_a\). For a spectral pair
\((\eta_i,\rho_j)\), put
\[
\alpha_{ij}=s_0(\eta_i-\rho_j).
\]
Define
\[
J_n(\beta,L)=\int_0^L y^n e^{-\beta y}\,dy.
\]
For \(\beta>0\),
\[
J_0(\beta,L)=\frac{1-e^{-\beta L}}{\beta},
\qquad
J_n(\beta,L)=\frac{nJ_{n-1}(\beta,L)-L^ne^{-\beta L}}{\beta}.
\]
For small \(\beta L\), the stable series is
\[
J_n(\beta,L)
=L^{n+1}\sum_{m=0}^{\infty}
\frac{(-\beta L)^m}{m!(n+m+1)}.
\]
At \(\beta=0\), \(J_n(0,L)=L^{n+1}/(n+1)\).

For \(\eta_i\ge\rho_j\), define
\[
E_{k,ij}
=s_0e^{-\eta_i a-\rho_j(t-a)}
\sum_{n=0}^k {k\choose n}x_a^{k-n}
J_n(\alpha_{ij},L).
\]
For \(\eta_i<\rho_j\), reverse the integration from the right endpoint:
\[
E_{k,ij}
=s_0e^{-\eta_i b-\rho_j(t-b)}
\sum_{n=0}^k {k\choose n}x_b^{k-n}(-1)^n
J_n(-\alpha_{ij},L).
\]
Then the exact finite-mode raw moments are
\[
M_k=\sum_{i,j}B_iA_jE_{k,ij},
\qquad
M_k^{(q)}=\sum_{i,j}(-\eta_i)B_iA_jE_{k,ij}.
\]

For \(P(x)=\sum_{k=0}^8c_kx^k\), let
\(P(x)^2=\sum_{k=0}^{16}d_kx^k\), with \(d=c*c\). The five normalized
moments are
\[
m_0=\frac{M_0}{f_T(t)},\quad
m_P=\frac{\sum c_kM_k}{f_T(t)},\quad
m_{P^2}=\frac{\sum d_kM_k}{f_T(t)},
\]
\[
m_q=\frac{M_0^{(q)}}{f_T(t)},\qquad
m_{qP}=\frac{\sum c_kM_k^{(q)}}{f_T(t)}.
\]
Substitution into
\[
\boxed{
V_P=\frac{(m_0m_{qP}-m_qm_P)^2}
{m_0m_{P^2}-m_P^2}
}
\]
gives the projection lower bound without numerical spatial integration.

The endpoint factoring in the two cases avoids exponentially growing intermediate factors when \(\eta_i\) and \(\rho_j\) are widely separated. The recurrence for \(J_n\) is used away from \(\beta L=0\); a power series handles the small-\(\beta L\) regime.

## 3. Independent finite-mode verification

At \(N=100\), 60-digit mpmath arithmetic gives
\[
t_{\rm edge}=0.017541601912398413703978424425844658,
\]
\[
f_T(t_{\rm edge})=19.4181806081782370248149886406.
\]
The five normalized moments are
\[
\begin{aligned}
m_0&=0.99183998015789090734246361505,\\
m_P&=54.1798636106366720276490782694,\\
m_{P^2}&=36448.9183790254990857642302409,\\
m_q&=54.187500206197269227538139131888,\\
m_{qP}&=36449.120616085755414285480221559.
\end{aligned}
\]
Consequently,
\[
\boxed{V_P=33215.6105365218311673.}
\]
An independent 32-point Gauss--Legendre evaluation gives
\(33215.61053587935\), a difference of \(6.43\times10^{-7}\).

This verifies the termwise integration formula for the finite spectral truncation and provides a second numerical implementation of the five-moment projection.

## 4. How this enters interval certification

The compact interval used for the final first-edge certificate is
\[
J=[0.0015,t_{\rm edge}-0.0015].
\]
The exact formulas above remain unchanged after replacing \(a,b\) by these endpoints. The moment computation can then be carried out with outward intervals for:
- the spectral roots and residues \(B_i,A_j\);
- the edge-time interval;
- the exponential moments \(J_n\);
- the five final moment combinations.

The remaining spectral tails are controlled separately using the existing Gaussian root-tail estimates. This replaces a large spatial quadrature grid by finite double sums and a finite list of scalar exponential moments.

## 5. Scope

The exact double-spectral formula is algebraic and applies to each finite truncation. The \(N=100\) run is a finite-mode identity check. It does not certify the infinite spectral tails, the first-edge root, or the final crossing margin. Those remain the next outward-interval tasks.
