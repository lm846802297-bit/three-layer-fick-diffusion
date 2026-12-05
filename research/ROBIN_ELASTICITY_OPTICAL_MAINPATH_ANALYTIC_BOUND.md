# Analytic fourth-order bound for the Robin CDF optical main path

## 1. CDF-normalized rational transfer factor

The CDF contour factor is taken from `cdf_factor` in `certify_first_edge_continuation.py`. Set
\[
h=\frac{\sqrt t}{u+iy},\qquad
d_\theta=\frac7{22}+\frac{2\theta}{11},\qquad
t=\frac{d_\theta^2}{4u^2}.
\]
Removing the reflected optical factors \(e_1,e_2,e_3\) from that exact CDF factor leaves
\[
R_X(h)=\frac{1+G h^2}{(1+\frac45h)(1+B h^2)},
\]
and
\[
R_Z(h)=
\frac{1+\frac45h}{1+4h}
\frac{1+B h^2}{1+L h^2}.
\]
Here the frozen outward constants are
\[
G\in[5.85153416378,5.85153416390],
\]
\[
B\in[4.57785945620680872^2,\;4.57785945620680874^2],
\]
\[
L\in[14.2330872273,14.2330872276].
\]
Thus the non-reflected interpolation-family CDF factor is exactly
\[
\boxed{R_\theta(h)=R_X(h)R_Z(h)^\theta.}
\tag{1.1}
\]
The separate constant \(C\) appearing in the density transfer factor cancels from the CDF normalization; it is not present in (1.1).

## 2. Uniform Taylor coefficient bounds

Write
\[
R_\theta(h)=\sum_{n=0}^\infty c_n(\theta)h^n,\qquad c_0=1.
\]
The logarithm is affine in \(\theta\):
\[
\log R_\theta(h)=\log R_X(h)+\theta\log R_Z(h).
\]
The complete coefficients at every order are
\[
\ell_n^X=
\frac{(-1)^n}{n}\left(\frac45\right)^n
+\mathbf 1_{2\mid n}\frac{(-1)^{m+1}}m(G^m-B^m),
\]
\[
\ell_n^Z=
\frac{(-1)^n}{n}\left[4^n-\left(\frac45\right)^n\right]
+\mathbf 1_{2\mid n}\frac{(-1)^{m+1}}m(B^m-L^m),
\qquad m=n/2\text{ for even }n,
\]
and
\[
\boxed{\ell_n(\theta)=\ell_n^X+\theta\ell_n^Z.}
\]
The linear denominator factors contribute at every order.
The exponential-series recurrence
\[
n c_n(\theta)=\sum_{k=1}^n k\ell_k(\theta)c_{n-k}(\theta)
\]
was evaluated using exact rational interval arithmetic for the frozen \(G,B,L\) intervals. Bernstein coefficients in \(\theta\in[0,1]\) give the following outward bounds for \(n=1,\ldots,16\):
\[
\begin{aligned}
(|c_1|,\ldots,|c_{16}|)<(&4,\ 14.465264,\ 30.473788,\ 307.300166,\\
&964.762108,\ 6437.368322,\ 8644.427758,\ 134908.324143,\\
&234978.641486,\ 2827245.300663,\ 2678063.042087,\\
&59250007.099870,\ 57723470.180215,\ 1241690382.490772,\\
&1115859033.070546,\ 26021853532.306165).
\end{aligned}
\tag{2.1}
\]

For the Cauchy tail, on \(|h|=1/8\), the same frozen intervals imply
\[
|R_X(h)|<1.804,\qquad |R_Z(h)|<3.756.
\]
The analytic logarithm is single-valued in this disk, so
\[
|R_\theta(h)|\le |R_X(h)|\max(1,|R_Z(h)|)<9.
\]
Cauchy's estimate therefore gives
\[
\boxed{|c_n(\theta)|\le9\cdot8^n\quad(n\ge0,\ 0\le\theta\le1).}
\tag{2.2}
\]

## 3. Exact inverse-Laplace ratio and derivative envelope

The leading CDF transform is proportional to
\[
q^{-1}e^{-d_\theta q},\qquad q=\sqrt{s-c},
\]
whose inverse is
\[
F_{\theta,0}(t)=C_\theta t^{-1/2}e^{-\beta_\theta/t},
\qquad \beta_\theta=d_\theta^2/4.
\]
For \(n\ge1\), define
\[
r_n(t)=
\frac{\mathcal L^{-1}[q^{-n-1}e^{-d_\theta q}](t)}
{F_{\theta,0}(t)}.
\]
Fractional integration and the substitution \(z=\beta_\theta(1/s-1/t)\) give the exact positive integral
\[
\boxed{
r_n(t)=
\frac{(t/\sqrt{\beta_\theta})^n}{\Gamma(n/2)}
\int_0^\infty z^{n/2-1}e^{-z}
\left(1+\frac{tz}{\beta_\theta}\right)^{-(n+1)/2}dz.
}
\tag{3.1}
\]
Differentiating the integrand \(k\) times and using \(t/\beta_\theta=1/u^2\le1/16\) yields
\[
\boxed{
t^k|r_n^{(k)}(t)|
\le
\left(\frac{t}{\sqrt{\beta_\theta}}\right)^n C_{n,k},
}
\tag{3.2}
\]
where
\[
C_{n,k}=
\sum_{j=0}^{\min(k,n)}
\binom{k}{j}
n_{\underline j}
\left(\frac{n+1}{2}\right)^{\overline{k-j}}
16^{-(k-j)}
\left(\frac n2\right)^{\overline{k-j}}.
\]
For \(u\ge4\),
\[
\frac{t}{\sqrt{\beta_\theta}}
=\frac{\sqrt{\beta_\theta}}{u^2}
\le\frac1{64},
\]
uniformly in \(\theta\), since \(\beta_\theta\le1/16\).

The rational main-path correction to the CDF is
\[
W_\theta(t)=\sum_{n\ge1}c_n(\theta)r_n(t).
\]
Combining (2.1), (2.2), and (3.2), the exact-Fraction coefficient bounds through \(n=16\), and a geometric Cauchy tail (ratio below \(0.181944\) from \(n=32\) onward), gives the 80-digit Decimal enclosures
\[
\boxed{
\begin{aligned}
|W_\theta|&<0.066167118,\\
t|W_\theta'|&<0.072302414,\\
t^2|W_\theta''|&<0.013897523,\\
t^3|W_\theta'''|&<0.005935498,\\
t^4|W_\theta''''|<0.005392485.
\end{aligned}}
\tag{3.3}
\]
In particular \(1+W_\theta>0\). For
\[
\ell_{\theta,\mathrm{main}}=\log(1+W_\theta),
\qquad q_k=t^k|\ell_{\theta,\mathrm{main}}^{(k)}|,
\]
the logarithmic derivative identities give
\[
\boxed{
q_2<0.020876935,\qquad
q_3<0.010741135,\qquad
q_4<0.009693689.
}
\tag{3.4}
\]

## 4. Consequence for the elasticity perturbation

The leading optical CDF has
\[
\mathcal K_{\theta,0}=\beta_\theta t^{-6}>0.
\]
The previously derived exact perturbation estimate is
\[
\frac{|\mathcal K_\theta-\mathcal K_{\theta,0}|}
{\mathcal K_{\theta,0}}
\le
30q_2+14q_3+2q_4+
\frac{q_2q_3+q_3^2+q_2q_4}{16}.
\]
Substitution of (3.4) gives
\[
\boxed{
\mathcal R_{\mathrm{main}}<0.796106<1.
}
\tag{4.1}
\]
Therefore the **non-reflected rational optical main path** has strictly positive increasing-elasticity numerator throughout \(u\ge4\), uniformly in \(\theta\).

This is not yet the full optical-tail certificate: the reflected factors \(e_1,e_2,e_3\) were removed in (1.1). The remaining task is to bound their contribution to the dimensionless correction jets and show that the combined right-hand side remains below one. The available margin for that step is the difference \(1-0.805763>0.1942\), with the nonlinear dependence handled by re-evaluating the full expression after adding reflected-jet bounds.

## 5. Verification scope

- Exact rational interval arithmetic: transfer Taylor coefficients \(c_1,\ldots,c_{16}\).
- Cauchy coefficient tail: \(|c_n|\le9\cdot8^n\).
- Exact positive integral representation: \(r_n\).
- 80-digit Decimal: derivative envelopes and the main-path perturbation ratio.
- No spectral roots were recomputed.
- No Arb interval calculation of the reflected contribution was performed.


## 4.1 Explicit remaining reflection budget

The main-path bounds leave the following exact acceptance test for the reflected correction. If
\[
\delta q_k=t^k|\ell_{\theta,\mathrm{ref}}^{(k)}|,
\qquad k=2,3,4,
\]
then the total logarithmic correction satisfies \(q_k^{\rm total}\le q_k^{\rm main}+\delta q_k\). Substituting the main-path upper bounds (3.4), the sufficient condition
\[
\boxed{\delta q_2,\delta q_3,\delta q_4\le0.004}
\tag{4.2}
\]
gives
\[
\mathcal R_{\rm total}
\le0.989786837831<1.
\]
Thus the remaining reflected-path proof has a concrete uniform target: each of its second-, third-, and fourth-order dimensionless logarithmic derivative bounds must be at most \(4\times10^{-3}\). This target is for the full \(e_1,e_2,e_3\) combination, including the \(\theta\)-dependent cancellations in \(n_1\) and \(v_2\).


## 7. Corrected reflection bound with the main-path coefficient convolution

A re-audit of the earlier standalone first-reflection calculation found that the inverse-Laplace correction must include the product of the main-path factor \(R_\theta(h)\) with the reflected factor. The earlier \(w(h)\)-only estimate is retained as a local factor diagnostic and is not used as the full CDF reflection certificate.

The corrected exact-rational calculation expands
\[
R_\theta(h)\,n_1^{\theta-1}
=R_\theta(h)\sum_{m\ge0}
\frac{(1-\theta)_m}{m!}
\left(\frac9{11}w(h)e^{-L_1q}\right)^m,
\qquad L_1=\frac5{33}.
\]
For \(m=1\), coefficients \(c_0,\ldots,c_{16}\) of \(R_\theta\) are bounded by the Bernstein enclosure already used in the main-path certificate, and are convolved with the exact absolute coefficient bounds of \(w(h)\). The remaining coefficient tail uses
\[
|R_\theta(h)|<9,\qquad
\left|\frac9{11}w(h)\right|\le1
\quad (|h|=1/8),
\]
so its Cauchy coefficient bound is \(9\,8^n\).

For every \(m\ge2\), the same Cauchy bound applies directly to
\(R_\theta(h)(9w(h)/11)^m\). The shifted exponential parameter obeys
\[
z_m=u^2\left[\left(1+\frac{mL_1}{d_\theta}\right)^2-1\right]
\ge16\left[\left(1+\frac{10m}{33}\right)^2-1\right].
\]
The \(m\ge2\) series is summed with an exact rational geometric majorant. The resulting outward bounds for the dimensionless CDF derivatives \(W^{(k)}\), \(k=0,1,2,3\), after adding the main path and all \(n_1^{\theta-1}\) powers, are
\[
\begin{aligned}
W_0&<0.06629547713705,\\
W_1&<0.07253575014861,\\
W_2&<0.01429211401859,\\
W_3&<0.00721922681597.
\end{aligned}
\]
Applying the logarithmic derivative identities directly to
\(F/F_0=1+W\), rather than adding separate logarithmic corrections, gives
\[
\boxed{
q_2^{(\mathrm{main}+n_1)}<0.02134200307320,\qquad
q_3^{(\mathrm{main}+n_1)}<0.01223689059424.
}
\]
The remaining budgets for the \(v_2/e_2\), \(v e_3\), and associated transmission-denominator contributions are therefore
\[
\boxed{
\delta q_2<6.579831\times10^{-4},\qquad
\delta q_3<7.629606\times10^{-4}.
}
\]

The calculation uses only exact Fraction arithmetic and 80-digit Decimal output. Its source, input, native output and provenance are archived as
robin_elasticity_first_reflection_full_mainpath_bounds.*.

**Scope:** this closes the main-path convolution with every power in \(n_1^{\theta-1}\). The \(v_2/e_2\) and \(v e_3\) paths and the remaining transmission-matrix denominator terms are still required for the complete optical-tail certificate.


## 8. Complete optical-tail closure

The remaining \(v_2/e_2\), \(v e_3\), and final transmission-denominator contributions are now included. Write the exact residual factor as
\[
G_\theta(y,z)=
(1+y)^\theta(1-z)^{-\theta}
\frac{1+z}{(1+y/3)\left[1-\frac{1/3+y}{1+y/3}z\right]},
\qquad y=v_2,\quad z=v e_3.
\]
On the Cauchy polydisk \(|y|,|z|\le1/2\),
\[
|G_\theta(y,z)|\le\frac{54}{5}<11,
\]
so its Taylor coefficients satisfy
\[
|g_{ab}(\theta)|\le11\,2^{a+b}.
\]
The remaining rational prefactors obey
\[
|R_2(h,e_1)|<\frac{21}{20},\qquad |v(h)|\le3
\quad (|h|=1/8,\ |e_1|\le1/10).
\]
After expanding \(R_2^a\) in \(e_1\), every residual path has length
\[
L=aL_2+bL_3+(m+k)L_1,\qquad a+b\ge1,
\]
and its coefficient is bounded by
\[
99\left(\frac{21}{10}\right)^a6^b10^k.
\]
The path sum is controlled by the four exact geometric ratios \(r_1,r_2,r_3,r_{L_3}\), yielding \(M_{\rm path}<1000\). The shifted inverse-Laplace derivative envelope then gives
\[
t^k|W_{\rm other}^{(k)}|<3\times10^{-10},
\qquad k=0,1,2,3.
\]
Combining these residual jets with the main-path-plus-\(n_1\) CDF jets and propagating through \(\log(1+W)\) gives the complete bounds
\[
\boxed{
q_2<0.021342004,\qquad q_3<0.012236891.
}
\]
Thus the full optical tail \(u\ge4\) satisfies the two-sided elasticity condition
\[
\boxed{2.96834375\le e_\theta(t)\le3.0497491.}
\]
The exact-rational source, input, outward summary and provenance are archived in
robin_elasticity_complete_optical_q2q3_bounds.*. The optical-tail part of the two-sided elasticity proof is closed; only the compact continuous Arb cover remains.


## 9. Corrected optical-origin curvature certificate

For the two endpoints \(\theta=1\) and \(\theta=0\), write
\[
h_T-\alpha=\frac{\beta_T}{t^2}(1+z_T),\qquad
h_X+\beta=\frac{\beta_X}{t^2}(1+z_X),
\]
where
\[
z_\theta(t)=-\frac{t}{2\beta_\theta}
+\frac{\lambda_\theta t^2}{\beta_\theta}
+\frac{t^2}{\beta_\theta}\ell_\theta'(t).
\]
The common \(2/t^2\) terms cancel exactly:
\[
\mathcal R=(\log(1+z_T))''-(\log(1+z_X))''.
\]
The exact identities are
\[
z_\theta'=-\frac1{2\beta_\theta}
+\frac{2\lambda_\theta t+2t\ell_\theta'+t^2\ell_\theta''}{\beta_\theta},
\]
\[
z_\theta''=
\frac{2\lambda_\theta+2\ell_\theta'
+4t\ell_\theta''+t^2\ell_\theta'''}{\beta_\theta}.
\]

The corrected all-order coefficient recurrence, exact inverse-Laplace derivative envelopes, and the complete reflected-path coefficient sum give, on \(0<t\le1/6400\),
\[
|W|<0.003943,\qquad
|\ell_T'-c_1/\sqrt{\beta_T}|<0.285,
\]
\[
|\ell_X'-c_1/\sqrt{\beta_X}|<0.232,
\]
\[
|\ell_T''|<2449,\quad |\ell_T'''|<555826,\qquad
|\ell_X''|<2211,\quad |\ell_X'''|<475287.
\]
The reflected contribution to the unweighted derivative bounds
\((W,W',W'',W''')\) is below
\[
(2.68\times10^{-82},\ 3.31\times10^{-76},\
4.09\times10^{-70},\ 5.05\times10^{-64}).
\]

Using the outward spectral intervals for \(\lambda_T=L_1\) and
\(\lambda_X=R_1\), the resulting estimates are
\[
z_T''<-22.7484,\qquad z_X''>1185.2922,
\]
\[
|z_T|<0.001262,\quad |z_X|<0.003113,\quad
|z_X'|<20.08094.
\]
Therefore
\[
(\log(1+z_T))''<-22.7198,\qquad
(\log(1+z_X))''>775.8494,
\]
and
\[
\boxed{\mathcal R(t)<-798.56,\qquad 0<t\le1/6400.}
\]
This is a uniform continuous bound on the origin neighborhood.
