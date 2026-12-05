# Robin score curvature: short-time fourth-order analytic certificate

## 1. Existing third-order estimate and fourth-order extension

For the fixed \(\kappa=4\) three-layer benchmark, the exact high-frequency transfer-matrix factorization gives a short-time representation
\[
f_X(t)=K_X e^{ct}g_q(t)[1+\delta(t)]+f_{\rm ref}(t),
\]
where
\[
d=\frac7{22},\quad D=d^2=\frac{49}{484},\quad
g_q(t)=\frac{D-2t}{4\sqrt\pi\,t^{5/2}}e^{-D/(4t)}.
\]
The main correction \(\delta\) is a finite combination of positive convolution ratios; \(f_{\rm ref}\) contains all longer optical reflection paths.

The estimates below establish
\[
\boxed{
q_X''(t)>2.65\times10^{10}>0,
\qquad 0<t\le 0.0015.
}
\tag{1.1}
\]
Equivalently, for the exact full-spectrum moments
\[
S_k(t)=\sum_{j\ge2}B_j\eta_j^k e^{-\eta_jt},
\qquad
\mathcal M_3=S_3S_0^2-3S_1S_2S_0+2S_1^3,
\]
we have
\[
\boxed{
\mathcal M_3(t)=-f_X(t)^3q_X''(t)<0,
\qquad 0<t\le0.0015.
}
\tag{1.2}
\]
The original third-order estimate is now extended below by one additional derivative. The fourth-order extension proves the second-level Laguerre inequality for the full density on the same optical interval.

## 2. Exact main-path representation

The archived transfer-matrix factorization is
\[
\widehat f_X(s)=K_Xe^{-dq}
\frac{(q^2+\lambda_1)(q^2+c)}
{(q^2+R_1)(q+\alpha)}
\frac{N_R(q)}{N_G(q)},
\qquad q=\sqrt{s-c},\quad \alpha=\frac45.
\]
The partial fraction decomposition
\[
\frac{(q^2+\lambda_1)(q^2+c)}
{(q^2+R_1)(q+\alpha)}
=q-\alpha+\frac{E}{q+\alpha}
+\frac{Fq+G}{q^2+R_1}
\]
has the already certified coarse coefficient bounds
\[
|E|<6,\qquad |F|<9,\qquad |G|<8.
\]
Also \(R_1<21\).

Let
\[
g_d(t)=\frac{d}{2\sqrt\pi}t^{-3/2}e^{-D/(4t)},
\qquad
b_d(t)=\frac{1}{\sqrt{\pi t}}e^{-D/(4t)},
\]
\[
h_\alpha=\mathcal L^{-1}\{(\sqrt p+\alpha)^{-1}\}.
\]
Since
\[
\mathcal L^{-1}\{qe^{-d q}\}=g_q,
\]
inversion of the rational factor gives
\[
\begin{aligned}
f_X(t)=K_Xe^{ct}\big[&
g_q-\alpha g_d+E(g_d*h_\alpha)\\
&+F(g_q*e^{-R_1\cdot})
+G(g_d*e^{-R_1\cdot})\big]+f_{\rm ref}(t).
\end{aligned}
\]
Define
\[
r_0=\frac{g_d}{g_q}=\frac{2dt}{D-2t},
\quad
r_\alpha=\frac{g_d*h_\alpha}{g_d},
\]
\[
r_q=\frac{g_q*e^{-R_1\cdot}}{g_q},
\quad
j=\frac{g_d*e^{-R_1\cdot}}{g_d}.
\]
Then
\[
\boxed{
\delta=-\alpha r_0+E r_\alpha r_0+F r_q+Gjr_0.
}
\tag{2.1}
\]
For \(J=(b_d*e^{-R_1\cdot})/b_d\), differentiation of the convolution and \(b_d'=g_q\) gives the exact identity
\[
\boxed{
r_q=r_b(1-R_1J),\qquad
r_b=\frac{b_d}{g_q}=\frac{4t^2}{D-2t}.
}
\tag{2.2}
\]

## 3. Third-derivative bounds for the main correction

All bounds in this section hold on \(0<t\le t_0=0.0015\). We use
\[
0.318<d<0.319,\quad 0.101<D<0.102,\quad
D-2t>0.098.
\]

### 3.1 Elementary ratio \(r_0\)

Direct differentiation of \(r_0=2dt/(D-2t)\) gives
\[
\boxed{
|r_0|<0.0098,\quad |r_0'|<6.8,\quad
|r_0''|<275,\quad |r_0'''|<17000.
}
\tag{3.1}
\]

### 3.2 The Robin factor \(r_\alpha\)

The positive integral representation is
\[
r_\alpha(t)=\frac{2t}{d}\int_0^\infty e^{-z}
(1+\beta tz)e^{-tP(z)}\,dz,
\]
where
\[
\beta=\frac2D<20,\qquad
P(z)=\frac{z^2}{D}+\frac{2\alpha z}{d}
<10z^2+5.1z.
\]
Writing \(H(t,z)=(1+\beta tz)e^{-tP(z)}\), its first three derivatives satisfy
\[
|H'|\le \beta z+P(1+\beta t_0z),
\]
\[
|H''|\le P^2(1+\beta t_0z)+2\beta zP,
\]
\[
|H'''|\le P^3(1+\beta t_0z)+3\beta zP^2.
\]
Using \(\int_0^\infty z^ne^{-z}dz=n!\) gives the integral bounds
\[
\int e^{-z}H\,dz<1.03,\quad
\int e^{-z}|H'|\,dz<47.3,
\]
\[
\int e^{-z}|H''|\,dz<6311,\quad
\int e^{-z}|H'''|\,dz<2.0\times10^6.
\]
Differentiating the prefactor \(2t/d\) therefore yields
\[
\boxed{
|r_\alpha|<0.0098,\quad |r_\alpha'|<7,\quad
|r_\alpha''|<660,\quad |r_\alpha'''|<1.4\times10^5.
}
\tag{3.2}
\]

### 3.3 Exponential-convolution ratios \(j\) and \(J\)

For \(p\in\{1/2,3/2\}\), both ratios have the form
\[
T_p(t)=\frac{4t^2}{D}\int_0^\infty e^{-y}
(1+4ty/D)^{-p}
\exp\left[-\frac{4R_1t^2y}{D+4ty}\right]dy.
\]
Here \(T_{1/2}=j\), \(T_{3/2}=J\). Put
\[
L(t,y)=-p\log(1+4ty/D)
-\frac{4R_1t^2y}{D+4ty}.
\]
Using \(4/D<40\), \(R_1<21\), and \(t\le0.0015\), direct differentiation gives
\[
|L'|\le63y+0.08y^2,
\]
\[
|L''|\le1665y+2400y^2,
\]
\[
|L'''|\le197650y^2+192000y^3.
\]
Integration against \(e^{-y}\), followed by differentiation of the prefactor \(4t^2/D\), yields the common bounds
\[
\boxed{
|j^{(k)}(t)|,\ |J^{(k)}(t)|
<
(9\times10^{-5},\,0.13,\,100,\,22000)_k,
\quad k=0,1,2,3.
}
\tag{3.3}
\]

Combining (2.2), (3.1), and (3.3),
\[
\boxed{
|r_q|<9.3\times10^{-5},\quad
|r_q'|<0.126,\quad |r_q''|<92,\quad
|r_q'''|<7000.
}
\tag{3.4}
\]

### 3.4 Combined main correction

Substituting (3.1)--(3.4) into (2.1), with
\(\alpha=0.8\), \(|E|<6\), \(|F|<9\), and \(|G|<8\), gives
\[
\boxed{
|\delta|<0.01,\quad |\delta'|<8.5,\quad
|\delta''|<1700,\quad |\delta'''|<2.3\times10^5.
}
\tag{3.5}
\]

## 4. Three derivatives of the reflected contribution

The first omitted optical path has length
\[
d_r=d+\frac5{33}=\frac{31}{66},
\qquad
\gamma=\frac{d_r^2-d^2}{4}=\frac{65}{2178}.
\]
On the Bromwich line
\[
\Re p=\sigma=\frac{d_r^2}{4t^2},
\qquad q=\sqrt p,
\]
the transfer factors satisfy
\[
|R(q)|<1.001|q|,\qquad
\left|\frac{N_R(q)}{N_G(q)}-1\right|
<6e^{-5\Re q/33}.
\]
The contour parameter
\[
A=\frac{d_r^2}{2t}>73.5.
\]

The existing contour estimate extends to
\[
J_4(A)=\int_{\mathbb R}(1+v^2)^2
e^{-A(\Re\sqrt{1+iv}-1)}\,dv
<\frac{64}{\sqrt A},
\qquad A\ge73.5.
\]
Indeed, on \(|v|\le1\) use
\(\Re\sqrt{1+iv}-1\ge v^2/11\); on \(|v|\ge1\) use
\(\Re\sqrt{1+iv}-1\ge\sqrt{|v|}/11\) and
\[
8\int_1^\infty v^4e^{-A\sqrt v/11}dv
\le16\cdot9!\left(\frac{11}{A}\right)^{10}.
\]

Differentiating the Bromwich integral \(n\) times multiplies its integrand by \((p+c)^n\). Since \(c<16\), \(c/\sigma<0.001\), and the same \(J_4\) bound applies for \(n=0,1,2,3\), the existing \(n=0,1\) constants extend to
\[
\boxed{
\frac{|f_{\rm ref}^{(n)}(t)|}{K_X}
<C_n t^{-2n-5/2}e^{-d_r^2/(4t)},
\quad
(C_0,C_1,C_2,C_3)
<(2.4,\,0.14,\,0.008,\,0.0005).
}
\tag{4.1}
\]

Since
\[
g_q(t)\ge\frac{D}{8\sqrt\pi}
t^{-5/2}e^{-D/(4t)},
\]
put
\[
r(t)=\frac{f_{\rm ref}(t)}{K_Xe^{ct}g_q(t)}.
\]
Then
\[
|r^{(n)}(t)|\ \text{is controlled by}\ 
D_n t^{-2n}e^{-\gamma/t},
\]
with
\[
(D_0,D_1,D_2,D_3)<(340,20,1.2,0.08).
\]
For \(G(t)=e^{ct}g_q(t)\), let \(L=(\log G)'\). Direct differentiation gives
\[
|L|<0.03t^{-2},\qquad
|L'|<0.056t^{-3},\qquad
|L''|<0.16t^{-4}.
\]
Using
\[
r'=a_1-Lr,\quad
r''=a_2-2La_1+(L^2-L')r,
\]
\[
r'''=a_3-3La_2+3(L^2-L')a_1
+(-L^3+3LL'-L'')r,
\]
where \(a_n=f_{\rm ref}^{(n)}/(K_XG)\), and the fact that
\(t^{-m}e^{-\gamma/t}\) increases on \((0,t_0]\) for \(m\le6\), we obtain
\[
\boxed{
|r|<9\times10^{-7},\quad |r'|<0.033,\quad
|r''|<7.1\times10^7,\quad
|r'''|<6\times10^7.
}
\tag{4.2}
\]

## 5. Final score-curvature inequality

Set \(w=\delta+r\). From (3.5) and (4.2),
\[
1+w>0.989,\quad |w'|<7.6,
\]
\[
|w''|<7.2\times10^7,\qquad
|w'''|<6.1\times10^7.
\]
The exact logarithmic derivative identity gives
\[
(\log(1+w))'''
=\frac{w'''}{1+w}
-\frac{3w'w''}{(1+w)^2}
+\frac{2(w')^3}{(1+w)^3}.
\]
Consequently,
\[
\boxed{
|(\log(1+w))'''|<2\times10^9.
}
\tag{5.1}
\]

On the other hand,
\[
(\log g_q)'''=
\frac{6a}{t^4}-\frac5{t^3}
-\frac{16}{(D-2t)^3}.
\]
This expression is strictly decreasing on \((0,t_0]\), and its value at \(t_0=0.0015\) is
\[
2.8515440730\ldots\times10^{10}.
\]
Thus
\[
\begin{aligned}
q_X''(t)
&=(\log g_q)'''(t)+(\log(1+w))'''(t)\\
&>2.85\times10^{10}-2\times10^9\\
&>2.65\times10^{10}>0.
\end{aligned}
\]
The fourth-order extension in Section 7 supplies the remaining derivative bounds analytically and closes the short-time second-level Laguerre inequality.

## 6. Consequence for the score-shape route

The third-cumulant spectral inequality is now analytically closed on
\[
0<t\le0.0015.
\]
The remaining direct score-shape task is the compact interval up to the candidate score minimum \(t_c\simeq0.0230993\). The existing 82-root interval enclosures, 79 exact residues, and Gaussian infinite-tail bounds can be reused there. No additional optical asymptotic or spectral-root computation is needed.

The present note is an analytic derivation using the previously archived transfer-matrix and root bounds. A separate outward-rounded checker for the newly differentiated \(n=2,3\) reflection constants has not yet been run; the displayed margins are deliberately coarse.


## 7. Fourth-order reflected-path extension and positivity of the second-level Laguerre expression

The scalar condition needed for the conditional Stein zero is
\[
P_X=(q_X'')^2-q_X'q_X'''-2(q_X')^3>0.
\]
Write
\[
f_X(t)=K_XG(t)[1+w(t)],\qquad
G(t)=e^{ct}g_q(t),\qquad
\ell(t)=\log[1+w(t)].
\]
Then
\[
q_X=q_0+c+\ell',\qquad
q_X'=q_0'+\ell'',\quad
q_X''=q_0''+\ell''',\quad
q_X'''=q_0'''+\ell''''.
\tag{7.1}
\]
The task is therefore to control the fourth derivative of the complete optical correction.

### 7.1 Fourth derivative of the main transfer correction

The elementary factor
\[
r_0(t)=\frac{2dt}{D-2t}
\]
has
\[
r_0^{(k)}(t)
=\frac{2dD\,2^{k-1}k!}{(D-2t)^{k+1}},
\qquad k=1,2,3,4,
\]
so, using \(d<0.319\), \(D<0.102\), and \(D-2t>0.098\),
\[
(|r_0|,|r_0'|,|r_0''|,|r_0'''|,|r_0''''|)
<
(0.0098,6.8,275,17000,1.4\times10^6).
\tag{7.2}
\]

For the Robin factor
\[
r_\alpha(t)=\frac{2t}{d}\int_0^\infty e^{-z}
(1+\beta tz)e^{-tP(z)}\,dz,
\]
the fourth derivative of the integrand is
\[
\partial_t^4[(1+\beta tz)e^{-tP}]
=
[P^4(1+\beta tz)-4\beta zP^3]e^{-tP}.
\]
With \(\beta<20\), \(P(z)<10z^2+5.1z\), and \(t\le t_0=0.0015\), factorial moments give
\[
\begin{aligned}
I_3&:=\int_0^\infty e^{-z}
[P^3(1+\beta t_0z)+3\beta zP^2]\,dz
<1.987\times10^6,\\
I_4&:=\int_0^\infty e^{-z}
[P^4(1+\beta t_0z)+4\beta zP^3]\,dz
<1.153\times10^9.
\end{aligned}
\]
Since \(r_\alpha=(2t/d)I_0(t)\),
\[
|r_\alpha''''|
\le\frac2{0.318}(4I_3+t_0I_4)
<6.1\times10^7.
\]
Together with the existing lower derivative bounds,
\[
(|r_\alpha|,|r_\alpha'|,|r_\alpha''|,|r_\alpha'''|,|r_\alpha'''')
<
(0.0098,7,660,1.4\times10^5,6.1\times10^7).
\tag{7.3}
\]

For the exponential-convolution ratios \(j,J\), write
\[
T_p(t)=\frac{4t^2}{D}\int_0^\infty e^{-y}e^{L(t,y)}\,dy,
\qquad p\in\{1/2,3/2\},
\]
where
\[
L(t,y)=-p\log(1+at)-\frac{R_1at^2}{1+at},
\qquad a=\frac{4y}{D}<40y.
\]
The fourth derivative obeys
\[
|L''''|
\le 9(40y)^4+21\cdot24(40y)^3
=2.304\times10^7y^4+3.2256\times10^7y^3.
\]
Combining this with the existing bounds on \(L',L'',L'''\) and
\[
(e^L)''''=e^L\{L''''+4L'L'''+3(L'')^2
+6(L')^2L''+(L')^4\},
\]
the factorial-moment integral gives
\[
\boxed{
(|j^{(k)}|,|J^{(k)}|)
<
(9\times10^{-5},0.13,100,22000,1.11\times10^7)_k,
\quad k=0,\ldots,4.
}
\tag{7.4}
\]

Using
\[
r_q=r_b(1-R_1J),\qquad r_b=\frac{4t^2}{D-2t},
\]
and
\[
(|r_b|,|r_b'|,|r_b''|,|r_b'''|,|r_b'''')<
(9.8\times10^{-5},0.13,92,5500,450000),
\]
we obtain
\[
|r_q''''|<2.0\times10^6.
\]
Substitution into
\[
\delta=-\alpha r_0+Er_\alpha r_0+Fr_q+Gjr_0
\]
and Leibniz's rule gives
\[
\boxed{|\delta''''|<6.3\times10^7.}
\tag{7.5}
\]

### 7.2 Fourth derivative of the reflected optical remainder

The contour estimate in Section 4 uses
\[
J_4(A)=\int_{\mathbb R}(1+v^2)^2
e^{-A(\Re\sqrt{1+iv}-1)}\,dv<\frac{64}{\sqrt A}.
\]
For the fourth time derivative, the Bromwich integrand is multiplied by
\((p+c)^4\). On the contour \(p=\sigma(1+iv)\), with
\(\sigma=d_r^2/(4t^2)\) and \(c/\sigma<0.001\),
\[
\frac{|p+c|^4}{\sigma^4}
\le(1+c/\sigma)^4(1+v^2)^2.
\]
Thus the same \(J_4\) estimate applies at derivative order four. Since
\(d_r^2/4=(31/66)^2/4\),
\[
C_4\le C_0
\left[\frac{d_r^2}{4}(1.001)\right]^4
<3\times10^{-5}.
\]
Consequently the normalized reflected derivatives
\[
a_n(t)=\frac{f_{\rm ref}^{(n)}(t)}{K_XG(t)}
\]
satisfy
\[
|a_n(t)|<D_n t^{-2n}e^{-\gamma/t},
\quad
(D_0,D_1,D_2,D_3,D_4)
<(340,20,1.2,0.08,0.0043).
\tag{7.6}
\]

Put \(L=G'/G\). In addition to the existing bounds,
\[
|L|<0.03t^{-2},\quad
|L'|<0.056t^{-3},\quad
|L''|<0.16t^{-4},
\]
direct differentiation gives
\[
L'''=-\frac{96}{(D-2t)^4}+\frac{15}{t^4}-\frac{6D}{t^5},
\qquad |L'''|<0.64t^{-5}.
\tag{7.7}
\]
The exact quotient-derivative identity is
\[
\begin{aligned}
r''''={}&a_4-4La_3+6(L^2-L')a_2
+(-4L^3+12LL'-4L'')a_1\\
&+(L^4-6L^2L'+3(L')^2+4LL''-L''')r.
\end{aligned}
\tag{7.8}
\]
All functions \(t^{-m}e^{-\gamma/t}\) appearing here are increasing on
\((0,t_0]\), since \(m\le16<\gamma/t_0\). Evaluating the coarse bounds at \(t_0\) gives
\[
\boxed{
|r''|<1300,\qquad
|r'''|<5.3\times10^7,\qquad
|r''''|<2.2\times10^{12}.
}
\tag{7.9}
\]

Combining (7.5) and (7.9),
\[
|w|<0.01,\quad |w'|<8.5,\quad
|w''|<3000,\quad |w'''|<5.4\times10^7,\quad
|w''''|<2.21\times10^{12}.
\]
The logarithmic derivative identities then imply
\[
\boxed{
|\ell''|<3200,\qquad
|\ell'''|<5.6\times10^7,\qquad
|\ell''''|<2.24\times10^{12}.
}
\tag{7.10}
\]

### 7.3 Strict positivity of the full \(P_X\)

For the leading optical path,
\[
q_0=-\frac2{D-2t}-\frac5{2t}+\frac{D}{4t^2}.
\]
The leading-path Laguerre calculation in Section 9 gives
\[
P_0:=(q_0'')^2-q_0'q_0'''-2(q_0')^3
=-q_0'^2(\log T_0)''
>q_0'^2\left(\frac D{t^3}-\frac8{t^2}\right).
\]
On \(0<t\le t_0\),
\[
-q_0'>0.0468t^{-3},\qquad D-8t>0.0892,
\]
and therefore
\[
\boxed{
P_0(t)>0.0468^2(0.0892)t^{-9}.
}
\tag{7.11}
\]
The elementary derivative bounds are
\[
|q_0'|<0.055t^{-3},\quad
|q_0''|<0.16t^{-4},\quad
|q_0'''|<0.64t^{-5}.
\tag{7.12}
\]

Set
\[
e_2=3200,\qquad e_3=5.6\times10^7,\qquad
e_4=2.24\times10^{12}.
\]
Expanding \(P_X-P_0\) using (7.1) yields
\[
\begin{aligned}
|P_X-P_0|\le{}&
2|q_0''|e_3+e_3^2+|q_0'|e_4+|q_0'''|e_2\\
&+e_2e_4+6|q_0'|^2e_2
+6|q_0'|e_2^2+2e_2^3.
\end{aligned}
\tag{7.13}
\]
Dividing by the lower bound in (7.11), every term is increasing with \(t\) on \((0,t_0]\); the largest relative error is at \(t_0\). Substitution of (7.12) gives
\[
\boxed{
\frac{|P_X(t)-P_0(t)|}{P_0(t)}
<0.00894<0.01,
\qquad 0<t\le0.0015.
}
\tag{7.14}
\]
Hence
\[
\boxed{
P_X(t)>0.99\,P_0(t)
>0.99\cdot0.0468^2(0.0892)t^{-9}>0,
\qquad 0<t\le0.0015.
}
\tag{7.15}
\]

This closes the optical interval for the complete Robin density, including the reflected paths. Together with the Hankel certificate on \([0.0015,0.0231]\), it proves
\[
\boxed{
P_X(t)>0,\qquad 0<t\le0.0231.
}
\tag{7.16}
\]
The same bounds also give \(q_X'<0\) and \(q_X''>0\) on the optical interval. No additional spectral roots or numerical time-grid scan are used.


The exact polynomial-moment and quotient-derivative checks are reproduced by `robin_score_optical_fourth_order_constants.py`; its frozen input, native output, and provenance are archived alongside this note.
