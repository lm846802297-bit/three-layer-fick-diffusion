# Robin Brascamp–Lieb: monotone correction-factor reduction

## 1. Purpose

For the fixed static equal-resistance three-layer Robin benchmark with \(\kappa=4\), the middle-time Brascamp–Lieb estimate needs a lower bound on the conditional central mass. The earlier route proposed a direct global oscillation bound for the correction factor. A sharper reduction is available: **the correction factor is monotone in the conditional split variable**, so its global oscillation is determined by its two endpoints.

This note gives the exact reduction, proves the two endpoint score signs on the short-time pieces using the existing transfer-matrix certificates, and records the remaining spectral interval checks. It does not claim the full middle-time certificate is complete.

## 2. Optical reference factors

Let
\[
d_X=\frac7{22},\qquad d_Z=\frac2{11},\qquad c=\lambda_2.
\]
Define
\[
b_X(t)=\frac{1}{\sqrt{\pi t}}e^{-d_X^2/(4t)},\qquad
g_X(t)=b_X'(t)
=\frac{d_X^2-2t}{4\sqrt{\pi}\,t^{5/2}}e^{-d_X^2/(4t)},
\]
and
\[
g_Z(t)=\frac{d_Z}{2\sqrt{\pi}\,t^{3/2}}e^{-d_Z^2/(4t)}.
\]
The exact Robin transfer-matrix factorizations have the form
\[
F_X(t)=K_Xe^{ct}b_X(t)M_X(t),\qquad
f_Z(t)=K_Ze^{ct}g_Z(t)M_Z(t),
\tag{2.1}
\]
where \(K_X,K_Z>0\) and the normalized correction factors satisfy
\[
M_X(0+)=M_Z(0+)=1.
\]

For \(u=tx\), \(v=t(1-x)\), the conditional density numerator is
\[
F_X(u)f_Z(v)
=K_XK_Ze^{ct}b_X(u)g_Z(v)\,M_X(u)M_Z(v).
\]
Thus the correction factor relative to the optical phase is
\[
\mathcal R_t(x)=K_XK_Ze^{ct}M_X(tx)M_Z(t(1-x)).
\tag{2.2}
\]

## 3. Exact monotone-likelihood-ratio identity

Define the two score differences
\[
\chi_X(s)=h_X(s)-(\log b_X)'(s),
\qquad
\chi_Z(s)=(\log f_Z)'(s)-(\log g_Z)'(s).
\tag{3.1}
\]
Differentiating (2.1) gives
\[
(\log M_X)'=\chi_X-c,\qquad
(\log M_Z)'=\chi_Z-c.
\]
Consequently,
\[
\boxed{
\frac1t\frac{\partial}{\partial x}\log\mathcal R_t(x)
=\chi_X(tx)-\chi_Z(t(1-x)).
}
\tag{3.2}
\]

This is the key structural reduction. If
\[
\boxed{\chi_X(s)>0,\qquad \chi_Z(s)<0,\qquad 0<s\le z_*,}
\tag{3.3}
\]
then \(\mathcal R_t(x)\) is strictly increasing on \(0<x<1\) for every \(0<t\le z_*\). Therefore
\[
\boxed{
\frac{\sup_{0<x<1}\mathcal R_t(x)}
{\inf_{0<x<1}\mathcal R_t(x)}
=\frac{\mathcal R_t(1)}{\mathcal R_t(0)}
=\frac{M_X(t)}{M_Z(t)}.
}
\tag{3.4}
\]
Moreover,
\[
\frac{d}{dt}\log\frac{M_X(t)}{M_Z(t)}
=\chi_X(t)-\chi_Z(t)>0.
\tag{3.5}
\]
Hence the endpoint ratio is increasing in \(t\). The global oscillation estimate is reduced to one scalar endpoint check:
\[
\boxed{\frac{M_X(z_*)}{M_Z(z_*)}<1.7.}
\tag{3.6}
\]

This replaces a two-variable global supremum/infimum problem by two one-dimensional score-sign certificates and one endpoint evaluation.

## 4. Short-time proof of \(\chi_X>0\)

For \(0<t\le 7.2\times10^{-4}\), the exact \(X_c\) transfer-matrix factorization gives
\[
f_X(t)=K_Xe^{ct}g_X(t)
\bigl[1+\delta_X(t)+\varepsilon_X(t)\bigr].
\tag{4.1}
\]
The rational convolution factors in the existing short-time certificate can be bounded at \(t_X=7.2\times10^{-4}\) by
\[
\begin{aligned}
&r_0<0.004592,\quad r_0'<6.469,\\
&r_\alpha<0.004526,\quad r_\alpha'<\frac2{d_X}=\frac{44}{7}<6.286,\\
&j<2.049\times10^{-5},\quad |j'|<0.07155,\\
&r_q<2.110\times10^{-5},\quad |r_q'|<0.07458.
\end{aligned}
\]
With the existing residue bounds \(|E|<6, |F|<9, |G|<8\), these imply
\[
|\delta_X(t)|<0.0040,\qquad
|\delta_X'(t)|<6.20,\qquad 0<t\le t_X.
\tag{4.2}
\]
The first reflected optical path has gap exponent
\[
\alpha_X^{\rm ref}
=\frac{(31/66)^2-(7/22)^2}{4}
=0.0298438934802571\ldots,
\]
so the same Bromwich estimate gives
\[
|\varepsilon_X(t)|<4.0\times10^{-16},\qquad
|\varepsilon_X'(t)|<6.0\times10^{-11}
\]
throughout this interval. Since \(c>15.80\),
\[
\frac{d}{dt}\log\frac{f_X(t)}{g_X(t)}
=c+\frac{\delta_X'(t)+\varepsilon_X'(t)}
{1+\delta_X(t)+\varepsilon_X(t)}
>9.5>0.
\tag{4.3}
\]
Thus \(f_X/g_X\) is strictly increasing.

Now \(F_X(t)=\int_0^t f_X(s)\,ds\) and \(b_X(t)=\int_0^t g_X(s)\,ds\), with \(g_X>0\) on this short-time interval. Since \(F_X/b_X\) is the \(g_X\)-weighted average of \(f_X/g_X\),
\[
\frac{F_X(t)}{b_X(t)}
\le \frac{f_X(t)}{g_X(t)}.
\]
It follows that
\[
\boxed{
\chi_X(t)=\frac{f_X(t)}{F_X(t)}
-\frac{g_X(t)}{b_X(t)}>0,
\qquad 0<t\le7.2\times10^{-4}.
}
\tag{4.4}
\]

### 4.1 Exact derivative bound for the auxiliary convolution

The auxiliary factor
\[
r_\alpha(t)=\frac{(g_d*h_\alpha)(t)}{g_d(t)},\qquad
h_\alpha=\mathcal L^{-1}\{(\sqrt p+\alpha)^{-1}\},
\]
satisfies the exact stronger bound
\[
\boxed{0\le r_\alpha'(t)\le\frac2d.}
\tag{4.5}
\]
Indeed, \(0\le h_\alpha(s)\le h_0(s)=1/\sqrt{\pi s}\). Put
\[
K_t(s)=\frac{g_d(t-s)}{g_d(t)}.
\]
For \(0<s<t\le7.2\times10^{-4}\),
\[
\partial_t\log K_t(s)
=q_d(t-s)-q_d(t)>0,\qquad
q_d(r)=(\log g_d)'(r),
\]
because
\[
q_d'(r)=\frac{3r-d^2}{2r^3}<0
\]
on this interval. Therefore
\[
r_\alpha'(t)
=\int_0^t h_\alpha(s)\partial_tK_t(s)\,ds
\le\int_0^t h_0(s)\partial_tK_t(s)\,ds
=\frac{d}{dt}\frac{(g_d*h_0)(t)}{g_d(t)}
=\frac2d.
\]
Thus the earlier \(6.30\) upper bound remains valid; a numerical differentiation that appeared to give approximately \(6.33\) was not reliable and is not needed.

## 5. Short-time proof of \(\chi_Z<0\)

For \(0<v\le v_0=0.0015\), reuse the existing \(Z_c\) reflection factorization
\[
f_Z(v)=K_Ze^{cv}g_Z(v)H_0(v)(1+\varepsilon(v)),
\]
\[
H_0=1-a_0r+b_0\ell-a_0b_0j,\qquad
a_0=\frac{16}{5},\quad 0<b_0<6.73.
\]
The exact integral (3.2) in the short-time reflection certificate is
\[
r(v)=\frac{2v}{\delta}I(v),\qquad
I(v)=\int_0^\infty e^{-x-\kappa(\sqrt{\delta^2+4vx}-\delta)}\,dx,
\quad \delta=\frac2{11}.
\]
Using
\[
\sqrt{\delta^2+4vx}-\delta\le\frac{2vx}{\delta},
\qquad
-I'(v)\le\frac{2\kappa}{\delta},
\]
we obtain
\[
r'(v)\ge
\frac{2}{\delta(1+2\kappa v/\delta)}
-\frac{4\kappa v}{\delta^2}
\ge9.5929,\qquad 0<v\le0.0015.
\tag{5.1}
\]
The existing certificate supplies
\[
|\ell'(v)|<0.45763,\qquad
|j'(v)|<0.0165,\qquad
H_0(v)>0.9470,
\]
and
\[
|\varepsilon(v)|<1.74\times10^{-4},\qquad
|\varepsilon'(v)|<2.920405.
\]
Also \(\ell(0)=0\), so \(\ell(v)<0.0006865\), hence
\[
H_0(v)<1.00462.
\]
Consequently,
\[
H_0'(v)
\le-a_0(9.5929)+6.73(0.45763)
+a_0(6.73)(0.0165)
<-27.2622.
\]
Since \(H_0'<0\),
\[
(\log H_0)'<\frac{-27.2622}{1.00462}<-27.1368.
\]
Therefore
\[
\begin{aligned}
\chi_Z(v)
&=c+(\log H_0)'(v)+(\log(1+\varepsilon))'(v)\\
&<15.81-27.1368+2.920913\\
&<-8.40<0.
\end{aligned}
\]
We have proved
\[
\boxed{\chi_Z(v)<0,\qquad 0<v\le0.0015.}
\tag{5.2}
\]

## 6. Remaining spectral interval checks

The short-time signs are now analytic. The remaining intervals are
\[
\chi_X(s)>0\quad(0.00072\le s\le z_*),
\qquad
\chi_Z(s)<0\quad(0.0015\le s\le z_*),
\tag{6.1}
\]
followed by the endpoint check (3.6).

The existing 300-mode high-precision probe, evaluated at 15 fixed points in each interval, gives the exploratory margins
\[
\min \chi_X=8.5535\ldots>0,
\qquad
\max \chi_Z=-14.1789\ldots<0.
\]
At the upper endpoint \(t=0.01103\), the same probe gives
\[
\frac{M_X(t)}{M_Z(t)}=1.6683758\ldots<1.7.
\]
These values are diagnostics, not interval certificates. The next certification should reuse the existing 82 full-spectrum enclosures for \(\chi_X\), the existing 50 right-half enclosures for \(\chi_Z\), and their analytic spectral tails. No new full-spectrum computation is required.

## 7. Consequence once the three scalar checks pass

If (6.1) and (3.6) are certified, then \(\mathcal R_t(x)\) is increasing and has oscillation ratio at most \(1.7\). For the optical reference distribution,
\[
q^2=\frac47\frac{x}{1-x}
\]
transforms the phase density into
\[
p_0(q)\propto e^{-\gamma(q^2+q^{-2})},
\qquad
\gamma=\frac7{484t},
\]
with exact normalization
\[
\int_0^\infty e^{-\gamma(q^2+q^{-2})}\,dq
=\frac{\sqrt\pi}{2\sqrt\gamma}e^{-2\gamma}.
\]
The existing conservative optical-phase estimate is
\[
P_0(0.48\le x\le0.92)>0.9067.
\]
The monotone correction-factor bound then gives
\[
\pi_t(0.48\le U_t/t\le0.92)
\ge
\frac{0.9067}{0.9067+1.7(1-0.9067)}
>0.8511.
\]
Combining this with a certified pointwise bound
\[
\mathcal H_t(xt)>1.19A(t)
\quad\text{on }x\in[0.48,0.92]
\]
would yield
\[
\mathbb E_{\pi_t}[\mathcal H_t(U_t)]
>1.0128A(t)>A(t),
\]
closing the Brascamp–Lieb middle-time inequality.

**Current status:** the exact monotone correction-factor identity and both short-time score signs are proved. The two remaining score-sign intervals, endpoint ratio, and three-slab curvature bounds remain to be interval-certified. No middle-time theorem is claimed yet.


## 8. Certification status audit (2026-11-29)

A later conversation message described the remaining score-sign intervals and the endpoint ratio as interval-certified. A repository audit shows that the claimed companion certificate source, input, native output, and provenance are not present on this research branch. No executable run output supporting those numerical claims is archived here. Those claims are therefore withdrawn and must not be cited as established results.

The results that remain established in this note are the exact monotone-likelihood-ratio identity (3.2), the endpoint reduction conditional on the two score signs, and the short-time analytic arguments in Sections 4–5. The following items remain open:

1. Certify \(\chi_X(s)>0\) on \([0.00072,z_*]\).
2. Certify \(\chi_Z(s)<0\) on \([0.0015,z_*]\).
3. Certify \(M_X(0.01103)/M_Z(0.01103)<1.7\).

The 300-mode probe is exploratory only. The middle-time correction-factor theorem is not yet established.


## 8.1 Current branch audit update (2026-12-03)

The current branch now contains the source, input, and native output for the
robin_brascamp_lieb_monotone_score_certificate. Their exact Git blob identifiers
are recorded in the file
robin_brascamp_lieb_monotone_score_certificate_provenance.json.
The original provenance sidecar was absent when this branch audit began. The
new sidecar is explicitly marked as a repository-audit reconstruction: it
records the exact stored artifacts and the execution environment reported by
the native output; it does not claim a fresh run. No roots or residues were
recomputed.

Accordingly, the earlier statement that the source, input, and native output
were absent applies to the earlier branch snapshot. The current endpoint
comparison reuses the stored K_Z and M_Z(t_0) interval endpoints, with their
artifact identities now recorded.
