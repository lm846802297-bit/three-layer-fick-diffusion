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
Its coefficients are explicitly
\[
\ell_1(\theta)=-\frac45-\frac{16}{5}\theta,
\]
and, for \(m\ge1\),
\[
\ell_{2m}(\theta)
=\frac{(-1)^{m+1}}m
\left[
G^m-B^m+\theta(B^m-L^m)
\right],
\qquad
\ell_{2m+1}=0\quad(m\ge1).
\]
The exponential-series recurrence
\[
n c_n(\theta)=\sum_{k=1}^n k\ell_k(\theta)c_{n-k}(\theta)
\]
was evaluated using exact rational interval arithmetic for the frozen \(G,B,L\) intervals. Bernstein coefficients in \(\theta\in[0,1]\) give the following outward bounds for \(n=1,\ldots,16\):
\[
\begin{aligned}
(|c_1|,\ldots,|c_{16}|)<(&4,\ 14.786,\ 27.481,\ 311.742,\\
&498.200,\ 6533.000,\ 9118.299,\ 136910.745,\\
&174479.483,\ 2869210.698,\ 3418156.928,\\
&60129466.706,\ 68215013.846,\ 1260121039.546,\\
&1373976886.797,\ 26408101074.203).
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
Combining (2.1), (2.2), and (3.2), the exact-Fraction coefficient bounds through \(n=16\), and a geometric Cauchy tail (ratio below \(0.182\) from \(n=32\) onward), gives the 80-digit Decimal enclosures
\[
\boxed{
\begin{aligned}
|W_\theta|&<0.066249,\\
t|W_\theta'|&<0.072477,\\
t^2|W_\theta''|&<0.014106,\\
t^3|W_\theta'''|&<0.006004,\\
t^4|W_\theta''''|&<0.005366.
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
q_2<0.021131,\qquad
q_3<0.010882,\qquad
q_4<0.009737.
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
\mathcal R_{\mathrm{main}}<0.805763<1.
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
W_0&<0.06629547720853,\\
W_1&<0.07253575116944,\\
W_2&<0.01429212679087,\\
W_3&<0.00721936275373.
\end{aligned}
\]
Applying the logarithmic derivative identities directly to
\(F/F_0=1+W\), rather than adding separate logarithmic corrections, gives
\[
\boxed{
q_2^{(\mathrm{main}+n_1)}<0.02134201692431,\qquad
q_3^{(\mathrm{main}+n_1)}<0.01223703946311.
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
q_2<0.021343,\qquad q_3<0.012238.
}
\]
Thus the full optical tail \(u\ge4\) satisfies the two-sided elasticity condition
\[
\boxed{2.96834375\le e_\theta(t)\le3.0497491.}
\]
The exact-rational source, input, outward summary and provenance are archived in
robin_elasticity_complete_optical_q2q3_bounds.*. The optical-tail part of the two-sided elasticity proof is closed; only the compact continuous Arb cover remains.
