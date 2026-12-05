# Robin short-time conditional-variance certificate via Brascamp-Lieb

## 1. The certified statement

Consider the fixed static equal-resistance three-layer Robin benchmark
\[
(w_1,D_1)=\left(\frac{25}{66},25\right),\qquad
(w_2,D_2)=\left(\frac4{33},\frac14\right),\qquad
(w_R,D_R)=\left(\frac12,1\right),\qquad \kappa=4.
\]
Let \(T_c=X_c+Z_c\), with \(X_c,Z_c\) independent, and write
\[
h_X=\frac{f_X}{F_X},\qquad h_T=\frac{f_T}{F_T},\qquad
A(u)=-h_X'(u),\qquad C(v)=-(\log f_Z(v))''.
\]
The present certificate proves the explicit short-time inequality
\[
\boxed{
h_X'(t)-h_T'(t)>\frac{0.017}{t^3},\qquad 0<t\le 10^{-4}.
}
\tag{1.1}
\]
No claim is made here for \(t>10^{-4}\). The proof uses the existing \(f_Z\) reflection certificate and does not recompute any spectral roots or scan a time grid.

## 2. Conditional variance and the Brascamp-Lieb reduction

Under the conditional law \(X_c+Z_c\le t\), put \(U_t=t-Z_c\). Its density is
\[
p_t(u)=\frac{F_X(u)f_Z(t-u)}{F_T(t)},\qquad 0<u<t.
\]
The exact conditional-variance identity is
\[
h_X'(t)-h_T'(t)
=\mathbb E_{\pi_t}[A(U_t)]-A(t)
-\operatorname{Var}_{\pi_t}(h_X(U_t)).
\tag{2.1}
\]
Moreover,
\[
-(\log p_t)''(u)
=-h_X'(u)-(\log f_Z)''(t-u)
=A(u)+C(t-u).
\tag{2.2}
\]
The spectral product for \(X_c\) factors into independent zero-inflated exponential variables. Each component CDF is log-concave, and the standard convolution-closure of decreasing reversed hazard rate gives \(h_X'\le0\), hence \(A\ge0\). The existing Robin reflection certificate proves \((\log f_Z)''<0\) on \((0,0.0015]\). Thus for \(0<t\le10^{-4}\), \(p_t\) is strictly log-concave and \(A+C>0\).

The one-dimensional Brascamp-Lieb variance inequality therefore gives
\[
\operatorname{Var}_{\pi_t}(g(U_t))
\le \mathbb E_{\pi_t}\left[
\frac{g'(U_t)^2}{-(\log p_t)''(U_t)}\right].
\]
Taking \(g=h_X\) yields
\[
\operatorname{Var}_{\pi_t}(h_X(U_t))
\le \mathbb E_{\pi_t}\left[
\frac{A(U_t)^2}{A(U_t)+C(t-U_t)}\right].
\]
Consequently,
\[
\boxed{
h_X'(t)-h_T'(t)
\ge \mathbb E_{\pi_t}\left[
\frac{A(U_t)C(t-U_t)}{A(U_t)+C(t-U_t)}\right]-A(t).
}
\tag{2.3}
\]
The use of \(g=h_X\), which diverges polynomially at the optical endpoint, is justified by smooth truncation and dominated convergence: the conditional density has the factor \(\exp[-d_X^2/(4u)]\) at \(u=0\) and \(\exp[-d_Z^2/(4(t-u))]\) at \(u=t\), which dominates the polynomial growth of \(h_X\) and its derivative.

## 3. Exact high-frequency factorization for \(X_c\)

The optical lengths of the three layers are
\[
\frac5{66},\qquad \frac{16}{66},\qquad \frac{33}{66},
\]
so the full optical length is \(9/11\), the right-half optical length is \(1/2\), and their difference is
\[
d:=d_X=\frac7{22}.
\]
Let \(q=\sqrt{s-c}\), where \(c=\lambda_2\), and denote the full characteristic determinant by \(\mathcal D_G\). Direct multiplication of the three hyperbolic transfer matrices gives
\[
\mathcal D_G(iq)
=\frac{33(q+4)(5q+4)}{80q}e^{9q/11}N_G(q),
\]
where
\[
\begin{aligned}
N_G(q)={}&1-\frac9{11}\frac{5q-4}{5q+4}e^{-5q/33}
-\frac3{11}e^{-16q/33}
+\frac13\frac{5q-4}{5q+4}e^{-7q/11}\\
&-\frac13\frac{q-4}{q+4}e^{-q}
+\frac3{11}\frac{q-4}{q+4}\frac{5q-4}{5q+4}e^{-38q/33}\\
&+\frac9{11}\frac{q-4}{q+4}e^{-49q/33}
-\frac{q-4}{q+4}\frac{5q-4}{5q+4}e^{-18q/11}.
\end{aligned}
\tag{3.1}
\]
For the right half,
\[
Y_R(iq)=\frac12e^{q/2}\left(1+\frac4q\right)N_R(q),\qquad
N_R(q)=1+\frac{q-4}{q+4}e^{-q}.
\tag{3.2}
\]
The root-removed spectral product then gives, after absorbing its positive normalization into \(K_X\),
\[
\boxed{
\widehat f_X(s)=K_X e^{-dq}
\frac{(q^2+\lambda_1)(q^2+c)}{(q^2+R_1)(q+\alpha)}
\frac{N_R(q)}{N_G(q)},\qquad \alpha=\frac45,
}
\tag{3.3}
\]
with \(K_X>0\).

The reused root enclosures imply \(15<c<16\) and \(20<R_1<21\). The first full eigenvalue satisfies \(5<\lambda_1<6\): interval evaluation gives
\[
\mathcal D_G(\sqrt5)>1.8907>0,
\qquad
\mathcal D_G(\sqrt6)<-0.2850<0,
\]
and the existing Sturm-Pruefer root indexing identifies this first sign-changing root as \(\lambda_1\).

Put
\[
R(q)=\frac{(q^2+\lambda_1)(q^2+c)}{(q^2+R_1)(q+\alpha)}.
\]
An exact partial-fraction decomposition is
\[
R(q)=q-\alpha+\frac{E}{q+\alpha}+\frac{Fq+G}{q^2+R_1},
\tag{3.4}
\]
where
\[
B=\lambda_1+c-R_1+\alpha^2,\quad
D=\lambda_1c+\alpha^2R_1,\quad
E=\frac{D+\alpha^2B}{R_1+\alpha^2},\quad
F=B-E,\quad G=-\alpha F.
\]
The coarse root bounds give
\[
|B|<3,\qquad |E|<6,\qquad |F|<9,\qquad |G|<8.
\tag{3.5}
\]

## 4. Explicit control of \(f_X\), \(F_X\), and \(A=-h_X'\)

Define
\[
g_d(t)=\frac{d}{2\sqrt\pi}t^{-3/2}e^{-d^2/(4t)},
\]
\[
g_q(t)=\mathcal L^{-1}\{\sqrt p\,e^{-d\sqrt p}\}
=\frac{d^2-2t}{4\sqrt\pi}t^{-5/2}e^{-d^2/(4t)},
\]
\[
b_d(t)=\mathcal L^{-1}\{p^{-1/2}e^{-d\sqrt p}\}
=\frac{1}{\sqrt{\pi t}}e^{-d^2/(4t)},
\qquad b_d'=g_q.
\]
Also let \(h_\alpha=\mathcal L^{-1}\{(\sqrt p+\alpha)^{-1}\}\), which is nonnegative. Inverting (3.4), and separating the reflection factor \(N_R/N_G-1\), gives
\[
\begin{aligned}
f_X(t)={}&K_Xe^{ct}\big[
 g_q-\alpha g_d
 +E(g_d*h_\alpha)
 +F(g_q*e^{-R_1\cdot})
 +G(g_d*e^{-R_1\cdot})\big]\\
&+f_{\rm ref}(t).
\end{aligned}
\tag{4.1}
\]
Write
\[
f_X(t)=K_Xg_q(t)m_X(t).
\]
The main correction is
\[
\delta(t)=-\alpha r_0+E r_\alpha r_0+F r_q+Gjr_0,
\]
where
\[
r_0=\frac{g_d}{g_q},\quad
r_\alpha=\frac{g_d*h_\alpha}{g_d},\quad
j=\frac{g_d*e^{-R_1\cdot}}{g_d},\quad
r_q=\frac{g_q*e^{-R_1\cdot}}{g_q}.
\]
For the only non-elementary ratio, use the positive mixture identity
\[
h_\alpha(t)=\int_0^\infty e^{-\alpha y}g_y(t)\,dy,
\qquad
(g_d*h_\alpha)(t)=\int_0^\infty e^{-\alpha y}g_{d+y}(t)\,dy.
\]
Consequently, after setting \(z=dy/(2t)\),
\[
r_\alpha(t)=\frac{2t}{d}\int_0^\infty
e^{-z}\left(1+\frac{2tz}{d^2}\right)
\exp\left[-\frac{tz^2}{d^2}-\frac{2\alpha tz}{d}\right]dz.
\]
Writing \(\beta=2t/d^2\), dropping the two nonpositive exponential corrections gives
\[
r_\alpha(t)\leq\frac{2t}{d}(1+\beta).
\]
Differentiating under the integral and using
\(\int_0^\infty z^ne^{-z}dz=n!\) gives
\[
|r_\alpha'(t)|\leq
\frac2d(1+\beta)+\frac{2t}{d}
\left[\frac{4+6\beta}{d^2}
+\frac{2\alpha}{d}(1+2\beta)\right].
\]
The right-hand sides increase on \((0,t_s]\). For \(t_s=10^{-4}\), interval evaluation gives
\[
r_\alpha<6.30\times10^{-4},\qquad |r_\alpha'|<6.33.
\]
Together with the elementary bounds for the other ratios,
\[
r_0<6.30\times10^{-4},\quad |r_0'|<6.32,
\]
\[
j<4\times10^{-7},\quad |j'|<0.01,
\qquad
r_q<4\times10^{-7},\quad |r_q'|<0.011.
\tag{4.2}
\]
For the last ratio, use
\[
r_q=\frac{4t^2}{d^2-2t}(1-R_1J),\qquad
J=\frac{b_d*e^{-R_1\cdot}}{b_d},
\]
with \(0\le J\le t\) and
\[
|J'|\le 1+R_1t+\frac{d^2}{4t}-\frac12.
\]
Equations (3.5) and (4.2) imply
\[
|\delta(t)|<0.0006,\qquad |\delta'(t)|<5.3.
\tag{4.3}
\]

### 4.1 The reflected part

The first nontrivial reflection in \(N_G\) has optical length \(5/33\). Hence
\[
d_r=d+\frac5{33}=\frac{31}{66},\qquad
\alpha_r=\frac{d_r^2-d^2}{4}=\frac{65}{2178}.
\]
For \(\Re q>0\), all reflection coefficients in (3.1)-(3.2) have modulus at most one, and the sum of the absolute coefficients in \(N_G-1\) is less than four. On the Bromwich line
\[
\Re p=\sigma=\frac{d_r^2}{4t^2},\qquad
q=\sqrt p,
\]
we have \(\Re q\ge d_r/(2t)\), \(|R(q)|<1.001|q|\), and
\[
\left|\frac{N_R(q)}{N_G(q)}-1\right|
\le 6e^{-5\Re q/33}.
\]
The already established elementary contour bound
\[
J_2(A):=\int_{-\infty}^{\infty}(1+v^2)
 e^{-A(\Re\sqrt{1+iv}-1)}\,dv
\le\frac{64}{\sqrt A},\qquad A\ge37,
\]
applies because \(A=d_r^2/(2t)>1100\) on the present interval. It gives, for \(n=0,1\),
\[
\frac{|f_{\rm ref}^{(n)}(t)|}{K_X}
\le C_n t^{-2n-5/2}e^{-d_r^2/(4t)},
\qquad C_0<2.4,\quad C_1<0.14.
\]
Since
\[
g_q(t)\ge\frac{d^2}{8\sqrt\pi}t^{-5/2}e^{-d^2/(4t)},
\]
we obtain
\[
\left|\frac{f_{\rm ref}}{K_Xg_q}\right|<400e^{-\alpha_r/t}<10^{-120},
\]
\[
\left|\left(\frac{f_{\rm ref}}{K_Xg_q}\right)'\right|
<31t^{-2}e^{-\alpha_r/t}<10^{-110}.
\tag{4.4}
\]
Combining (4.3)-(4.4),
\[
\boxed{
0.997<m_X(t)<1.003,\qquad |m_X'(t)|<23,
\quad 0<t\le10^{-4}.
}
\tag{4.5}
\]

### 4.2 From the density factor to the reverse-hazard slope

Because \(b_d'=g_q\),
\[
F_X(t)=K_Xb_d(t)\bar m(t),\qquad
\bar m(t)=\frac{1}{b_d(t)}\int_0^t g_q(s)m_X(s)\,ds.
\]
Thus \(0.997<\bar m<1.003\). The probability density \(g_q(s)/b_d(t)\) on \((0,t)\) has endpoint deficit bounded by
\[
\mathbb E[t-S]
=\int_0^t\frac{b_d(t-x)}{b_d(t)}\,dx
\le\frac{b_d(t)}{g_q(t)}
=\frac{4t^2}{d^2-2t}.
\]
Here \((\log b_d)'=d^2/(4t^2)-1/(2t)\) is decreasing on the interval, which gives the exponential bound on the ratio in the integral. Therefore
\[
\left|\frac{m_X(t)}{\bar m(t)}-1\right|<920t^2,
\qquad \frac{m_X(t)}{\bar m(t)}<1.001.
\tag{4.6}
\]
Set
\[
h_0(t)=\frac{g_q(t)}{b_d(t)}
=\frac{d^2-2t}{4t^2},
\]
\[
q_0(t)=(\log g_q)'(t)
=\frac{d^2}{4t^2}-\frac{5}{2t}-\frac{2}{d^2-2t}.
\]
Then
\[
h_X=h_0\frac{m_X}{\bar m},\qquad
(\log f_X)'=q_0+\frac{m_X'}{m_X},
\]
with
\[
h_0-q_0=\frac2t+\frac{2}{d^2-2t}.
\]
Using (4.5)-(4.6), \(|m_X'/m_X|<23.1\), and
\[
\frac2t+\frac{2}{d^2-2t}<\frac{2.002}{t},
\]
one obtains the explicit relative error
\[
\left|\frac{A(t)}{d^2/(2t^3)}-1\right|
\le \frac{t}{d^2}
+1.001(920)t^2
+\frac12(1.001)\frac{d^2}{4}(920)t
+\frac12(1.001)(23.1)t
<0.0034.
\]
In particular,
\[
\boxed{
0.995\frac{d_X^2}{2t^3}
<A(t)<
1.005\frac{d_X^2}{2t^3},
\quad 0<t\le10^{-4}.
}
\tag{4.7}
\]

## 5. Explicit lower bound for the \(Z_c\) curvature

Reuse the existing \(Z_c\) reflection certificate, which writes
\[
f_Z(v)=K_Ze^{cv}g_{d_Z}(v)H_0(v)(1+\varepsilon(v)),
\qquad d_Z=\frac2{11}.
\]
For \(v\le10^{-4}\), its positive convolution factors satisfy
\[
H_0(v)>0.9964,\qquad H_0(v)<1.000009,
\]
and the differentiated reflection remainder obeys
\[
|\varepsilon(v)|<73e^{-0.0195133/v}<1.4\times10^{-83}.
\]
The same certificate gives
\[
| (\log H_0)''(v)|<\frac{0.20}{v^2},\qquad
| (\log(1+\varepsilon))''(v)|<48411.
\]
Since
\[
(\log g_{d_Z})''=-\frac{d_Z^2}{2v^3}+\frac{3}{2v^2},
\]
we get
\[
C(v)\ge\frac{d_Z^2}{2v^3}-\frac{1.7}{v^2}-48411.
\]
On the central interval \(x\in[2/5,9/10]\), \(v=(1-x)t\le0.6t\le6\times10^{-5}\). Hence
\[
\frac{1.7/v^2+48411}{d_Z^2/(2v^3)}
=\frac{3.4v}{d_Z^2}+\frac{96822v^3}{d_Z^2}
<0.007,
\]
so, with room to spare,
\[
\boxed{
C(v)>0.99\frac{d_Z^2}{2v^3},\qquad v\le6\times10^{-5}.
}
\tag{5.1}
\]
For every \(0<v\le t\le10^{-4}\), the reused reflection certificate also gives \(C(v)>0\), as required for (2.2).

## 6. Concentration of the conditional law on a fixed central interval

The leading factors in \(F_X(u)f_Z(t-u)\) are
\[
b_{d_X}(u)g_{d_Z}(t-u)
\propto u^{-1/2}(t-u)^{-3/2}
\exp\left[-\frac{a}{u}-\frac{b}{t-u}\right],
\]
where
\[
a=\frac{d_X^2}{4}=\frac{49}{1936},\qquad
b=\frac{d_Z^2}{4}=\frac1{121}.
\]
With \(x=u/t\), the phase is
\[
\phi(x)=\frac ax+\frac b{1-x}.
\]
It has the unique minimum
\[
x_* =\frac{\sqrt a}{\sqrt a+\sqrt b}=\frac7{11},
\qquad \phi(x_*)=\frac1{16}.
\]
By (4.5) and the corresponding \(Z_c\) factor bounds, the exact conditional density differs from
\[
w(x)e^{-\phi(x)/t},\qquad
w(x)=x^{-1/2}(1-x)^{-3/2},
\]
by a multiplicative factor between \(0.99\) and \(1.01\).

For \(t\le10^{-4}\), the interval \([x_* -\sqrt t,x_*+\sqrt t]\) lies in \([0.6,0.67]\). On that interval, \(w(x)>4.8\) and \(\phi''(x)<0.7\). Therefore the normalizing integral is bounded below by
\[
I_{\rm loc}(t)>6.7\sqrt t\,e^{-\phi(x_*)/t}.
\]
For the left tail, monotonicity of \(\phi\) on \((0,x_* )\) gives
\[
I_L(t):=\int_0^{2/5}w(x)e^{-\phi(x)/t}dx
<2.8e^{-\phi(2/5)/t}.
\]
For the right tail, put \(y=1-x\); since \(x^{-1/2}<1.06\) on \([0.9,1)\),
\[
I_R(t):=\int_{9/10}^1w(x)e^{-\phi(x)/t}dx
<\frac{1.06t}{\sqrt{10}b}
 e^{-(a+10b)/t}.
\]
Both tail-to-local ratios increase on \((0,10^{-4}]\). At \(t=10^{-4}\), interval evaluation gives
\[
\frac{1.01}{0.99}\frac{I_L(t)+I_R(t)}{I_{\rm loc}(t)}
<2.785\times10^{-62}.
\]
Consequently,
\[
\boxed{
\pi_t\left(\frac25\le\frac{U_t}{t}\le\frac9{10}\right)>0.99,
\qquad 0<t\le10^{-4}.
}
\tag{6.1}
\]

## 7. Strict positive margin

On the central interval, (4.7) and (5.1) imply
\[
A(xt)\ge0.995\frac{d_X^2}{2x^3t^3},
\qquad
C((1-x)t)\ge0.99\frac{d_Z^2}{2(1-x)^3t^3}.
\]
Since \(AC/(A+C)\) is increasing in each positive argument,
\[
\frac{AC}{A+C}\ge\frac{1}{t^3D(x)},
\]
where
\[
D(x)=\frac{2x^3}{0.995d_X^2}
+\frac{2(1-x)^3}{0.99d_Z^2}.
\]
The function \(D\) is convex on \([2/5,9/10]\), so its maximum occurs at an endpoint. Exact rational evaluation gives
\[
\min_{[2/5,9/10]}\frac1{D(x)}
=\frac{1755180}{25511453}
>0.06879.
\]
Combining with (6.1),
\[
\mathbb E_{\pi_t}\left[\frac{AC}{A+C}\right]
>0.99\frac{1755180}{25511453}\frac1{t^3}.
\]
At the endpoint \(u=t\), (4.7) also gives
\[
A(t)<1.005\frac{d_X^2}{2t^3}
=\frac{9849}{193600}\frac1{t^3}.
\]
The difference of these two rational coefficients is
\[
\frac{99}{100}\frac{1755180}{25511453}
-\frac{9849}{193600}
=0.01723875697078627\ldots>0.017.
\]
Using (2.3), we obtain the announced theorem:
\[
\boxed{
h_X'(t)-h_T'(t)>\frac{0.017}{t^3}>0,
\qquad 0<t\le10^{-4}.
}
\tag{7.1}
\]

## 8. Literature and scope

The only general variance tool used is the classical Brascamp-Lieb inequality:

- H. J. Brascamp and E. H. Lieb, “On extensions of the Brunn-Minkowski and Prékopa-Leindler theorems, including inequalities for log concave functions, and with an application to the diffusion equation,” *Journal of Functional Analysis* **22** (1976), 366–389.
- A. Saumard and J. A. Wellner, “Log-concavity and strong log-concavity: A review,” *Statistics Surveys* **8** (2014), 45–114, DOI: 10.1214/14-SS107.

The new model-specific content is the exact Robin transfer-matrix factorization, the explicit derivative control of \(m_X\), the conditional concentration bound, and the strict coefficient \(0.017\). The proof is for the stated \(\kappa=4\) benchmark only.

## 9. Acceptance and reproducibility

The interval checker robin_brascamp_lieb_short_time_certificate.py uses 80-digit mpmath arithmetic and 70-digit interval arithmetic. It performs no root scan and no time-grid scan. It checks the coarse first-root endpoint signs, all partial-fraction and convolution constants, the reflected Bromwich remainder constants, the short-time curvature coefficients, the conditional tail bound, and the final rational margin. Its native output is robin_brascamp_lieb_short_time_certificate_output.txt; its exact scalar inputs are in robin_brascamp_lieb_short_time_certificate_input.json.

Acceptance was fixed in advance as:

1. \(0.995<A(t)/(d_X^2/(2t^3))<1.005\) on \((0,10^{-4}]\);
2. \(C(v)>0.99d_Z^2/(2v^3)\) for \(v\le6\times10^{-5}\);
3. conditional central probability greater than \(0.99\);
4. a strict final margin greater than \(0.017t^{-3}\).

All four checks pass. The source, input, output, and this document are hashed in the accompanying provenance record.
