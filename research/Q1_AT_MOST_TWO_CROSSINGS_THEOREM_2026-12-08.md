# At most two cumulative-capture crossings on the full Q1 box

## Exact parameter domain

The six-dimensional theorem is quantified over
\[
Q1=\left\{
(25(1+\xi_1),\tfrac14(1+\xi_2),1+\xi_3,
\tfrac{25}{66}(1+\xi_4),4(1+\xi_5),\kappa_R):
\xi_j\in[-10^{-10},10^{-10}],\
\kappa_R\in[3.9999999931,4.0000000069]
\right\}.
\]
Decimal interval endpoints in the manuscript are outward-rounded display
enclosures. The interval inputs used by the certificates enclose this exact
parameter box.

## Theorem

For every six-dimensional parameter vector \(\theta\in Q1\), the three-layer Fick--Robin cumulative-capture difference
\[
\Delta_{\rm cap}(t;\theta)=A_L(t;\theta)-A_R(t;\theta)
\]
has at most two distinct positive-time zeros, including tangencies:
\[
\boxed{\#\{t>0:\Delta_{\rm cap}(t;\theta)=0\}\le2.}
\]

## 1. First-mode/Rolle reduction

Let \(a_i=A_i(\infty)>0\), \(F_i=A_i/a_i\), \(G_i=F_i+F_i'/\lambda_1\), \(P_i=G_i'\), and
\[
\gamma=\frac{a_L}{a_R}>0,\qquad r=\frac{P_R}{P_L}.
\]
The exact identity
\[
J=(\partial_t+\lambda_1)\Delta_{\rm cap}
=\lambda_1a_L\left(G_L-\frac{G_R}{\gamma}\right)
\]
gives, with \(H=G_R-\gamma G_L\) and \(Y=e^{\lambda_1t}\Delta_{\rm cap}\),
\[
H'=P_L(r-\gamma),\qquad
J=-\frac{\lambda_1a_L}{\gamma}H,\qquad
Y'=e^{\lambda_1t}J.
\]
Moreover, \(H(0)=Y(0)=0\): positive optical path lengths give Gaussian short-time decay of the boundary captures and their first time derivatives, hence \(F_i(0+)=F_i'(0+)=0\).

## 2. Positive left transformed derivative

The Q1 optical-root intervals give
\[
L_1\in[14.2330872213493,14.2330872334604],\quad
\lambda_2\in[15.8011230531582,15.8011230761315],
\]
\[
R_1\in[20.9567971858205,20.9567972157437].
\]
Thus \(L_1<\lambda_2<R_1\). The exact CDF factorization
\[
P_L(t)=\frac{cM_X}{b}e^{-ct}
\left(F_X'(t)+(b-c)F_X(t)\right)
\]
therefore gives \(P_L(t,\theta)>0\) for every \(t>0,\theta\in Q1\).


## 2a. Positivity of the right tilted CDF

The logarithmic derivative \(h_T=F_T'/F_T\) is well-defined uniformly on the full Q1 box. This follows from a combined spectral-product argument.

On the left half, \(D(x)\ge D_{\min}=0.249999999975\) and \(\kappa_L>0\). Comparing the left Robin--Dirichlet quadratic form with the Neumann--Dirichlet operator on an interval of length \(1/2\) gives
\[
L_2\ge 9\pi^2D_{\min}>22.2066099002.
\]
The existing Q1 interval enclosure gives \(R_1<20.9567972158\), hence \(R_1<L_2\).

For every \(i\ge2\), extend the first \(i\) left-half eigenfunctions and the first right-half eigenfunction by zero to the full interval. Their span has dimension \(i+1\), and its largest Rayleigh quotient is \(L_i\). The min--max principle therefore yields
\[
\boxed{\lambda_{i+1}\le L_i\qquad(i\ge2).}
\]

With \(c=\lambda_2\), \(\eta_i=\lambda_{i+1}-c\), and \(\sigma_i=L_i-c\), the combined right CDF transfer becomes
\[
\frac{K(s-c)\widehat\nu(s-c)}{M_XM_Z}
=\prod_{i\ge2}\frac{1+s/\sigma_i}{1+s/\eta_i},
\qquad 0<\eta_i\le\sigma_i.
\]
Each factor is the Laplace transform of a zero-inflated exponential \(B_iE_i\), with
\[
\mathbb P(B_i=1)=1-\frac{\eta_i}{\sigma_i},
\qquad E_i\sim\operatorname{Exp}(\eta_i).
\]
The Weyl laws give
\[
\frac{\eta_i}{\sigma_i}\longrightarrow
\left(\frac{\ell_X}{\ell_X+\ell_T}\right)^2<1,
\qquad
\sum_{i\ge2}\frac{1-\eta_i/\sigma_i}{\eta_i}<\infty.
\]
Thus \(F_T\) is the CDF of the almost-surely finite sum \(\sum_{i\ge2}B_iE_i\). A finite-prefix/tail argument shows that this sum has positive probability below every \(t>0\). Activating two fixed modes gives a continuous strictly positive subdensity; the Weyl bounds make the full characteristic function integrable, so the total law has a continuous density and its pointwise derivative is strictly positive. The normalizing product
\[
M_XM_Z=\prod_{i\ge2}\frac{1-c/L_i}{1-c/\lambda_{i+1}}
\]
converges to a positive finite limit. Consequently,
\[
\boxed{F_T(t)>0,\quad F_T'(t)>0,\quad M_Z>0
\qquad(t>0,\ \theta\in Q1).}
\]

The full proof is included as Supplementary Lemma S8.1.

## 3. Reverse-hazard gap through \(t=1/4\)

Set \(h_X=F_X'/F_X\), \(h_T=F_T'/F_T\), and \(\Delta=h_X'-h_T'\). The Q1 spectral product for \(F_X\) has factors
\[
K_i(s)=\frac{1+s/R_i}{1+s/\lambda_{i+1}},
\qquad \lambda_{i+1}\le R_i.
\]
Each factor is the Laplace transform of a zero-inflated exponential: it has an atom \(\lambda_{i+1}/R_i\) at zero and an exponential component of rate \(\lambda_{i+1}\) with probability \(1-\lambda_{i+1}/R_i\). Its CDF is
\[
F_i(t)=1-\left(1-\frac{\lambda_{i+1}}{R_i}\right)e^{-\lambda_{i+1}t},
\]
whose logarithm is concave on \(t>0\). The DRHR class (log-concave CDFs) is closed under convolution; see Marshall and Olkin, *Life Distributions* (2007), Proposition F.9. The infinite spectral sum is the weak limit of these finite convolutions, and log-concavity of the CDF is preserved in this limit. Consequently
\[
h_X'(t,\theta)\le0\qquad(t>0,\theta\in Q1).
\]

The Q1 interval cover establishes
\[
\Delta(t,\theta)>0\qquad(0<t\le1/4,\theta\in Q1).
\]
Its adjacent certificates are:
- \(0<t\le0.0015\): \(\Delta>0.0743691697220919589/t^3\);
- \([0.0015,0.025]\): 169 accepted rational panels;
- \([0.025,0.1046]\): 192 accepted rational panels;
- \([0.1046,0.25]\): 768 accepted rational panels.

The combined 960-panel ledger on \([1/40,1/4]\) has minimum outward lower bound
\[
\boxed{\min\underline\Delta>13.0535615320362788.}
\]
All panels pass, with no gaps, overlaps, failures, or unresolved boxes. Hence
\[
h_T'=h_X'-\Delta<0\qquad(0<t\le1/4,\theta\in Q1).
\]

## 4. Global sign of \(P_R\)

The unique simple moving threshold satisfies
\[
h_T(t_*(\theta),\theta)=\alpha(\theta),\qquad
\alpha=\lambda_2-L_1,\qquad 0.10460<t_*<0.10464.
\]
The exact factorization is
\[
P_R=C(\theta)e^{-\lambda_2t}F_T(t,\theta)
\bigl(h_T(t,\theta)-\alpha(\theta)\bigr),\qquad C(\theta)>0.
\]
Since \(h_T'<0\) through \(1/4\), \(P_R\) is positive before \(t_*\), vanishes at \(t_*\), and is negative from \(t_*\) to \(1/4\).

For \(t\ge1/4\), use the modal expansion
\[
P_R=\frac1{a_R}\sum_{n\ge2}c_{Rn}\lambda_n
\left(1-\frac{\lambda_n}{\lambda_1}\right)e^{-\lambda_nt}.
\]
The Q1 mode-2 intervals give \(c_{R2}>0\), \(\lambda_2>\lambda_1\), with
\[
|P_{R,2}(1/4)|a_R>0.03099733255369.
\]
The eigenfunction trace estimate and Neumann min--max bound give
\[
\sum_{n\ge3}|P_{R,n}(1/4)|a_R<0.00512442795335.
\]
Thus the mode-dominance margin exceeds \(0.02587290460034\). Higher-mode-to-mode-2 ratios decrease for \(t\ge1/4\), since \(\lambda_n\ge\lambda_3>\lambda_2\). Therefore
\[
P_R(t,\theta)<0\qquad(t\ge1/4,\theta\in Q1).
\]
Consequently \(P_L>0\), \(r(0+)=r(t_*)=0\), and \(r(t)<0\) for every \(t>t_*\).

## 5. Strict log-concavity and crossing count

The Q1 optical-origin, short-time, central response-jet, late compact, and threshold endpoint certificates give the continuous cover
\[
(\log r)_{tt}<0\qquad(0<t<t_*(\theta),\theta\in Q1).
\]
The optical-length intervals give
\[
\frac{\ell_T^2-\ell_X^2}{4}>0.03719008262258953167,
\]
so \(r(0+)=0\) uniformly on Q1.

For each fixed \(\theta\), strict log-concavity means \(\log r\) is strictly concave on \((0,t_*)\). Therefore every positive superlevel set of \(r\) is an interval, and the equation \(r=\gamma>0\) has at most two distinct positive-time solutions. Since \(P_L>0\), \(H'=P_L(r-\gamma)\) has at most two zeros. Two Rolle steps, first using \(H(0)=0\) and then using \(Y(0)=0\), transfer this bound through \(H\), \(J\), and \(Y\) to \(\Delta_{\rm cap}\).

Thus
\[
\boxed{\#\{t>0:A_L(t;\theta)=A_R(t;\theta)\}\le2
\qquad\forall\theta\in Q1.}
\]

Reference: A. W. Marshall and I. Olkin, *Life Distributions: Structure of Nonparametric, Semiparametric, and Parametric Families* (Springer, 2007), Proposition F.9.

\(\square\)