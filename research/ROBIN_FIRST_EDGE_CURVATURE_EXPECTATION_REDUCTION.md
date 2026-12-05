# First-edge crossing: curvature-expectation reduction without global log-concavity

## 1. Exact crossing criterion in terms of the interpolated density curvature

Write
\[
h_\theta=\frac{f_\theta}{F_\theta},\qquad
q_\theta=(\log f_\theta)',\qquad
A_\theta=-h_\theta',\qquad
C_\theta=-(\log f_\theta)''=-q_\theta',
\]
and
\[
r_\theta=h_\theta-q_\theta.
\]
The reverse-hazard identities give
\[
h_\theta'= -h_\theta r_\theta,\qquad A_\theta=h_\theta r_\theta.
\]
At a zero of \(Q_{u,\theta}=R_{u,\theta}''\), the exact crossing numerator is
\[
N_{u,\theta}=(u+h_\theta)h_\theta''-2A_\theta^2.
\]
The previously established gap factorization is
\[
\frac{N_{u,\theta}}{h_\theta}
=(u+h_\theta)(A_\theta-C_\theta)
+(u-h_\theta)r_\theta^2.
\]
Substitute \(A_\theta=h_\theta r_\theta\), and define
\[
\Gamma_{u,\theta}
=r_\theta\left[
h_\theta+\frac{u-h_\theta}{u+h_\theta}r_\theta
\right].
\]
Then
\[
\boxed{
N_{u,\theta}
=h_\theta(u+h_\theta)(\Gamma_{u,\theta}-C_\theta).
}
\tag{1.1}
\]
Consequently, at every zero of \(Q_{u,\theta}\),
\[
\boxed{
Q_{u,\theta}'=
\frac{u h_\theta(u+h_\theta)}
{(u+h_\theta)^2+A_\theta}
(\Gamma_{u,\theta}-C_\theta).
}
\tag{1.2}
\]
For the first spectral edge \(u=\rho_2\), every zero is an upward crossing precisely when
\[
\boxed{C_\theta(t)<\Gamma_{\rho_2,\theta}(t).}
\tag{1.3}
\]
The score floor \(q_\theta>-\rho_2\), together with \(r_\theta>0\), gives \(\Gamma_{\rho_2,\theta}>0\).

This is the direct curvature form of the covariance threshold: the condition
\(\operatorname{Cov}_{\pi^0}(q_X,L_\theta)>-\Gamma\) is exactly
\(-C_\theta>-\Gamma\).

## 2. Two exact conditional-curvature identities

For \(\theta>0\), define
\[
\pi^0_{t,\theta}(du)
=\frac{f_X(u)f_{Z_\theta}(t-u)}{f_\theta(t)}\,du,
\qquad 0<u<t.
\]
Let
\[
q_X(u)=(\log f_X(u))',\quad C_X(u)=-q_X'(u),
\]
\[
L_\theta(u)=(\log f_{Z_\theta})'(t-u),\quad
C_{Z_\theta}(s)=-(\log f_{Z_\theta}(s))''.
\]
Differentiating the convolution twice by assigning both derivatives to the \(X\)-factor gives
\[
\frac{f_\theta''(t)}{f_\theta(t)}
=\mathbb E_{\pi^0}\left[
\frac{f_X''(U)}{f_X(U)}
\right]
=\mathbb E_{\pi^0}[q_X'(U)+q_X(U)^2].
\]
Since \(q_\theta=\mathbb E_{\pi^0}q_X\), this yields
\[
\boxed{
C_\theta(t)
=\mathbb E_{\pi^0}[C_X(U)]
-\operatorname{Var}_{\pi^0}(q_X(U)).
}
\tag{2.1}
\]
Assigning the two derivatives to the \(Z_\theta\)-factor instead gives
\[
\boxed{
C_\theta(t)
=\mathbb E_{\pi^0}[C_{Z_\theta}(t-U)]
-\operatorname{Var}_{\pi^0}(L_\theta(U)).
}
\tag{2.2}
\]
The Robin optical endpoint suppression makes the boundary terms vanish for every fixed \(\theta>0\). The endpoint \(\theta=0\) is handled directly by \(C_0=C_X\).

In particular,
\[
\boxed{
C_\theta(t)
\le \mathbb E_{\pi^0}[C_X(U)]
\le \mathbb E_{\pi^0}[C_X^+(U)].
}
\tag{2.3}
\]
This gives a sufficient condition for the first-edge upward crossing:
\[
\boxed{
\mathbb E_{\pi^0_{t,\theta}}[C_X^+(U)]
<\Gamma_{\rho_2,\theta}(t).
}
\tag{2.4}
\]
Unlike the asymmetric Brascamp--Lieb route, (2.4) does not require the conditional density \(\pi^0_{t,\theta}\) to be log-concave.

## 3. Why the global Brascamp--Lieb convexity condition is too strong

The potential curvature of \(\pi^0_{t,\theta}\) is
\[
V_{t,\theta}''(u)=C_X(u)+C_{Z_\theta}(t-u).
\]
For the endpoint \(\theta=1\), the certified score-shape result for \(X\) gives a unique \(t_c<0.0231\) such that
\[
C_X(u)>0\ (u<t_c),\qquad C_X(u)<0\ (u>t_c).
\]
The certified \(Z\)-curvature theorem gives
\[
C_Z(s)>0\ (s<z_*),\qquad C_Z(s)<0\ (s>z_*),
\quad z_*\in(0.01102,0.01103).
\]
Therefore, whenever
\[
t>t_c+z_*,
\]
the interval
\[
t_c<u<t-z_*
\]
is nonempty, and on it both terms in \(V_{t,1}''(u)\) are strictly negative. Hence
\[
\boxed{
V_{t,1}''(u)<0
\quad\text{on a nonempty interval whenever }t>t_c+z_*.
}
\tag{3.1}
\]
Thus global log-concavity of \(\pi^0_{t,1}\) fails in this late-time region. The asymmetric Brascamp--Lieb estimate cannot serve as a uniform all-time proof without first showing that the first-edge zero set lies below this threshold. No such zero-set bracket is currently archived.

## 4. The replacement target: a fixed-\(X\) positive-curvature expectation

The score-shape certificate for the fixed \(\kappa=4\) benchmark proves that \(q_X'\) is strictly increasing up to its unique zero \(t_c<0.0231\), and is positive thereafter. Thus
\[
C_X^+(u)=C_X(u)\mathbf1_{(0,t_c)}(u).
\]
The first-edge problem is reduced to bounding
\[
\boxed{
I_X(t,\theta)
=\frac{
\displaystyle\int_0^{\min(t,t_c)}
f_X(u)C_X(u)f_{Z_\theta}(t-u)\,du
}{
f_\theta(t)
}.
}
\tag{4.1}
\]
It is sufficient to prove
\[
\boxed{
I_X(t,\theta)<\Gamma_{\rho_2,\theta}(t)
}
\tag{4.2}
\]
on the zero set \(Q_{\rho_2,\theta}(t)=0\).

This target has three advantages:

1. \(C_X\) is fixed and its positive support is confined to the certified early interval \((0,t_c)\).
2. The negative variance in (2.1) has already been discarded in the favorable direction.
3. No sign-shape assumption on \(C_{Z_\theta}\) and no global convexity of the conditional density are needed.

For \(t>t_c\), the numerator in (4.1) is supported on a fixed interval independent of \(t\) and \(\theta\). Its optical endpoint behavior is integrable because
\[
f_X(u)C_X(u)
## 5. Exact symbolic verification and current status

The algebraic crossing factorization and both equivalent expressions for \(\Gamma\) were checked by SymPy. The two conditional-curvature identities (2.1)--(2.2) follow directly from differentiating the convolution twice and using \(f''/f=(\log f)''+[(\log f)']^2\).

Established:
- exact first-edge criterion \(C_\theta<\Gamma_{\rho_2,\theta}\);
- exact conditional-curvature representations (2.1) and (2.2);
- sufficient fixed-\(X\) bound (2.4);
- obstruction to global conditional log-concavity at \(\theta=1\) for \(t>t_c+z_*\).

Still open:
- interval bound for \(I_X(t,\theta)\) on the first-edge zero set;
- a uniform bracket for that zero set over \(\theta\in[0,1]\).

The next calculation should target (4.1), not the global sign of \(C_X+C_{Z_\theta}\).


## 6. Diagnostic update: retain the conditional variance

The sufficient condition (2.4) discards the negative variance in the exact identity (2.1). A new theta=1 finite-mode diagnostic finds
\[
I_{X,\mathrm{comp}}\simeq4.7805\times10^4,
\qquad
\Gamma_{\rho_2,1}\simeq1.6147\times10^4,
\]
so the bound \(I_X<\Gamma\) is not the appropriate target.

Instead retain
\[
C_\theta=I_X-\operatorname{Var}_{\pi^0}(q_X).
\]
A monotone-score partition yields the exact lower-bound structure
\[
\operatorname{Var}_{\pi^0}(q_X)
\ge\sum_{i<j}p_ip_j
[q_X(x_i)-q_X(x_{j-1})]^2.
\]
The theta=1 400-mode diagnostic gives a 2000-bin value \(3.2947\times10^4\), compared with the compact-integral requirement \(I_{X,\mathrm{comp}}-\Gamma\simeq3.1658\times10^4\). The diagnostic margin is approximately \(1.289\times10^3\) before the remaining optical endpoint tails.

This changes the preferred proof target: certify the variance lower bound and the full \(I_X\) upper bound together. The simple expectation-only condition (2.4) is retained as an algebraic sufficient condition, but is no longer the primary route. See ROBIN_FIRST_EDGE_VARIANCE_PRESERVING_REDUCTION.md.

The theta=1 computation is exploratory: its spectral roots, residues, finite-product tail, quadrature remainders, and optical endpoint tails still require outward interval certification.
