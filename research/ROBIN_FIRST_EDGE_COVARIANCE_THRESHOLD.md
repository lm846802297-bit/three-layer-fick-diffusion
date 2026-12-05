# First-edge crossing: exact covariance threshold

## 1. Conditional score identities

Fix \(t>0\) and an interpolation parameter \(\theta>0\). Write
\[
h_\theta=\frac{f_\theta}{F_\theta},\qquad
q_\theta=(\log f_\theta)',\qquad
A_\theta=-h_\theta',\qquad
C_\theta=-q_\theta'.
\]
Let
\[
L_\theta(u)=\ell_{Z_\theta}(t-u),
\qquad \ell_{Z_\theta}=(\log f_{Z_\theta})'.
\]
The two conditional laws are
\[
\pi^-_{t,\theta}(du)
=\frac{F_X(u)f_{Z_\theta}(t-u)}{F_\theta(t)}\,du,
\qquad
\pi^0_{t,\theta}(du)
=\frac{f_X(u)f_{Z_\theta}(t-u)}{f_\theta(t)}\,du.
\]
They are related by the exact size-bias identity
\[
\pi^0_{t,\theta}(du)
=\frac{h_X(u)}{h_\theta(t)}\,\pi^-_{t,\theta}(du).
\]

Their logarithmic time derivatives are
\[
\partial_t\log\pi^-_{t,\theta}(u)=L_\theta(u)-h_\theta(t),
\]
\[
\partial_t\log\pi^0_{t,\theta}(u)=L_\theta(u)-q_\theta(t).
\]
Since
\[
\mathbb E_{\pi^-}h_X=\mathbb E_{\pi^-}L_\theta=h_\theta,
\qquad
\mathbb E_{\pi^0}q_X=\mathbb E_{\pi^0}L_\theta=q_\theta,
\]
differentiation gives
\[
\boxed{
h_\theta'=\operatorname{Cov}_{\pi^-}(h_X,L_\theta),
\qquad
q_\theta'=\operatorname{Cov}_{\pi^0}(q_X,L_\theta).
}
\tag{1.1}
\]
Consequently,
\[
A_\theta-C_\theta
=\operatorname{Cov}_{\pi^0}(q_X,L_\theta)
-\operatorname{Cov}_{\pi^-}(h_X,L_\theta).
\]

The size-bias relation also gives
\[
\mathbb E_{\pi^-}[h_XL_\theta]
=h_\theta\mathbb E_{\pi^0}[L_\theta]
=h_\theta q_\theta.
\]
Therefore the covariance difference collapses to
\[
\boxed{
A_\theta-C_\theta
=h_\theta(h_\theta-q_\theta)
+\operatorname{Cov}_{\pi^0}(q_X,L_\theta).
}
\tag{1.2}
\]
With \(r_\theta=h_\theta-q_\theta\), this is
\[
A_\theta-C_\theta=h_\theta r_\theta+
\operatorname{Cov}_{\pi^0}(q_X,L_\theta).
\]

This is the key reduction: the difference of two covariances under different conditional measures becomes one covariance under the density-conditioned measure plus an explicit positive term.

## 2. Exact first-edge covariance threshold

At a zero of \(Q_{u,\theta}=R_{u,\theta}''\), the crossing numerator is
\[
N_{u,\theta}=(u+h_\theta)h_\theta''-2A_\theta^2.
\]
The exact reverse-hazard-gap factorization is
\[
\frac{N_{u,\theta}}{h_\theta}
=(u+h_\theta)(A_\theta-C_\theta)
+(u-h_\theta)r_\theta^2.
\]
Insert (1.2):
\[
\boxed{
\frac{N_{u,\theta}}{h_\theta}
=(u+h_\theta)\operatorname{Cov}_{\pi^0}(q_X,L_\theta)
+r_\theta\left[h_\theta(u+h_\theta)
+(u-h_\theta)r_\theta\right].
}
\tag{2.1}
\]

For the first spectral edge \(u=\rho_2\), define
\[
\boxed{
\Gamma_\theta(t)
=r_\theta\left[
h_\theta+
\frac{\rho_2-h_\theta}{\rho_2+h_\theta}r_\theta
\right]
=
\frac{r_\theta\,[2\rho_2h_\theta+
(h_\theta-\rho_2)q_\theta]}
{\rho_2+h_\theta}.
}
\tag{2.2}
\]
The score floor \(q_\theta>-\rho_2\), together with \(r_\theta>0\), implies \(\Gamma_\theta>0\). Indeed:
- if \(h_\theta\ge\rho_2\), use \(r_\theta<h_\theta+\rho_2\);
- if \(h_\theta\le\rho_2\), use \(q_\theta<h_\theta\), which follows from \(r_\theta>0\).

Thus the first-edge zero is an upward crossing exactly when
\[
\boxed{
\operatorname{Cov}_{\pi^0_{t,\theta}}
(q_X(U),L_\theta(U))>-\Gamma_\theta(t).
}
\tag{2.3}
\]
This is the sharpened target. It is more precise than imposing
\(A_\theta-C_\theta>(h_\theta^2-\rho_2^2)_+\), which is only a sufficient bound obtained by discarding the actual value of \(r_\theta\).

## 3. Exact cross-curvature kernel

Let \(P^0_{t,\theta}\) be the CDF of \(\pi^0_{t,\theta}\), and define
\[
K^0_{t,\theta}(u,v)
=P^0_{t,\theta}(u\wedge v)
\left[1-P^0_{t,\theta}(u\vee v)\right].
\]
Hoeffding's covariance identity gives
\[
\operatorname{Cov}_{\pi^0}(q_X,L_\theta)
=\iint K^0_{t,\theta}(u,v)
q_X'(u)L_\theta'(v)\,du\,dv.
\]
Since
\[
q_X'(u)=-C_X(u),\qquad
L_\theta'(v)=C_{Z_\theta}(t-v),
\]
we obtain
\[
\boxed{
\operatorname{Cov}_{\pi^0}(q_X,L_\theta)
=-\iint K^0_{t,\theta}(u,v)
C_X(u)C_{Z_\theta}(t-v)\,du\,dv.
}
\tag{3.1}
\]
The first-edge condition is therefore equivalent to
\[
\boxed{
\iint K^0_{t,\theta}(u,v)
C_X(u)C_{Z_\theta}(t-v)\,du\,dv
<\Gamma_\theta(t).
}
\tag{3.2}
\]
This preserves the signed curvature product and the full conditional covariance kernel. It is the natural object for spectral pairing and interval bounds.

## 4. Reusable literature: asymmetric Brascamp--Lieb covariance estimate

Carlen, Cordero-Erausquin and Lieb, *Asymmetric Covariance Estimates of Brascamp--Lieb Type and Related Inequalities for Log-concave Measures*, Ann. Inst. H. Poincaré Probab. Stat. 49 (2013), DOI [10.1214/11-AIHP462](https://doi.org/10.1214/11-AIHP462), prove in one dimension the \(p=\infty\) estimate
\[
|\operatorname{Cov}_\mu(g,h)|
\le
\left(\int |g'(u)|\,d\mu(u)\right)
\sup_u\frac{|h'(u)|}{V''(u)}
\]
for \(d\mu\propto e^{-V(u)}du\) with \(V''>0\). The full text is available at [CoChat](https://app.cochat.ai/from/chatgpt/fetch/papers/10.1214/11-aihp462).

For the present conditional density,
\[
d\pi^0_{t,\theta}(u)\propto
f_X(u)f_{Z_\theta}(t-u)\,du,
\]
its potential curvature is
\[
V_{t,\theta}''(u)
=C_X(u)+C_{Z_\theta}(t-u).
\]
If this is strictly positive on \((0,t)\), the asymmetric estimate gives
\[
\left|\operatorname{Cov}_{\pi^0}(q_X,L_\theta)\right|
\le
\left(\int_0^t |C_X(u)|\,d\pi^0(u)\right)
\sup_{0<u<t}
\frac{|C_{Z_\theta}(t-u)|}
{C_X(u)+C_{Z_\theta}(t-u)}.
\]
Swapping the two functions gives the companion bound
\[
\left|\operatorname{Cov}_{\pi^0}(q_X,L_\theta)\right|
\le
\left(\int_0^t |C_{Z_\theta}(t-u)|\,d\pi^0(u)\right)
\sup_{0<u<t}
\frac{|C_X(u)|}
{C_X(u)+C_{Z_\theta}(t-u)}.
\]
Taking the smaller bound produces a concrete sufficient condition for (2.3).

The convexity condition \(C_X+C_{Z_\theta}>0\) and the resulting numerical bound have not yet been certified on the first-edge zero set. This is the next finite analytic verification; if it fails on part of the domain, the exact kernel formula (3.1) remains available for a signed-region treatment.

## 5. Verification status and next target

The algebraic identities (1.2), (2.1), and (2.2) have been checked independently by exact SymPy simplification.

The remaining proof target is to establish (2.3) on
\[
Q_{\rho_2,\theta}(t)=0,\qquad 0<\theta\le1.
\]
The first candidate is the asymmetric Brascamp--Lieb envelope above, after certifying \(C_X+C_{Z_\theta}>0\). The exact cross-curvature kernel (3.1) is the fallback if the global log-concavity condition is not available.

No global single-peakedness claim is made by this auxiliary lemma.
