# A spectral-minimum common-kernel factorization for asymmetric two-sided Robin diffusion

**Status:** benchmark-specific residual-measure bound and infinite spectral-factor one-crossing theorem proved; general TP3 and (m)-sign-change extensions remain exploratory, 2026-12-11  
**Scope:** one-dimensional regular diffusion in natural scale, with two partially absorbing Robin boundaries  
**Manuscript policy:** this note does not modify the frozen Journal of Statistical Physics submission or the current three-layer Fick--Robin manuscript.

## 1. Main finding

A common positive kernel can be constructed for the two conditional boundary-capture time distributions even when the left and right media are different and their subinterval spectra cross.

The construction uses the pointwise minimum of the two conditional subinterval eigenvalue sequences. It removes the global spectral-ordering assumption that was used in the earlier one-sided delay factorization.

Let
\[
0<y<L,
\]
and consider the natural-scale diffusion
\[
\partial_t p(x,t)=\frac{1}{m(x)}\,\partial_x^2p(x,t),
\qquad 0<x<L,
\]
with \(m\in L^\infty(0,L)\) and
\[
0<m_-\le m(x)\le m_+<\infty.
\]
The backward Robin conditions are
\[
u'(0)=a u(0),\qquad -u'(L)=b u(L),\qquad a,b>0.
\]
A particle is released at \(y\). Let \(P_L,P_R\) be its eventual left and right absorption probabilities, and let \(T_L,T_R\) be the corresponding capture times conditional on the absorbing side.

Define three positive Sturm--Liouville spectra:

- \(\lambda_n\): full interval \([0,L]\), Robin--Robin;
- \(\ell_n\): left interval \([0,y]\), Robin at \(0\), Dirichlet at \(y\);
- \(r_n\): right interval \([y,L]\), Dirichlet at \(y\), Robin at \(L\).

All sequences are indexed increasingly, starting at \(n=1\).

The normalized conditional capture-time transforms are
\[
\mathbb E(e^{-pT_L}\mid L)
=\prod_{n=1}^{\infty}
\frac{1+p/r_n}{1+p/\lambda_n},
\qquad
\mathbb E(e^{-pT_R}\mid R)
=\prod_{n=1}^{\infty}
\frac{1+p/\ell_n}{1+p/\lambda_n}.
\tag{1}
\]
These are the canonical-product representations obtained from the endpoint resolvent and the full Robin characteristic function.

## 2. The spectral-minimum construction

The min--max principle gives
\[
\boxed{\lambda_n\le \ell_n,\qquad \lambda_n\le r_n
\quad\text{for every }n.}
\tag{2}
\]
For example, a left Robin--Dirichlet eigenfunction can be extended by zero from \([0,y]\) to \([0,L]\). Since it vanishes at \(y\), the extension belongs to the full \(H^1\) form domain, has the same quadratic form and norm, and is an admissible trial subspace for the full Robin--Robin min--max problem. The right inequality follows symmetrically.

Set
\[
\boxed{\mu_n=\min\{\ell_n,r_n\}.}
\tag{3}
\]
Then \(\lambda_n\le\mu_n\le\ell_n,r_n\). The pointwise minimum of two strictly increasing sequences is itself increasing.

For each \(n\), introduce independent nonnegative random variables \(Z_n,H_{L,n},H_{R,n}\) by
\[
\begin{aligned}
&\Pr(Z_n=0)=\frac{\lambda_n}{\mu_n},
&&Z_n\mid Z_n>0\sim\operatorname{Exp}(\lambda_n),\\
&\Pr(H_{L,n}=0)=\frac{\mu_n}{r_n},
&&H_{L,n}\mid H_{L,n}>0\sim\operatorname{Exp}(\mu_n),\\
&\Pr(H_{R,n}=0)=\frac{\mu_n}{\ell_n},
&&H_{R,n}\mid H_{R,n}>0\sim\operatorname{Exp}(\mu_n).
\end{aligned}
\tag{4}
\]
If the corresponding ratio is one, the variable is identically zero.

Their Laplace transforms are
\[
\begin{aligned}
\mathbb E(e^{-pZ_n})&=\frac{1+p/\mu_n}{1+p/\lambda_n},\\
\mathbb E(e^{-pH_{L,n}})&=\frac{1+p/r_n}{1+p/\mu_n},\\
\mathbb E(e^{-pH_{R,n}})&=\frac{1+p/\ell_n}{1+p/\mu_n}.
\end{aligned}
\tag{5}
\]
Because \(\lambda_n,\ell_n,r_n\asymp n^2\), all three sums
\[
Z=\sum_{n\ge1}Z_n,\qquad
H_L=\sum_{n\ge1}H_{L,n},\qquad
H_R=\sum_{n\ge1}H_{R,n}
\tag{6}
\]
converge almost surely. For example,
\[
\mathbb E Z
=\sum_{n\ge1}\left(\frac1{\lambda_n}-\frac1{\mu_n}\right)
\le\sum_{n\ge1}\frac1{\lambda_n}<\infty.
\]

Combining (1) and (5) gives the distributional decompositions
\[
\boxed{T_L\overset d=Z+H_L,\qquad T_R\overset d=Z+H_R,}
\tag{7}
\]
where the common variable \(Z\) is independent of the residual delay in each representation.

Let \(K(t)=\Pr(Z\le t)\), and let \(\rho_L,\rho_R\) be the probability laws of \(H_L,H_R\). Then
\[
A_L(t)=P_L\int_{[0,t]}K(t-s)\,\rho_L(ds),
\]
\[
A_R(t)=P_R\int_{[0,t]}K(t-s)\,\rho_R(ds).
\]
Consequently,
\[
\boxed{
\Delta(t):=A_R(t)-A_L(t)
= \int_{[0,t]}K(t-s)\,\sigma(ds),
\qquad
\sigma=P_R\rho_R-P_L\rho_L.
}
\tag{8}
\]
This is the desired common-kernel factorization. It does not require reflection symmetry or a global ordering between \(\ell_n\) and \(r_n\).

## 3. Positivity, log-concavity, and TP2

Each \(Z_n\) has CDF
\[
K_n(t)=
\begin{cases}
0,&t<0,\\[2mm]
1-\left(1-\dfrac{\lambda_n}{\mu_n}\right)e^{-\lambda_n t},
&t\ge0.
\end{cases}
\tag{9}
\]
For \(t>0\),
\[
(\log K_n(t))''
=
-\frac{\lambda_n^2(1-\lambda_n/\mu_n)e^{-\lambda_n t}}
{\left[1-(1-\lambda_n/\mu_n)e^{-\lambda_n t}\right]^2}
\le0.
\tag{10}
\]
Thus each factor has a log-concave CDF. The class of distributions with log-concave CDF (equivalently, decreasing reversed hazard rate) is closed under convolution. Hence the CDFs of the finite sums \(Z^{(N)}=\sum_{n\le N}Z_n\) are log-concave. Passing to the almost-sure limit gives
\[
\boxed{K(t)\ \text{is log-concave on }\mathbb R.}
\tag{11}
\]

A nonnegative log-concave function generates a TP2 translation kernel. Therefore
\[
\boxed{\mathcal K(t,s)=K(t-s)\quad\text{is TP2}.}
\tag{12}
\]
The kernel is a CDF, not a probability density. The convolution in (8) is consequently a CDF--measure convolution.

For an interior source, Weyl asymptotics give
\[
\frac{\lambda_n}{\mu_n}\longrightarrow
\left(
\frac{\max\{\mathcal L_L,\mathcal L_R\}}
{\mathcal L_L+\mathcal L_R}
\right)^2<1,
\quad
\mathcal L_L=\int_0^y\sqrt{m(x)}\,dx,\quad
\mathcal L_R=\int_y^L\sqrt{m(x)}\,dx.
\tag{13}
\]
Thus \(\prod_n\lambda_n/\mu_n=0\), so \(Z\) has no atom at zero and \(K(0)=0\).

## 4. TP2 variation-diminishing consequence

The order-two variation-diminishing theorem implies:

**Theorem (one-sign-change capture bound).** If the finite signed measure \(\sigma=P_R\rho_R-P_L\rho_L\) has at most one sign change, then the physical cumulative-capture difference \(\Delta=K*\sigma\) has at most one sign change.

In particular, if \(\sigma\) is nonpositive before a separating point and nonnegative after it, then \(\Delta\) cannot change sign more than once. Under strict log-concavity and a suitable nondegeneracy condition at a zero, the crossing is strict.

The TP2 conclusion is an order-two result. It controls inputs with at most one sign change. A bound for inputs with two or more sign changes would require a higher-order TP property (for example TP3 for a two-sign-change input); it does not follow from TP2 alone.

The common-kernel representation remains valid when \(\sigma\) has several sign changes. In that case it separates the universal positive smoothing mechanism from the model-dependent sign geometry of the residual delay laws.

## 5. Application to the three-layer Fick--Robin benchmark

For
\[
\partial_t p=\partial_x(D(x)p_x),
\]
introduce the resistance coordinate
\[
\xi(x)=\int_0^x\frac{du}{D(u)}.
\tag{14}
\]
Then
\[
\partial_t p=\frac1{D(x(\xi))}\partial_{\xi\xi}p.
\]
Thus the natural-scale speed density is \(m(\xi)=D(x(\xi))\), and the Robin parameters are unchanged:
\[
p_\xi(0,t)=\kappa_Lp(0,t),\qquad
-p_\xi(\Xi,t)=\kappa_Rp(\Xi,t).
\tag{15}
\]
The common-kernel theorem therefore applies to piecewise-constant Fick media, including asymmetric layered media.

For the current three-layer benchmark,
\[
(D_1,D_2,D_3)=\left(25,\frac14,1\right),\qquad
(w_1,w_2,w_3)=\left(\frac{25}{66},\frac4{33},\frac12\right),
\]
the resistance-coordinate layer widths are
\[
\left(\frac1{66},\frac{32}{66},\frac12\right).
\]
The source is at \(\xi=1/2\), and the transformed speed density is
\[
m(\xi)=
\begin{cases}
25,&0<\xi<1/66,\\
1/4,&1/66<\xi<1/2,\\
1,&1/2<\xi<1.
\end{cases}
\]
With \(\kappa_L=\kappa_R=4\), the first three transfer-matrix eigenvalues are:

| \(n\) | full \(\lambda_n\) | left \(\ell_n\) | right \(r_n\) | \(\mu_n=\min(\ell_n,r_n)\) |
|---:|---:|---:|---:|---:|
| 1 | 5.85153416 | 14.23308723 | 20.95679720 | 14.23308723 |
| 2 | 15.80112306 | 175.75463541 | 103.50966939 | 103.50966939 |
| 3 | 53.22857302 | 663.96481181 | 262.19146036 | 262.19146036 |

The left/right conditional spectra cross between the first and second modes:
\[
\ell_1<r_1,\qquad \ell_2>r_2.
\]
Thus neither global ordering \(\ell_n\le r_n\) nor \(r_n\le\ell_n\) holds. The pointwise-minimum construction nevertheless produces a common positive kernel and two positive residual delay laws.

The optical lengths are
\[
\mathcal L_L=\frac7{22},\qquad
\mathcal L_R=\frac12,\qquad
\mathcal L_L+\mathcal L_R=\frac9{11}.
\]
Hence
\[
\frac{\lambda_n}{\mu_n}\longrightarrow
\left(\frac{11}{18}\right)^2=\frac{121}{324}<1,
\]
so the common kernel has no atom at zero.

### Independent numerical check

The transfer-matrix spectra were compared against an independent P1 finite-element generalized eigenvalue calculation. The maximum absolute error over the first three eigenvalues of the full, left, and right problems decreased as follows:

| Mesh subdivisions per unit resistance coordinate | Maximum absolute error |
|---:|---:|
| 1,000 | \(9.03\times10^{-3}\) |
| 2,000 | \(2.20\times10^{-3}\) |
| 4,000 | \(5.58\times10^{-4}\) |
| 8,000 | \(1.39\times10^{-4}\) |
| 16,000 | \(3.48\times10^{-5}\) |
| 32,000 | \(8.72\times10^{-6}\) |

The approximately fourfold reduction under each mesh doubling is consistent with second-order P1 eigenvalue convergence. This is an exploratory numerical cross-check, not an interval-arithmetic certificate; the common-kernel theorem itself follows analytically from the spectral products and min--max inequalities.

Reproducibility files:
- common-kernel/input.json
- common-kernel/verify_common_kernel_spectral_min.py
- common-kernel/results.json
- common-kernel/SHA256SUMS.txt

## 6. Relation to the two existing mathematical methods

The earlier one-dimensional Robin analysis obtained a common convolution factor in regimes where the conditional spectra satisfy a global order such as
\[
\lambda_n\le r_n\le\ell_n.
\]
Then the right conditional capture time is the left conditional capture time plus an independent nonnegative delay. The present construction replaces that global ordering by the pointwise spectral meet \(\mu_n=\min(\ell_n,r_n)\). It therefore continues to work when the two conditional spectra cross.

The three-layer Fick--Robin paper uses a different but complementary route:
\[
J=(\partial_t+\lambda_1)\Delta_{\rm cap},
\]
followed by a strict log-concavity analysis of a first-mode response ratio and a Rolle zero-count argument. The spectral-minimum factorization supplies a common TP2 smoothing layer beneath that analysis; it does not replace the model-specific strict-curvature proof.

The third method, low-order spectral cancellation, constructs multiple late zeros by tuning the slow spectral coefficients. For the present benchmark, the exponential-tilt argument in Section 8.4 now proves (S^-(\sigma)\le2), while the infinite spectral-factor induction proves one positive-to-negative sign change after common-kernel smoothing. Relating low-mode cancellation to general (m)-dependent bounds on \(\sigma\) remains a natural next step.

## 7. What is established and what remains open

**Established analytically in this note**
1. The two conditional capture-time transforms share a common product denominator.
2. The min--max principle gives \(\lambda_n\le\ell_n,r_n\).
3. The pointwise spectral minimum yields a common probability kernel and positive residual delay laws.
4. The common kernel has a log-concave CDF and therefore a TP2 translation kernel.
5. The resulting convolution is variation diminishing for one-sign-change input measures.
6. The construction applies to asymmetric one-dimensional Fick media after the resistance-coordinate transformation.

**Remaining general proof tasks**
1. Establish a general (m)-dependent bound relating the sign changes of \((\ell_n-r_n)\) to those of \(\sigma\).
2. Determine whether the common kernel has TP3 or higher-order total positivity under additional spectral interlacing assumptions.
3. Certify when the benchmark bound (S^-(\sigma)\le2) is sharp, and identify further examples with multiple residual sign changes.
4. Develop a general variation theorem for the common-kernel convolution beyond the present benchmark-specific factorwise induction.
5. Decide whether the unified method belongs in a separate paper or as a methods extension to the three-layer Fick--Robin project.

The current Journal of Statistical Physics submission and the current three-layer manuscript are left unchanged by this research note.


## 8. Residual Lévy-density variation and transform-space zero count

### Integrated Lévy-density difference and exact law-difference identity

Define
\[
q(t)=\int_t^\infty[\pi_R(u)-\pi_L(u)]\,du.
\]
Then
\[
q(t)=\int_0^\infty e^{-xt}x^{-1}\eta(dx),
\]
so the exponential sign-regular kernel gives \(S^-(q)\le m\), where \(m=S^-((\ell_n-r_n))\).

Let \(\rho_s\) be the subordinator law with Laplace exponent \((1-s)\psi_L+s\psi_R\), and set \(\bar\rho=\int_0^1\rho_sds\). Since \(\psi_R-\psi_L=p\widehat q(p)\),
\[
\rho_R-\rho_L=-D(q*\bar\rho)
\]
as causal distributions. For equal branch probabilities, \(\sigma=-P_LD(q*\bar\rho)\). For a finite spectral truncation this can be rewritten as
\[
\rho_R-\rho_L=[(\pi_R-\pi_L)(t)dt-\Lambda\delta_0]*\bar\rho,\qquad
\Lambda=\int_0^\infty(\pi_R-\pi_L)(t)dt.
\]
Consequently, if \(\bar\rho\) has a TP2 translation kernel, then \(S^-(\rho_R-\rho_L)\le m+1\). The PF2 property of \(\bar\rho\) is the remaining kernel condition; it does not follow from positivity or from TP2 of the separate common kernel. The infinite-activity limit also requires a separate weak-closure argument.


The residual factors are infinitely divisible. With \(\mu_n=\min(\ell_n,r_n)\) and \(\nu_n=\max(\ell_n,r_n)\),
\[
\log\frac{1+p/\nu_n}{1+p/\mu_n}
=-\int_0^\infty(1-e^{-pt})
\frac{e^{-\mu_n t}-e^{-\nu_n t}}{t}\,dt.
\]
Thus the residual laws \(\rho_L,\rho_R\) are subordinator laws with Lévy densities
\[
\pi_L(t)=\sum_{\ell_n<r_n}\frac{e^{-\mu_n t}-e^{-\nu_n t}}{t},\qquad
\pi_R(t)=\sum_{r_n<\ell_n}\frac{e^{-\mu_n t}-e^{-\nu_n t}}{t}.
\]

Let \(\delta_n=\operatorname{sgn}(\ell_n-r_n)\) and
\[
\eta(dx)=\sum_n\delta_n\mathbf1_{(\mu_n,\nu_n)}(x)\,dx.
\]
Monotonicity of both conditional spectra implies \(\nu_n<\mu_{n+1}\) at every sign switch. Hence \(S^-(\eta)\le S^-((\ell_n-r_n))\), and
\[
\pi_R(t)-\pi_L(t)=\int_0^\infty e^{-xt}\eta(dx).
\]
The sign-regular Laplace kernel therefore gives the rigorous Lévy-density bound
\[
S^-(\pi_R-\pi_L)\le S^-((\ell_n-r_n)).
\]

A second consequence concerns the residual-transform ratio
\[
Q(p)=\widehat\rho_R(p)/\widehat\rho_L(p).
\]
Its logarithmic derivative is
\[
\frac{d}{dp}\log Q(p)
=-\int_0^\infty\frac{\eta(dx)}{(p+x)^2}.
\]
Since \((p+x)^{-2}\) is strictly totally positive of all orders, the variation-diminishing theorem implies that this logarithmic derivative has at most \(m\) sign changes, where \(m=S^-((\ell_n-r_n))\). Consequently \(Q\) has at most \(m+1\) monotonicity intervals, and the equation \(Q(p)=c\) has at most \(m+1\) distinct positive solutions for any \(c>0\). In particular, the Laplace transform of \(\sigma=P_R\rho_R-P_L\rho_L\) has at most \(m+1\) positive real zeros.

This transform-space theorem alone does not provide a time-domain sign-variation bound for general \(\sigma\). For the three-layer benchmark, the exponential-tilt argument in Section 8.4 proves (S^-(\sigma)\le2). The corresponding general (m)-dependent law-variation bound remains open.

For the three-layer equal-resistance benchmark, the first 100 conditional modes have one spectral sign change. The finite 100-mode residual diagnostic gives a negative atom at zero and continuous density sign pattern \(-,+,-\). The 100-mode truncation has one positive transform-ratio level crossing near \(p=20.0633\), in addition to \(p=0\). These numerical observations are not an all-mode interval certificate; see research/RESIDUAL_MEASURE_SIGN_VARIATION_STAGE1_2026-12-08.md and research/residual-sign-variation/.

### Failure of the interpolation PF2 condition in the benchmark

For the current three-layer benchmark, only mode \(n=1\) is active in \(\rho_L\), while all modes \(n\ge2\) are active in \(\rho_R\). Therefore
\[
\psi_L(p)\to\log(r_1/\ell_1),\qquad
\psi_R(p)\sim(\mathcal L_R-\mathcal L_L)\sqrt p=\frac2{11}\sqrt p.
\]
The logarithmic-mean interpolation law has
\[
\widehat{\bar\rho}(p)
=\frac{e^{-\psi_L(p)}-e^{-\psi_R(p)}}{\psi_R(p)-\psi_L(p)}
\sim\frac{11\ell_1}{2r_1}p^{-1/2}.
\]
Karamata's Tauberian theorem yields
\[
\bar\rho([0,t])\sim\frac{11\ell_1}{r_1\sqrt\pi}\sqrt t.
\]
The interpolation law has no atom at zero. A PF2 absolutely continuous law has a log-concave density bounded near a finite support endpoint, which would force mass \(O(t)\) near zero. Hence \(\bar\rho\) is not PF2 for this benchmark. The direct mixture-TP2 route to the general \(m+1\) time-domain law-variation bound is therefore unavailable here. The benchmark-specific exponential-tilt argument in Section 8.4 supplies the bound (S^-(\sigma)\le2) by a different route.

### Actual Robin derivative-kernel determinant diagnostic

For the three-layer benchmark, the derivative kernel \(H_N(t,x)\) was computed from the finite-\(N\) spectral interpolation using 35-digit de Hoog inversion. Two fixed \(2\times2\) minors have opposite signs for every \(N=20,40,60,80,100\):
\[
D_-(N)\longrightarrow -45.4\ \text{(numerically)},\qquad
D_+(N)\longrightarrow +0.01833\ \text{(numerically)}.
\]
The signs are stable under truncation refinement; an independent Talbot inversion at \(N=40\) reproduces the de Hoog signs. This is strong numerical evidence against TP2 and RR2 for the limiting derivative kernel in the actual Robin benchmark. It is not yet an infinite-spectrum certificate because the inverse-Laplace tail has not been bounded rigorously. See `research/robin-derivative-kernel/` for inputs, source, results, environment, and SHA-256 records.

### Finite-mode residue overlap

For a finite spectral truncation, the residual signed density is an exponential polynomial \(s_N(t)=\sum_k c_ke^{-\mu_kt}\). Its exact residues are controlled by the overlap counts
\[
d_k^R=\#\{j<k:\alpha_j^R>\mu_k\},\qquad
d_k^L=\#\{j<k:\alpha_j^L>\mu_k\},
\]
where \(\alpha_j^{R,L}\) are the branch-specific numerator rates. The coefficient signs are \((-1)^{d_k^R}\) on right-active modes and \(-(-1)^{d_k^L}\) on left-active modes. In the \(N=20\) three-layer truncation, the diagonal spectral comparison has one sign change, but the residue coefficient sequence has eight; the density itself has two positive zeros, near \(4.76075\times10^{-4}\) and \(3.40987\times10^{-2}\). This shows that off-diagonal spectral overlap, not just diagonal spectral crossing, controls the partial-fraction coefficient pattern. See `research/residue-overlap/`.

### Benchmark residual-measure bound from exponential tilting

The global conditional spectral ordering has now been certified:
\[
\ell_1<r_1,\qquad r_n<\ell_n\quad(n\ge2).
\]
The high-mode part follows from the Sturm--Liouville counting-function comparison for \(n\ge8\); the first seven comparisons are enclosed by the interval Prüfer certificate in `research/sturm-prufer-index/`.

For the tilted Lévy kernel
\[
k(t)=\sum_{n\ge2}\left[e^{-(r_n-\ell_1)t}-e^{-(\ell_n-\ell_1)t}\right],
\]
the logarithmic-mean threshold
\[
\tau_n=\frac{\log[(\ell_n-\ell_1)/(r_n-\ell_1)]}
{\ell_n-r_n}
\]
is strictly decreasing. Thus every summand of \(k'\) is nonpositive for \(t\ge\tau_2\). The short-time counting-function estimate proves \(k'<0\) for \(0<t\le1.3\times10^{-4}\), and the 100-mode compact interval enclosure gives \(\sup k'_{100}\le-39.4547060659\) on \([1.3\times10^{-4},\tau_2]\). The omitted tail is termwise nonpositive there. Therefore \(k'(t)<0\) for all \(t>0\).

Exponential tilting makes the right residual law self-decomposable; Yamazato's theorem gives a unimodal tilted density. Comparing it with the single-exponential left residual component yields
\[
\boxed{S^-(\sigma)\le2}
\]
for the full residual signed measure, including its negative atom at zero.

This is a bound on the residual signed measure \(\sigma\). It does not by itself establish a two-crossing bound for the physical cumulative-capture difference \(K*\sigma\), because the common kernel's TP2 property alone only controls the corresponding one-sign-change input class. The physical two-crossing theorem in the three-layer manuscript continues to rest on its first-mode strict-log-concavity argument until a TP3 or another order-three variation theorem is established.

### Finite-mode TP3 diagnostic for the common CDF kernel

The physical difference is \(\Delta=K*\sigma\). A TP3 common kernel would provide an order-three variation-diminishing route from the benchmark residual bound \(S^-(\sigma)\le2\) to a physical two-crossing bound.

For the finite common CDF,
\[
\widehat K_N(p)=\frac1p\prod_{n=1}^N\frac{1+p/\mu_n}{1+p/\lambda_n},
\qquad
K_N(t)=1+\sum_{n=1}^Nc_ne^{-\lambda_nt}.
\]
At the fixed ordered points
\[
t=(0.0693240273,0.0989831667,0.2845742056),\quad
s=(-0.0089908380,0.0427065584,0.0760922330),
\]
the \(3\times3\) determinant is negative for every \(N=20,40,\ldots,170\), moving from \(-0.01921585\) to \(-0.01939520\). This is strong finite-mode evidence against TP3. The limiting determinant still requires a rigorous infinite-tail enclosure; no TP3 failure theorem for \(K\) is claimed yet. Reproducibility is archived under `research/common-kernel-tp3-diagnostic/`.

### Common-delay density: finite-mode log-curvature diagnostic

The physical identity uses the common-delay density \(\kappa=K'\), whose transform is
\[
\widehat\kappa(p)=\prod_n\frac{1+p/\mu_n}{1+p/\lambda_n}.
\]
For the first ten benchmark modes, the finite partial-fraction density \(\kappa_{10}\) is positive and decreasing on the sampled grid, but
\[
(\log\kappa_{10})''=0
\quad\text{at}\quad t\simeq0.1014619321,
\]
with negative curvature before and positive curvature after this point. Thus the finite density is not globally log-concave and its translation kernel is not TP2. This is a finite-mode diagnostic, not an infinite-spectrum non-PF2 theorem. Reproducibility is under `research/common-kernel-density-shape/`.

### Eventual sign of the physical cumulative difference

Let \(G=F_L-F_R\), \(P_L=P_R=P\), and \(\Delta=-P\kappa*G\). The first full Robin pole \(-\lambda_1\) of \(\widehat\kappa\) has positive residue \(A_1\), hence \(\kappa(t)\sim A_1e^{-\lambda_1t}\). The exponential moment of \(G\) is
\[
\widehat G(-\lambda_1)=
\frac{M_L(\lambda_1)-M_R(\lambda_1)}{-\lambda_1}.
\]
The right conditional spectrum satisfies \(r_n\ge4\pi^2(n-\tfrac12)^2\). Consequently
\[
\log M_R\le
\frac{\lambda_1}{1-\lambda_1/(9\pi^2)}
\frac{\pi^2/2-4}{4\pi^2}<0.148342,
\]
while the certified first-mode intervals give \(M_L>1.22398\). Thus \(\widehat G(-\lambda_1)<0\), and
\[
\Delta(t)\sim-P A_1\widehat G(-\lambda_1)e^{-\lambda_1t}>0.
\]
At short times \(\Delta<0\), while the dominant-pole estimate fixes the late-time sign. The exact first-mode theorem in the application manuscript and the infinite spectral-factor induction in `research/common-kernel-density-shape/INFINITE_SPECTRAL_FACTOR_INDUCTION_2026-12-09.md` each establish one positive-to-negative sign change for this benchmark. A general higher-order variation theorem remains open.

### Bernoulli--exponential representation of the common delay

The common-delay transform factors as
\[
\widehat K(p)=\frac1p\prod_n\left[
\frac{\lambda_n}{\mu_n}
+\left(1-\frac{\lambda_n}{\mu_n}\right)
\frac{\lambda_n}{p+\lambda_n}
\right].
\]
Therefore the common delay is distributed as
\[
T_K\overset d=\sum_n B_nE_n,
\]
where \(B_n\) are independent Bernoulli variables with success probability \(1-\lambda_n/\mu_n\), and \(E_n\sim\mathrm{Exp}(\lambda_n)\) independently. Since \(\lambda_n\asymp n^2\) and the ratio \(\lambda_n/\mu_n\) tends to a constant below one, the expected sum is finite and the infinite series converges almost surely. This representation gives a probabilistic construction of the common kernel and suggests a factorwise route to one-crossing preservation.

## References

- Karlin, S. (1964). *Total positivity, absorption probabilities and applications*. Transactions of the American Mathematical Society **111**, 33--107. DOI: [10.1090/S0002-9947-1964-0168010-2](https://doi.org/10.1090/S0002-9947-1964-0168010-2).
- Shaked, M. and Shanthikumar, J. G. (1994). *Stochastic Orders and Their Applications*. Academic Press. See the convolution closure of decreasing-reversed-hazard-rate distributions.
- The existing one-dimensional Robin manuscript: *Crossing and Recrossing of Cumulative Capture Probabilities in One-Dimensional Robin Diffusion* (frozen submission archive).
