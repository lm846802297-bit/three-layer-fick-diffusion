# Corrected D-convexity recheck and interval isolation of the aligned branch-bias zero

## 1. Audit of the endpoint comparison

The endpoint proof uses 290 boxes on
\[
0<s=z_*-r\le 0.00145,\qquad \Delta s=5\times10^{-6}.
\]
On each box \(I_j=[s_j^-,s_j^+]\), it computes
\[
M_j=
\underbrace{\frac{6(2/11)^2}{(s_j^+)^5}
-\frac9{(s_j^+)^4}
-3.63139734024589142289108734849\times10^9
-2.42791553909100911180503539\times10^{13}}_{\text{optical lower bound}}
-\sum_{\nu=1}^3\sup_{I_j}|R_\nu|,
\]
where
\[
(R_1,R_2,R_3)=
\left(C_Z''(2z_*-s),\,
h_X'''(a+z_*-s),\,
h_X'''(a-z_*+s)\right).
\]
Every subtraction is performed box by box. The minimum same-box margin is
\[
\boxed{\min_j M_j
=2.827602139275431698588869972942896132416\times10^{12}>0.}
\]

The largest regular-term bound and the smallest optical lower bound occur in different boxes, so comparing those two global extrema is not a valid test of the boxwise inequalities. The actual worst box is \(j=289\):
\[
I_{289}=[0.001445,0.001450].
\]
Its optical lower bound is \(4.62591763399596877\times10^{12}\), and its same-box regular sum is \(1.79831549472053707\times10^{12}\), leaving the positive margin above. The largest regular sum occurs instead in box \(j=0\), where the optical lower bound is approximately \(6.3456674380141\times10^{25}\).

Thus the 290-box optical endpoint comparison passes.

## 2. Correction to the compact bridge Taylor remainder

The 11-box compact bridge uses Taylor remainders involving \(h_X^{(5)}\). An independent symbolic audit found that the fifth-derivative polynomial previously used in the bridge source was incorrect. Write
\[
r_k(t)=\frac{f_X^{(k)}(t)}{F_X(t)},\qquad r_k'=r_{k+1}-r_kr_0.
\]
The correct fifth derivative is
\[
\begin{aligned}
h_X^{(5)}={}&r_5-6r_0r_4-15r_1r_3-10r_2^2
+30r_0^2r_3+120r_0r_1r_2+30r_1^3\\
&-120r_0^3r_2-270r_0^2r_1^2
+360r_0^4r_1-120r_0^6.
\end{aligned}
\]
The corrected formula, together with the \(C_Z'''\), \(C_Z''''\), and \(h_X''''\) recurrences, passes exact SymPy differentiation checks.

After replacing the incorrect remainder polynomial and rerunning all 11 bridge boxes, the minimum lower bound is
\[
\boxed{
2.391749453770368891564475252901983865922\times10^{13}>0.
}
\]
The bridge therefore remains strictly positive with the corrected derivative.

Combining this corrected bridge, the 290-box endpoint comparison, and the previously archived compact interval certificate gives
\[
\boxed{\mathcal D''(r)>0,\qquad 0<r<z_*.}
\]
The existing full-spectrum interval for \(\mathcal D'(0)<0\), and the optical limit \(\mathcal D(r)\to+\infty\), then establish the unique positive root \(r_D\). Its existing sign bracket is unchanged:
\[
r_D\in(
0.00544947856263531526201977653670049939194086619,\,
0.00544947856263531526202655280027853379465341277).
\]

## 3. Interval isolation of the aligned branch-bias zero

At \(t_{\rm al}=a+z_*\), define the log branch odds
\[
G(r)=
\log\frac{F_X(a+r)}{F_X(a-r)}
+\log\frac{f_Z(z_*-r)}{f_Z(z_*+r)}.
\]
Then \(m(r)=\tanh(G(r)/2)\), so \(G(r)=0\) is equivalent to \(m(r)=0\).

Using the full root/residue intervals and analytic Gaussian spectral tails, outward interval bisection gives
\[
\boxed{
\begin{aligned}
r_m\in(&0.0102512769475528722366852729663833088125102221965789794921875,\\
&0.01025127694755287223703221766157867023139260709285736083984375).
\end{aligned}
}
\]
The bracket width is \(3.4694469519536142\times10^{-22}\).

At the lower endpoint, \(G\) and the direct product difference
\[
F_X(a+r)f_Z(z_*-r)-F_X(a-r)f_Z(z_*+r)
\]
are strictly positive. At the upper endpoint, both are strictly negative. This independently confirms the root enclosure.

The uniqueness of this nonzero root follows from the corrected global \(\mathcal D\)-convexity theorem and the exact identity \(G''=-\mathcal D\). Consequently,
\[
m(r)>0\quad(0<r<r_m),\qquad
m(r)<0\quad(r_m<r<z_*).
\]

## 4. Reproducibility and scope

The endpoint and root scripts use the archived full-spectrum interval dependency: 102 \(X\) roots with Sturm indexing, 150 right-half \(Z\) roots with Prüfer phase indexing, interval residues, and analytic Gaussian tails. The run used Python 3.13.5, mpmath 1.3.0, NumPy 2.3.5, SciPy 1.17.0, 60-digit outward interval arithmetic, 90-digit root refinement, Linux x86_64, five visible CPU cores, and no GPU.

The branch-bias root is an aligned-time auxiliary quantity. Its isolation completes the numerical partition of the two asymmetry regions; the sign of the full aligned-time interpolation-score covariance still requires the quantitative covariance inequality.
