# Robin sign-bias curvature competition: convexity of D

## 1. Definition and exact derivatives

For the aligned score minimum \(a=u_\psi\) and the unique delayed-score minimum \(z_*\), define
\[
L(r)=\log\frac{p_*(a+r)}{p_*(a-r)},\qquad
\mathcal D(r)=C_Z(z_*-r)-C_Z(z_*+r)
-\int_{a-r}^{a+r}h_X''(u)\,du.
\]
The exact identity is
\[
L''(r)=-\mathcal D(r).
\]
Writing \(h_X'=dh_X/du\), differentiation gives
\[
\boxed{
\mathcal D'(r)=
-C_Z'(z_*-r)-C_Z'(z_*+r)
-h_X''(a+r)-h_X''(a-r),
}
\tag{1.1}
\]
and
\[
\boxed{
\mathcal D''(r)=
C_Z''(z_*-r)-C_Z''(z_*+r)
-h_X'''(a+r)+h_X'''(a-r).
}
\tag{1.2}
\]
At the origin,
\[
\mathcal D(0)=0,\qquad
\mathcal D'(0)=2[-C_Z'(z_*)-h_X''(a)]=2\mathcal G_*.
\]
The corrected 100-mode calculation gives \(\mathcal G_*<0\), so \(\mathcal D\) initially decreases below zero.

At the other endpoint, the optical asymptotic \(C_Z(s)\sim d_Z^2/(2s^3)\) implies
\[
\mathcal D(r)\longrightarrow+\infty
\qquad(r\uparrow z_*).
\]
Therefore \(\mathcal D\) has at least one positive zero.

## 2. New structural reduction: strict convexity would prove a unique zero

If one can establish
\[
\boxed{\mathcal D''(r)>0,\qquad 0<r<z_*,}
\tag{2.1}
\]
then \(\mathcal D'\) is strictly increasing. Since
\[
\mathcal D'(0)=2\mathcal G_*<0
\]
and the optical singularity makes \(\mathcal D'(r)\to+\infty\), \(\mathcal D'\) has exactly one zero. Thus \(\mathcal D\) first decreases and then increases. With \(\mathcal D(0)=0\) and \(\mathcal D(z_*^-)=+\infty\), it follows that \(\mathcal D\) has exactly one nonzero zero, crossing from negative to positive.

Consequently \(L''=-\mathcal D\) changes exactly once from positive to negative. Since \(L'(0)>0\) and \(L'(z_*^-)=-\infty\), \(L'\) has exactly one zero; since \(L(0)=0\), \(L\) then has exactly one nonzero zero. This would prove a unique sign reversal of the conditional branch bias \(m(r)=\tanh(L(r)/2)\).

Thus the next sharp analytic target is (2.1), not global concavity of \(L\).

## 3. Corrected exploratory evaluation

The computation uses the correct base-score turning point defined by \(\psi_X'(a)=0\), not the minimum of \(q_X=(\log f_X)'\):
\[
\begin{aligned}
a&=0.0144307180068361996801201055074\ldots,\\
z_*&=0.0110231554306793050395557022530\ldots,\\
t_*&=a+z_*=0.0254538734375155047196758077604\ldots.
\end{aligned}
\]
The local coefficient is
\[
\mathcal G_*=-1419869.24261928693512\ldots,
\]
hence
\[
\mathcal D'(0)=2\mathcal G_*
=-2839738.48523857387024\ldots<0.
\]

A 100-mode, 60-decimal-digit exploratory evaluation finds:
\[
\begin{aligned}
r_{\min}&=0.00375048787927124709846\ldots,
&\mathcal D(r_{\min})&=-8138.72187902\ldots,\\
r_D&=0.00544947856263531526202\ldots,
&\mathcal D(r_D)&=0.
\end{aligned}
\]
The zero is located at
\[
\boxed{r_D/z_*=0.49436648125894108162\ldots.}
\]
Thus the numerical shape is consistent with a single minimum followed by one zero.

The second derivative was evaluated at 475 equally spaced radii covering
\[
0.002z_*\le r\le0.95z_*.
\]
No sign change was found. The smallest sampled value was
\[
\min_{\rm scan}\mathcal D''(r)
=3.36068977895\times10^6,
\]
at the first sample. The sampled minimum of \(\mathcal D''(r)/r\) was
\[
1.52437738907\times10^{11}.
\]
The local limit, independently evaluated by differentiating the spectral expression, was
\[
\boxed{
\lim_{r\downarrow0}\frac{\mathcal D''(r)}r
=\mathcal D'''(0)
=1.52426431132\times10^{11}>0.
}
\]
At three interior points, the analytic expression (1.2) agreed with numerical differentiation of (1.1) to approximately \(10^{-49}\).

The scan ends at \(0.95z_*\), rather than approaching the optical endpoint with a finite spectral truncation. The remaining interval requires a differentiated optical reflection estimate.

## 4. Spectral-moment form for a rigorous certificate

For \(Z\), define
\[
S_k(s)=\sum_{j\ge2}A_j\rho_j^k e^{-\rho_js}.
\]
Then
\[
C_Z(s)=\frac{S_1(s)^2}{S_0(s)^2}-\frac{S_2(s)}{S_0(s)}.
\]
Its second derivative can be written using \(m_k=S_k/S_0\):
\[
\boxed{
C_Z''(s)=
-m_4+4m_1m_3+3m_2^2+6m_1^4-12m_1^2m_2.
}
\tag{4.1}
\]
For \(X\), \(h_X'''\) follows from \(f_X,f_X',f_X'',f_X'''\) and \(F_X\):
\[
\boxed{
h_X'''=
\frac{f_X'''}{F_X}
-\frac{4f_Xf_X''+3(f_X')^2}{F_X^2}
+\frac{12f_X^2f_X'}{F_X^3}
-\frac{6f_X^4}{F_X^4}.
}
\tag{4.2}
\]
Equations (1.2), (4.1), and (4.2) give a direct route to interval certification of \(\mathcal D''\), reusing the existing roots and residues.

## 5. Fixed acceptance plan

The proof should be split into three regions:

1. **Origin:** factor \(\mathcal D''(r)=rE(r)\) and certify \(E(r)>0\) on a short interval using a Taylor enclosure around \(r=0\). The candidate value is \(E(0)=\mathcal D'''(0)>0\).
2. **Compact middle:** certify \(\mathcal D''>0\) on the remaining compact interval up to \(0.95z_*\), using outward-rounded Taylor boxes and differentiated Gaussian spectral tails.
3. **Optical endpoint:** for \(0.95z_*<r<z_*\), set \(s=z_*-r\) and use the differentiated reflection-path expansion to bound \(C_Z''(s)\) from below. The other terms in (1.2) remain regular on this region.

Acceptance criterion: every interval lower bound for the three regions is strictly positive. Until then, strict convexity of \(\mathcal D\) remains an exploratory conjecture, and uniqueness of the sign-bias zero remains unproved.

## 6. Computation provenance

The associated source, input, native output and provenance are archived alongside this note. The run used the existing characteristic-residue construction, 100 density modes, 60-digit mpmath arithmetic, floating root seeds refined with findroot, and no outward-rounded interval arithmetic. It reused the fixed benchmark spectrum and did not change the model parameters.

The numerical scan is evidence for the next interval certificate, not a proof of (2.1).
