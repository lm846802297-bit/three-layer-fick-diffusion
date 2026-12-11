# Residual signed measure: spectral crossings, Lévy density, and transform-space oscillation

**Status:** benchmark-specific residual-measure bound completed; the general (m)-dependent law-variation problem and TP3 transfer remain open, 2026-12-11  
**Scope:** one-dimensional regular natural-scale diffusion with two Robin capture boundaries  
**Connection:** spectral-minimum common-kernel factorization in COMMON_TP2_KERNEL_ASYMMETRIC_ROBIN_2026-12-08.md.

**Completion update (2026-12-11).** Sections 12–13 close the benchmark-specific tilt route: the global inequality \(k'(t)<0\) is proved, and the residual signed measure satisfies \(S^-(\sigma)\le2\). The companion \`INFINITE_SPECTRAL_FACTOR_INDUCTION_2026-12-09.md\` proves one positive-to-negative sign change for the infinite common-delay convolution. Earlier sections record the intermediate proof development; the general \(m\)-dependent bound and a TP3 transfer theorem remain open.


## 1. Objective and distinction of objects

Let \(\ell_n\) and \(r_n\) be the increasing left and right conditional spectra, and define
\[
\mu_n=\min\{\ell_n,r_n\},\qquad
\nu_n=\max\{\ell_n,r_n\}.
\]
The common-kernel construction gives residual delay laws \(\rho_L,\rho_R\) with
\[
\widehat\rho_L(p)=\prod_{\ell_n<r_n}
\frac{1+p/r_n}{1+p/\ell_n},\qquad
\widehat\rho_R(p)=\prod_{r_n<\ell_n}
\frac{1+p/\ell_n}{1+p/r_n}.
\]
The signed residual measure is
\[
\sigma=P_R\rho_R-P_L\rho_L.
\]

The initial target is a theorem relating the sign changes of \(\ell_n-r_n\) to the sign changes of \(\sigma\). The analysis below establishes two rigorous intermediate results:

1. the difference of the two residual **Lévy densities** has no more sign changes than the conditional spectral-difference sequence;
2. the logarithmic derivative of the residual Laplace-transform ratio has the same variation bound, giving a sharp bound on positive zeros of \(\widehat\sigma\).

These intermediate transform-space and Lévy-measure results are completed, for the three-layer benchmark, by the exponential-tilt argument in Sections 12–13, which proves (S^-(\sigma)\le2). The general (m)-dependent bound remains open.

## 2. Each residual factor is an infinitely divisible delay law

For each mode, define
\[
\gamma_n(dt)=\frac{\mu_n}{\nu_n}\delta_0(dt)
+\left(1-\frac{\mu_n}{\nu_n}\right)
\mu_n e^{-\mu_n t}\mathbf 1_{t>0}\,dt.
\]
Its Laplace transform is
\[
\widehat\gamma_n(p)=\frac{1+p/\nu_n}{1+p/\mu_n}.
\]
The logarithm has the Lévy--Khintchine representation
\[
\boxed{
\log\widehat\gamma_n(p)
=-\int_0^\infty(1-e^{-pt})\,
\frac{e^{-\mu_n t}-e^{-\nu_n t}}{t}\,dt.
}
\]
Thus \(\gamma_n\) is a compound-Poisson law with Lévy density
\[
\pi_n(t)=\frac{e^{-\mu_n t}-e^{-\nu_n t}}{t},\qquad t>0,
\]
and total jump intensity
\[
\int_0^\infty\pi_n(t)\,dt=\log\frac{\nu_n}{\mu_n}.
\]

The residual laws are the infinite convolutions
\[
\rho_L=\mathop{*}_{\ell_n<r_n}\gamma_n,\qquad
\rho_R=\mathop{*}_{r_n<\ell_n}\gamma_n.
\]
For infinitely many active modes, the total Lévy intensity generally diverges, while the subordinator integrability condition
\[
\int_0^\infty(1\wedge t)\pi_{L,R}(t)\,dt<\infty
\]
holds under the regular Sturm--Liouville asymptotics \(\mu_n,\nu_n\asymp n^2\). Hence the infinite residual laws are generally infinite-activity subordinator laws, obtained as limits of their finite compound-Poisson factors.

Their Lévy densities are
\[
\pi_L(t)=\sum_{\ell_n<r_n}\pi_n(t),\qquad
\pi_R(t)=\sum_{r_n<\ell_n}\pi_n(t).
\]

## 3. Spectral crossing count controls the Lévy-density difference

Set
\[
\delta_n=\operatorname{sgn}(\ell_n-r_n),\qquad
\eta(dx)=\sum_{n\ge1}\delta_n
\mathbf 1_{(\mu_n,\nu_n)}(x)\,dx.
\]
Because
\[
\pi_n(t)=\int_{\mu_n}^{\nu_n}e^{-xt}\,dx,
\]
we have the exact identity
\[
\boxed{
\pi_R(t)-\pi_L(t)=\int_0^\infty e^{-xt}\,\eta(dx).
}
\]

Let
\[
m=S^-\bigl((\ell_n-r_n)_{n\ge1}\bigr)
\]
be the number of sign changes in the conditional spectral-difference sequence, assumed finite.

**Lemma 1 (separation of oppositely oriented spectral intervals).**
Both \(\mu_n=\min(\ell_n,r_n)\) and \(\nu_n=\max(\ell_n,r_n)\) are strictly increasing. If the sign of \(\ell_n-r_n\) changes between \(n\) and \(n+1\), then
\[
\boxed{\nu_n<\mu_{n+1}.}
\]
Indeed, if \(\ell_n<r_n\) and \(\ell_{n+1}>r_{n+1}\), then \(\nu_n=r_n<r_{n+1}=\mu_{n+1}\). The opposite switch follows from \(\ell_n<\ell_{n+1}\).

It follows that intervals belonging to different constant-sign blocks are separated. Intervals within a block all carry the same orientation. Therefore
\[
\boxed{S^-(\eta)\le m.}
\]

The kernel \(e^{-xt}\) is strictly sign-regular of all orders on \(x,t>0\). Its variation-diminishing property yields the following result.

**Theorem 1 (Lévy-density variation bound).**
Under the preceding spectral assumptions,
\[
\boxed{
S^-(\pi_R-\pi_L)\le
S^-\bigl((\ell_n-r_n)_{n\ge1}\bigr)=m.
}
\]
Thus the number of changes in the ordering of the conditional spectra controls the sign variation of the difference between the residual Lévy densities.

This is a time-domain result for the Lévy densities, not yet for the residual probability-law difference \(\sigma\).

## 4. Transform-space oscillation theorem

Define the positive residual-transform ratio
\[
Q(p)=\frac{\widehat\rho_R(p)}{\widehat\rho_L(p)}
=\prod_{n\ge1}\frac{1+p/\ell_n}{1+p/r_n},\qquad p\ge0.
\]
Differentiation gives
\[
\frac{d}{dp}\log Q(p)
=\sum_{n\ge1}\left(\frac1{p+\ell_n}-\frac1{p+r_n}\right).
\]
With the oriented interval measure above,
\[
\boxed{
\frac{d}{dp}\log Q(p)
=-\int_0^\infty\frac{\eta(dx)}{(p+x)^2}.
}
\]
The generalized Cauchy kernel \((p+x)^{-2}\) is strictly totally positive of all orders for \(p,x>0\). Its variation-diminishing property, together with Lemma 1, gives
\[
S^-\left(\frac{d}{dp}\log Q\right)\le m.
\]
Since \(Q(p)>0\), \(Q'\) has the same sign pattern. Therefore \(Q\) is monotone on at most \(m+1\) successive intervals.

**Theorem 2 (spectral-crossing bound for transform zeros).**
For any \(c>0\), the equation
\[
Q(p)=c,\qquad p>0,
\]
has at most \(m+1\) distinct solutions. In particular,
\[
\widehat\sigma(p)
=P_R\widehat\rho_R(p)-P_L\widehat\rho_L(p)
\]
has at most \(m+1\) positive real zeros, because its zeros are exactly the intersections
\[
Q(p)=P_L/P_R.
\]

The theorem controls the positive zeros of the Laplace transform of the residual signed measure. A Laplace transform is itself variation diminishing, so this zero bound does not by itself provide an upper bound on \(S^-(\sigma)\). That time-domain implication is the remaining problem.

## 5. Three-layer benchmark: finite-mode diagnostic

For the equal-resistance three-layer benchmark,
\[
(D_1,D_2,D_3)=\left(25,\frac14,1\right),\quad
(w_1,w_2,w_3)=\left(\frac{25}{66},\frac4{33},\frac12\right),
\quad \kappa_L=\kappa_R=4,
\]
the branch probabilities are \(P_L=P_R=1/2\). A transfer-matrix calculation of the first 100 left and right conditional modes gives
\[
\ell_1=14.23308723<r_1=20.95679720,
\]
and
\[
\ell_n>r_n,\qquad 2\le n\le100.
\]
The first-100-mode spectral sign sequence therefore has one change. The Weyl limit is
\[
\frac{\ell_n}{r_n}\longrightarrow
\left(\frac{\mathcal L_R}{\mathcal L_L}\right)^2
=\left(\frac{11}{7}\right)^2>1.
\]
The finite-mode data and the Weyl limit are consistent with one global spectral crossing; a complete all-mode interval certificate has not yet been constructed.

For this 100-mode truncation:
- \(\rho_L\) has one zero-inflated exponential factor, with atom \(0.6791632849\) at zero;
- \(\rho_R\) has factors from modes \(2,\ldots,100\), with a finite-truncation atom \(2.05\times10^{-39}\);
- the finite-truncation signed measure has an atom \(-0.3395816424\) at zero;
- FFT convolution at time steps \(5\times10^{-6}\) and \(2.5\times10^{-6}\) gives the continuous-density sign pattern \(-,+,-\), with two sign changes.

The transform-space diagnostic gives one sign change of \(d(\log Q)/dp\), and the equation \(Q(p)=1\) has one positive root near
\[
p=20.0633
\]
in the 100-mode truncation, in addition to the equality at \(p=0\).

These finite-mode density signs and root locations are exploratory numerical evidence. Modes above 100 and the associated infinite spectral tail are not included in this sign certificate.

Reproduction package:
- residual-sign-variation/input.json
- residual-sign-variation/verify_residual_sign_variation.py
- residual-sign-variation/results.json
- residual-sign-variation/SHA256SUMS.txt

## 6. Exact interpolation identity for the residual law difference

The Lévy-density difference can be integrated once without losing the spectral sign-variation bound. Define its tail
\[
q(t)=\int_t^\infty[\pi_R(u)-\pi_L(u)]\,du,\qquad t>0.
\]
Using
\[
\pi_R(t)-\pi_L(t)=\int_0^\infty e^{-xt}\eta(dx),
\]
Tonelli's theorem applied to the total-variation measure gives
\[
\boxed{
q(t)=\int_0^\infty \frac{e^{-xt}}{x}\,\eta(dx).
}
\tag{14}
\]
For every \(t>0\), the integral is absolutely convergent under the regular Sturm--Liouville Weyl growth. The kernel \(e^{-xt}/x\) is strictly sign-regular of all orders: \(1/x\) is a positive row factor and \(e^{-xt}\) is the classical sign-regular exponential kernel. Hence
\[
\boxed{S^-(q)\le S^-(\eta)\le m.}
\tag{15}
\]
This is a further time-domain variation result, now for the integrated Lévy-density difference.

Let
\[
\psi_i(p)=\int_0^\infty(1-e^{-pt})\pi_i(t)\,dt,
\qquad \widehat\rho_i(p)=e^{-\psi_i(p)},\quad i=L,R.
\]
The tail representation gives
\[
\boxed{\psi_R(p)-\psi_L(p)=p\widehat q(p).}
\tag{16}
\]
For \(s\in[0,1]\), define the interpolating subordinator law \(\rho_s\) by
\[
\widehat\rho_s(p)
=\exp[-(1-s)\psi_L(p)-s\psi_R(p)]
=\widehat\rho_L(p)^{1-s}\widehat\rho_R(p)^s.
\]
This is a probability law because its Laplace exponent is the convex combination of two Bernstein functions. Let
\[
\bar\rho=\int_0^1\rho_s\,ds
\]
be the corresponding probability mixture. Then
\[
\begin{aligned}
\widehat\rho_R(p)-\widehat\rho_L(p)
&=e^{-\psi_R(p)}-e^{-\psi_L(p)}\\
&=-[\psi_R(p)-\psi_L(p)]
\int_0^1e^{-[(1-s)\psi_L(p)+s\psi_R(p)]}\,ds\\
&=-p\widehat q(p)\widehat{\bar\rho}(p).
\end{aligned}
\]
Consequently, in the sense of causal distributions on \([0,\infty)\),
\[
\boxed{
\rho_R-\rho_L=-D(q*\bar\rho),
}
\tag{17}
\]
where \(D\) denotes the distributional derivative after extension by zero to negative times. In particular, for unequal branch probabilities,
\[
\boxed{
\sigma=P_R\rho_R-P_L\rho_L
=(P_R-P_L)\rho_L-P_R D(q*\bar\rho).
}
\tag{18}
\]
For the equal-resistance benchmark, \(P_L=P_R=1/2\), and therefore
\[
\boxed{\sigma=-\frac12D(q*\bar\rho).}
\tag{19}
\]

Equations (15) and (19) isolate the remaining issue. The input \(q\) has at most \(m\) sign changes, while the desired residual law difference is the derivative of its smoothing by the positive probability mixture \(\bar\rho\). A sufficient route to the candidate \(m+1\) bound would be a suitable variation-diminishing or shape-preservation theorem for the operator
\[
q\longmapsto D(q*\bar\rho).
\]
Positivity of \(\bar\rho\) alone does not imply such a property. In particular, a mixture of TP2 kernels need not itself be TP2, so the interpolation mixture cannot be assumed to be a PF2 kernel without proof.

### 7.1 A conditional PF2 implication

For a finite spectral truncation, the signed Lévy-density difference has finite total mass
\[
\Lambda=\int_0^\infty[\pi_R(t)-\pi_L(t)]\,dt.
\]
Thus
\[
q(0+)=\Lambda,\qquad
Dq=\Lambda\delta_0-(\pi_R-\pi_L)(t)\,dt
\]
for the causal distributional derivative. Equation (17) becomes
\[
\boxed{
\rho_R-\rho_L
=\big[(\pi_R-\pi_L)(t)\,dt-\Lambda\delta_0\big]*\bar\rho.
}
\tag{20}
\]
The input signed measure in brackets has at most \(m+1\) sign changes. If the translation kernel generated by \(\bar\rho\) is TP2, variation diminution therefore gives
\[
S^-(\rho_R-\rho_L)\le m+1.
\tag{21}
\]
This is a valid conditional theorem for finite truncations. It does not establish that the interpolation law is TP2.

### 7.2 The interpolation law is not PF2 for the three-layer benchmark

For the benchmark, only the first mode contributes to \(\rho_L\), whereas every mode \(n\ge2\) contributes to \(\rho_R\). Hence
\[
\psi_L(p)\longrightarrow c_L:=\log(r_1/\ell_1),
\qquad
\psi_R(p)\sim(\mathcal L_R-\mathcal L_L)\sqrt p
=\frac2{11}\sqrt p.
\]
The logarithmic-mean interpolation law has Laplace transform
\[
\widehat{\bar\rho}(p)
=\int_0^1e^{-(1-s)\psi_L(p)-s\psi_R(p)}\,ds
=\frac{e^{-\psi_L(p)}-e^{-\psi_R(p)}}{\psi_R(p)-\psi_L(p)}.
\]
Therefore
\[
\boxed{
\widehat{\bar\rho}(p)
\sim
\frac{\ell_1/r_1}{(2/11)\sqrt p}
=
\frac{11\ell_1}{2r_1}\,p^{-1/2}.
}
\tag{22}
\]
In particular, \(\bar\rho\) has no atom at zero. Karamata's Tauberian theorem gives
\[
\boxed{
\bar\rho([0,t])
\sim
\frac{11\ell_1}{r_1\sqrt\pi}\sqrt t,
\qquad t\downarrow0.
}
\tag{23}
\]
The mass accumulated near zero is thus of order \(\sqrt t\), not \(t\). If \(\bar\rho\) had a PF2 translation kernel, its absolutely continuous density would be log-concave. An integrable log-concave density on \((0,\infty)\) is bounded near the finite endpoint \(0\), which would force \(\bar\rho([0,t])=O(t)\), contradicting (23). Hence
\[
\boxed{\bar\rho\text{ is not PF2/TP2 for the three-layer benchmark}.}
\tag{24}
\]

This rules out the proposed direct TP2-mixture proof of (21) for the benchmark. It does not rule out the candidate law-variation bound itself: a weaker derivative variation-diminishing property, or a proof using the special relation between the two residual Lévy densities, may still hold.

The asymptotic argument uses the full infinite spectral sequence and is independent of the finite-mode FFT diagnostic.

## 7. The remaining bridge: Lévy-density variation to law variation

## 8. The derivative kernel and a conditional single-crossing lemma

Write the interpolation law as \(\bar\rho(ds)=h(s)\,ds\) on \(s>0\), and define
\[
g_x(t)=(e^{-x\cdot}*\bar\rho)(t)
=\int_0^t e^{-x(t-s)}h(s)\,ds.
\]
The derivative kernel is
\[
\boxed{
H(t,x)=\partial_tg_x(t)
=h(t)-x\int_0^t e^{-x(t-s)}h(s)\,ds.
}
\tag{25}
\]
It satisfies
\[
\mathcal L_t[H(\cdot,x)](p)
=\frac{p}{p+x}\widehat{\bar\rho}(p),
\qquad
\sigma(t)=-P_R\int_0^\infty\frac{\eta(dx)}xH(t,x)
\]
for equal branch probabilities, interpreted distributionally where needed.

### Lemma 2 (one time crossing for each spectral parameter)

Assume \(h\in C^1(0,\infty)\), \(h>0\), and \(h'(t)<0\). For fixed \(x>0\), define
\[
z_x(t)=\frac{xg_x(t)}{h(t)}.
\]
Then
\[
z_x'(t)=x(1-z_x(t))-z_x(t)\frac{h'(t)}{h(t)}.
\]
At any point where \(z_x(t)=1\),
\[
z_x'(t)=-\frac{h'(t)}{h(t)}>0.
\]
Since \(z_x(0+)=0\) whenever \(h(t)\) has the benchmark \(t^{-1/2}\)-type singularity, the function \(z_x\) can cross the level one at most once, and only from below to above. Therefore \(H(t,x)=h(t)[1-z_x(t)]\) has at most one sign change in \(t\), from positive to negative.

### Lemma 3 (one spectral crossing for each time)

Under the same assumptions, fix \(t>0\), set
\[
G_t(u)=\frac{h(t-u)}{h(t)},\qquad 0<u<t,
\]
and
\[
R_t(x)=\frac{xg_x(t)}{h(t)}
=x\int_0^t e^{-xu}G_t(u)\,du.
\]
Because \(h\) is decreasing, \(G_t'(u)\ge0\). First integrate by parts on \([0,t-\varepsilon]\):
\[
R_{t,\varepsilon}(x)-1
=-e^{-x(t-\varepsilon)}G_t(t-\varepsilon)
+\int_0^{t-\varepsilon}e^{-xu}G_t'(u)\,du.
\]
After multiplying by \(e^{xt}\), differentiate with respect to \(x\), and then let \(\varepsilon\downarrow0\). If
\[
\lim_{\varepsilon\downarrow0}
\varepsilon e^{x\varepsilon}G_t(t-\varepsilon)=0,\qquad
\int_0^t(t-u)e^{x(t-u)}G_t'(u)\,du<\infty,
\]
the limit gives
\[
\frac{d}{dx}\left[e^{xt}(R_t(x)-1)\right]
=\int_0^t(t-u)e^{x(t-u)}G_t'(u)\,du\ge0.
\]
The displayed integrability holds, for example, for the benchmark endpoint asymptotic \(h(s)\asymp s^{-1/2}\), provided the corresponding differentiated asymptotic is controlled. Thus \(R_t(x)-1\), and hence \(H(t,x)\), has at most one sign change as \(x\) increases, from positive to negative.

These lemmas establish a row-wise and column-wise single-crossing property for \(H\), conditional on monotone decrease of the interpolation density \(h\). They do not establish TP2 or a general \(m+1\) variation-diminishing theorem for \(H\). Single-crossing of rows and columns alone is weaker than total positivity.

### Benchmark-specific unresolved checks

The Weyl/Tauberian result gives
\[
h(t)\sim \frac{11\ell_1}{2r_1\sqrt\pi}\,t^{-1/2},
\qquad t\downarrow0,
\]
so \(h\) is decreasing sufficiently close to zero if the asymptotic expansion can be differentiated with a controlled remainder. Its global monotonicity on \((0,\infty)\) has not yet been established. The next exact check is to derive a Stieltjes or spectral-integral representation for \(h\), or to certify the sign of \(h'\) on a compact interval and combine it with analytic endpoint tails.

The remaining proof chain is therefore:
1. establish global monotonicity (or a weaker unimodality property) of \(h\);
2. determine whether the single-crossing kernel \(H(t,x)\) is sign-regular of order two or belongs to a suitable one-sign-change variation-diminishing class;
3. if not, construct a valid spectral counterexample and replace the \(m+1\) conjecture by a bound that depends on the crossing geometry of \(H\) and \(\eta\).

## 9. A counterexample to universal TP2/RR2 of the derivative kernel

The single-crossing lemmas above do not imply that \(H(t,x)\) is TP2 or RR2. In fact, neither determinant orientation is valid for all positive decreasing completely monotone interpolation densities.

For
\[
h(t)=\sum_{j=1}^N w_j e^{-\lambda_jt},\qquad w_j>0,
\]
the derivative kernel is explicit:
\[
H(t,x)=\sum_{j=1}^N
w_j\frac{x e^{-xt}-\lambda_j e^{-\lambda_jt}}{x-\lambda_j},
\]
with the continuous value \(w_j(1-\lambda_jt)e^{-\lambda_jt}\) when \(x=\lambda_j\). After dividing \(h\) by its integral, it is a probability density; this positive normalization does not change the sign of any \(2\times2\) determinant of \(H\).

A four-exponential example gives a positive determinant:
\[
\begin{aligned}
(\lambda_1,\lambda_2,\lambda_3,\lambda_4)
&=(0.20258589,\,2.56260041,\,5.44555525,\,8.10844001),\\
(w_1,w_2,w_3,w_4)
&=(0.21137134,\,0.03392808,\,0.66689587,\,0.08780471),\\
(t_1,t_2)&=(0.28231779,\,12.51375627),\\
(x_1,x_2)&=(0.15460573,\,0.35049031).
\end{aligned}
\]
The matrix entries, before the common positive normalization of \(h\), are approximately
\[
\begin{pmatrix}
0.34259524&0.31183183\\
-0.03104250&-0.01739602
\end{pmatrix},
\]
and its determinant is
\[
\boxed{+3.72024\times10^{-3}.}
\]
A two-exponential example gives the opposite sign:
\[
(\lambda_1,\lambda_2)=(0.12280066,1.93741229),\quad
(w_1,w_2)=(0.11137667,0.88862333),
\]
\[
(t_1,t_2)=(1.10243487,2.44162388),\quad
(x_1,x_2)=(0.17480134,0.97863401),
\]
with matrix entries approximately
\[
\begin{pmatrix}
0.12177123&-0.06688516\\
0.00055358&-0.06747828
\end{pmatrix}
\]
and determinant
\[
\boxed{-8.17989\times10^{-3}.}
\]

Thus no universal TP2 or RR2 theorem for \(H\) can follow merely from positivity, monotonicity, or complete monotonicity of \(h\). These examples are analytic finite-mixture counterexamples, not counterexamples within the specific Robin spectral-interpolation family. The latter may have additional structure that remains to be investigated.

The correct next target is therefore narrower: characterize the special interpolation densities generated by the paired Robin spectra, and test the \(2\times2\) minors of their derivative kernels using the exact spectral products. If a fixed determinant sign fails even there, the \(m+1\) bound must use a different structural invariant rather than TP2 of \(H\).

## 10. The actual three-layer Robin derivative kernel has mixed determinant signs

The preceding finite-mixture counterexamples show that generic complete monotonicity of \(h\) is insufficient. We therefore evaluated the derivative kernel generated by the actual three-layer Robin spectral interpolation.

For each truncation \(N\), define
\[
\widehat{\bar\rho}_N(p)
=\frac{e^{-\psi_{L,N}(p)}-e^{-\psi_{R,N}(p)}}
{\psi_{R,N}(p)-\psi_{L,N}(p)}
\]
using the first \(N\) conditional modes, and compute
\[
H_N(t,x)=\mathcal L^{-1}\left[
\frac{p}{p+x}\widehat{\bar\rho}_N(p)
\right](t)
\]
by 35-digit de Hoog inversion. The two fixed minors are
\[
D_-=
\det\begin{pmatrix}
H_N(0.02,20)&H_N(0.02,50)\\
H_N(0.08,20)&H_N(0.08,50)
\end{pmatrix},
\]
and
\[
D_+=
\det\begin{pmatrix}
H_N(0.08,50)&H_N(0.08,100)\\
H_N(0.20,50)&H_N(0.20,100)
\end{pmatrix}.
\]

The computed values are:

| \(N\) | \(D_-\) | \(D_+\) |
|---:|---:|---:|
| 20 | \(-45.12707869\) | \(+0.0180467450\) |
| 40 | \(-45.29683375\) | \(+0.0182197225\) |
| 60 | \(-45.34998550\) | \(+0.0182776307\) |
| 80 | \(-45.37585202\) | \(+0.0183066192\) |
| 100 | \(-45.39113125\) | \(+0.0183240160\) |

The determinant signs are stable under refinement from 20 to 100 modes. A separate \(N=40\) inversion using both de Hoog and Talbot algorithms gives the same signs and values to the displayed precision.

Thus the actual benchmark's finite spectral approximants exhibit both determinant orientations. This is strong numerical evidence that the limiting Robin derivative kernel is neither TP2 nor RR2. The result is not yet an infinite-spectrum theorem: a rigorous uniform bound on the omitted spectral tail along the inverse-Laplace contour is still required before transferring the determinant signs to \(N=\infty\).

The same \(N=40\) calculation gives \(h'(t)<0\) at all seven tested times from \(10^{-4}\) to \(0.2\). The corresponding derivative-kernel grid has at most one sign change in each sampled row and column. These are numerical diagnostics; global monotonicity of \(h\) and the conditional single-crossing properties remain to be proved analytically.

Reproduction package:
- `research/robin-derivative-kernel/input.json`
- `research/robin-derivative-kernel/convergence_minors_20_100.py`
- `research/robin-derivative-kernel/convergence_results.json`
- `research/robin-derivative-kernel/SHA256SUMS.txt`

## 11. Finite-truncation residue formula and the spectral-overlap index

For a finite truncation at \(N\), the residual-transform difference is rational:
\[
\widehat\sigma_N(p)
=\frac{P_R\prod_{\delta_j>0}(1+p/\nu_j)\prod_{\delta_j<0}(1+p/\mu_j)
-P_L\prod_{\delta_j<0}(1+p/\nu_j)\prod_{\delta_j>0}(1+p/\mu_j)}
{\prod_{j=1}^N(1+p/\mu_j)}.
\]
Since \(\mu_1<\cdots<\mu_N\), its continuous density is an exponential polynomial
\[
s_N(t)=\sum_{k=1}^N c_k e^{-\mu_k t},
\qquad
c_k=\operatorname*{Res}_{p=-\mu_k}\widehat\sigma_N(p).
\]

Define the branch-specific numerator rates
\[
\alpha_j^R=
\begin{cases}\nu_j,&\delta_j>0,\\\mu_j,&\delta_j<0,\end{cases}
\qquad
\alpha_j^L=
\begin{cases}\nu_j,&\delta_j<0,\\\mu_j,&\delta_j>0.\end{cases}
\]
At a spectral-order switch, \(\nu_j<\mu_{j+1}\). Therefore both sequences \(\alpha_j^R\) and \(\alpha_j^L\) are strictly increasing.

For \(\delta_k>0\), direct residue evaluation gives
\[
c_k=P_R\mu_k\left(1-\frac{\mu_k}{\nu_k}\right)
\frac{\prod_{j\ne k}(1-\mu_k/\alpha_j^R)}
{\prod_{j\ne k}(1-\mu_k/\mu_j)}.
\tag{26}
\]
For \(\delta_k<0\),
\[
c_k=-P_L\mu_k\left(1-\frac{\mu_k}{\nu_k}\right)
\frac{\prod_{j\ne k}(1-\mu_k/\alpha_j^L)}
{\prod_{j\ne k}(1-\mu_k/\mu_j)}.
\tag{27}
\]
Introduce the spectral-overlap counts
\[
d_k^R=\#\{j<k:\alpha_j^R>\mu_k\},\qquad
d_k^L=\#\{j<k:\alpha_j^L>\mu_k\}.
\]
All factors with \(j>k\) are positive, while the denominator has exactly \(k-1\) negative factors. Hence
\[
\boxed{
\operatorname{sgn}c_k=
\begin{cases}
(-1)^{d_k^R},&\delta_k>0,\\
-(-1)^{d_k^L},&\delta_k<0.
\end{cases}}
\tag{28}
\]
The residue signs are therefore controlled by the number of earlier residual numerator rates that lie above the current common pole \(\mu_k\). This is an off-diagonal spectral-overlap invariant; it is different from the number \(m\) of sign changes of the diagonal sequence \(\ell_n-r_n\).

### Benchmark consequence

For the three-layer benchmark, \(\delta_1<0\) and \(\delta_n>0\) for \(2\le n\le N\). Thus
\[
d_1^L=0,\qquad
d_k^R=\#\{2\le j<k:\ell_j>r_k\},\quad k\ge2.
\]
At \(N=20\), the diagonal spectral sequence has one sign change, but the residue coefficient sequence has eight sign changes. The first twenty residue signs are
\[
(-,+,+,-,-,+,+,+,+,-,-,+,+,+,-,-,-,+,+,-).
\]
The exponential-polynomial density itself nevertheless has only two positive zeros in this truncation:
\[
\boxed{
t_1=4.7607489485\times10^{-4},\qquad
t_2=3.4098740318\times10^{-2}.
}
\]
These roots were obtained from the 80-digit residue sum. This illustrates that the raw residue-sign Descartes bound is not sharp: coefficient sign variation can be much larger than the observed time-domain sign variation.

The overlap count \(d_k^R\) increases because \(\ell_j\) can overtake later right poles \(r_k\), even though the diagonal comparison \(\ell_n-r_n\) changes sign only once. Consequently, a proof of the \(m+1\) conjecture cannot rely only on the signs of the partial-fraction residues. A sharper argument must exploit quantitative cancellation among the exponential terms, or a more refined invariant of the ordered overlap geometry.

The finite-\(N\) result is exact for the rational truncation. It does not establish the corresponding zero count for the infinite-spectrum residual density; the finite truncation and infinite-activity limits must be connected uniformly on compact time intervals.

The residue-overlap calculation is archived under `research/residue-overlap/`. For \(N=20\), the continuous density has exactly two sign-changing zeros in the scanned interval, while the coefficient sequence has eight sign changes. The latter gives a valid but much weaker exponential-polynomial Descartes bound.

### Restricted signed-ratio test on the actual spectral support

The negative block of \(\eta\) is \((\ell_1,r_1)\), and the first positive block is \((r_2,\ell_2)\). We tested the derivative-kernel minor using \(x_1=20\in(\ell_1,r_1)\) and \(x_2=110\in(r_2,\ell_2)\), both inside the actual support of opposite signs. At \(N=20\),
\[
\det[H(t_i,x_j)]_{i,j=1}^2
=-1.8811448\times10^{-2}
\quad\text{for }(t_1,t_2)=(0.08,0.20),
\]
whereas
\[
\det[H(t_i,x_j)]_{i,j=1}^2
=+2.8679337\times10^{-5}
\quad\text{for }(t_1,t_2)=(0.20,0.50).
\]
Thus even the cross-block \(2\times2\) minors do not have a fixed orientation in this finite spectral approximation. A direct signed-ratio-monotonicity argument between the negative and positive spectral blocks is therefore unavailable in this benchmark. This is a finite-\(N\), high-precision inverse-Laplace diagnostic, not an infinite-spectrum certificate.


## 12. Exponential-tilt reduction to self-decomposability in the one-crossing benchmark

Assume the global one-crossing spectral pattern
\[
\ell_1<r_1,\qquad r_n<\ell_n\quad(n\ge2),
\qquad r_2>\ell_1.
\tag{29}
\]
Then the residual laws have the special form
\[
\rho_L=\frac{\ell_1}{r_1}\delta_0+
\left(1-\frac{\ell_1}{r_1}\right)\operatorname{Exp}(\ell_1),
\qquad
\rho_R=\mathop{*}_{n\ge2}\gamma_n,
\]
where
\[
\widehat\gamma_n(p)=\frac{1+p/\ell_n}{1+p/r_n}.
\]
Write \(f_R\) for the density of \(\rho_R\). Since \(r_n>\ell_1\), the exponential moment
\[
M_R(\ell_1)=\int_0^\infty e^{\ell_1t}\rho_R(dt)
=\prod_{n\ge2}\frac{1-\ell_1/\ell_n}{1-\ell_1/r_n}
\]
is finite. Define the exponential tilt
\[
\widetilde\rho_R(dt)=M_R(\ell_1)^{-1}e^{\ell_1t}\rho_R(dt).
\]
Its Lévy density is
\[
\widetilde\pi_R(t)=\frac{k(t)}{t},\qquad
\boxed{
k(t)=\sum_{n\ge2}
\left(e^{-(r_n-\ell_1)t}-e^{-(\ell_n-\ell_1)t}\right).
}
\tag{30}
\]

A positive infinitely divisible law on \([0,\infty)\) with Lévy density \(k(t)/t\) is self-decomposable if \(k\) is nonincreasing. By Yamazato's unimodality theorem, every self-decomposable law has a unimodal density. Therefore the following is an immediate conditional result.

**Theorem 3 (two-crossing bound under tilted heat-trace monotonicity).**
Under (29), suppose
\[
\boxed{k'(t)\le0\quad\text{for all }t>0.}
\tag{31}
\]
Then the tilted density \(\widetilde f_R(t)\), and hence \(g(t)=e^{\ell_1t}f_R(t)=M_R(\ell_1)\widetilde f_R(t)\), is unimodal. The continuous density of the residual signed measure is
\[
s(t)=P_Rf_R(t)
-P_L\left(1-\frac{\ell_1}{r_1}\right)\ell_1e^{-\ell_1t}
=e^{-\ell_1t}\left[
P_Rg(t)-P_L\left(1-\frac{\ell_1}{r_1}\right)\ell_1
\right].
\]
A horizontal level of a unimodal function is crossed at most twice. Thus \(s\) has at most two sign changes. The infinite product has no atom at zero because
\[
\sum_{n\ge2}\log(\ell_n/r_n)=\infty
\]
when \(\ell_n/r_n\to(\mathcal L_R/\mathcal L_L)^2>1\). Moreover, Weyl asymptotics give
\[
\psi_R(p)\sim(\mathcal L_R-\mathcal L_L)\sqrt p=\frac2{11}\sqrt p.
\]
The Chernoff bound
\[
\rho_R([0,t])\le \inf_{p>0}\exp\{pt-\psi_R(p)\}
\]
therefore yields \(\rho_R([0,t])\le \exp[-c/t+o(t^{-1})]\) for some \(c>0\). Under the unimodality already obtained from (31), this small-ball estimate forces \(f_R(t)\to0\) as \(t\downarrow0\): on the increasing side, \(t f_R(t)\le \rho_R([0,2t])\), and if the mode is at zero, \(t f_R(t)\le \rho_R([0,t])\). Hence the continuous residual density is negative near zero, matching the negative atom of \(\sigma\). Therefore
\[
\boxed{S^-(\sigma)\le2=m+1.}
\tag{32}
\]
This proves the desired \(m+1\) bound for the one-crossing first-mode pattern, conditional only on the scalar monotonicity inequality (31) and the stated endpoint properties. It does not establish the bound for arbitrary \(m\).

The monotonicity condition can be written as a shifted relative heat-trace inequality:
\[
k'(t)=
-\sum_{n\ge2}(r_n-\ell_1)e^{-(r_n-\ell_1)t}
+\sum_{n\ge2}(\ell_n-\ell_1)e^{-(\ell_n-\ell_1)t}.
\tag{33}
\]
Thus the remaining analytic task for the benchmark is to prove domination of the right-interval shifted heat-trace derivative over the left-interval one.

### Endpoint asymptotics reduce the monotonicity proof to a compact interval

The condition \(k'(t)\le0\) has the correct sign at both endpoints, as follows from the spectral asymptotics.

At short times, the one-dimensional Weyl heat-trace law gives
\[
\sum_{n\ge2}e^{-r_nt}
=\frac{\mathcal L_R}{2\sqrt{\pi t}}+O(1),
\qquad
\sum_{n\ge2}e^{-\ell_nt}
=\frac{\mathcal L_L}{2\sqrt{\pi t}}+O(1).
\]
For the piecewise-constant regular Sturm--Liouville problems here, the differentiated heat-trace expansion has the corresponding leading term. Therefore
\[
k(t)=\frac{\mathcal L_R-\mathcal L_L}{2\sqrt{\pi}}t^{-1/2}+O(1),
\]
and
\[
\boxed{
k'(t)=-\frac{\mathcal L_R-\mathcal L_L}{4\sqrt{\pi}}t^{-3/2}
+O(t^{-1}).
}
\tag{34}
\]
Since \(\mathcal L_R-\mathcal L_L=2/11>0\), this proves \(k'(t)<0\) for all sufficiently small \(t\), once the differentiated remainder is made explicit.

At long times, the first active right mode is \(r_2\), and \(r_2<\ell_2,r_3\). Hence
\[
k(t)=e^{-(r_2-\ell_1)t}
\left[1+O(e^{-\delta t})\right],
\]
where
\[
\delta=\min\{r_3-r_2,\ell_2-r_2\}>0.
\]
Differentiation gives \(k'(t)<0\) for all sufficiently large \(t\).

Thus the global condition (31) reduces to a compact-interval problem: establish explicit short-time and long-time cutoffs from the differentiated Weyl remainder and the spectral gap, then certify \(k'<0\) on the remaining compact interval using interval-enclosed eigenvalues and a uniform high-mode tail bound.

### Exact termwise tail-sign reduction

Define
\[
a_n=r_n-\ell_1,\qquad b_n=\ell_n-\ell_1,\qquad 0<a_n<b_n.
\]
The \(n\)-th summand in \(k'(t)\) is
\[
\phi_n(t)=b_ne^{-b_nt}-a_ne^{-a_nt}.
\]
Its unique zero is
\[
\tau_n=\frac{\log(b_n/a_n)}{b_n-a_n}
=\frac1{\mathsf L(a_n,b_n)},
\]
where
\[
\mathsf L(a,b)=\int_0^1a^{1-s}b^s\,ds
\]
is the logarithmic mean. The logarithmic mean is strictly increasing in each argument. Since both \(a_n\) and \(b_n\) are strictly increasing with \(n\), \(\tau_n\) is strictly decreasing:
\[
\boxed{\tau_2>\tau_3>\tau_4>\cdots.}
\tag{35}
\]
Consequently,
\[
\boxed{k'(t)<0\quad\text{for every }t\ge\tau_2,}
\tag{36}
\]
because every summand \(\phi_n(t)\le0\) there, with strict inequality for \(t>\tau_2\). This is an exact termwise theorem under the global one-crossing spectral ordering (29). It requires no heat-trace approximation.

For the three-layer benchmark,
\[
a_2=r_2-\ell_1=89.27658216,\qquad
b_2=\ell_2-\ell_1=161.52154818,
\]
and
\[
\boxed{\tau_2=0.008206791089103374.}
\]
The first 100 computed thresholds are strictly decreasing; the first values are
\[
0.00820679,\ 0.00239762,\ 0.00115740,\ 0.00080810,\ 0.00053981,\ldots
\]
The numerical sequence supports the exact monotonicity proof, while the proof itself follows solely from monotonicity of the two spectra.

Thus the global monotonicity problem is reduced to the short-time interval
\[
\boxed{0<t<0.008206791089103374.}
\]
On this interval the individual low-mode summands can be positive, and the proof must use the collective high-frequency heat-trace contribution. The differentiated Weyl expansion supplies the leading negative term
\[
k'(t)\sim-\frac{\mathcal L_R-\mathcal L_L}{4\sqrt\pi}t^{-3/2}.
\]
The remaining task is to make its remainder explicit near zero and certify the intervening compact interval.

### Numerical diagnostic for (31)

Transfer-matrix spectra were computed through \(N=100\). For the finite sums, \(k_N'(t)<0\) at every tested time \(t\ge10^{-5}\) once \(N=80\) (and for all tested times once \(N=100\)). At smaller times, finite truncations show a positive boundary-layer artifact because they omit high modes. Adding the leading Weyl continuum tail
\[
r_n\sim(\pi n/\mathcal L_R)^2,\qquad
\ell_n\sim(\pi n/\mathcal L_L)^2
\]
makes the sampled \(k'\) negative throughout \(10^{-8}\le t\le0.2\), with the combined diagnostic ranging from approximately \(-2.56\times10^{10}\) to \(-1.57\times10^{-6}\). This is exploratory evidence only: the leading Weyl integral is not a rigorous remainder enclosure, and (31) remains unproved.

Reproduction package:
- `research/robin-tilted-selfdecomp/input.json`
- `research/robin-tilted-selfdecomp/verify_tilted_levy_monotonicity.py`
- `research/robin-tilted-selfdecomp/results.json`
- `research/robin-tilted-selfdecomp/SHA256SUMS.txt`

## 13. A complete three-region reduction for the tilted monotonicity condition

The condition \(k'(t)\le0\) can be reduced to a short-time analytic bound, a compact finite-sum enclosure, and a long-time termwise bound.

### 13.1 Global spectral ordering reduces to seven eigenvalue comparisons

In resistance coordinate, the left conditional problem has two constant-weight pieces with optical lengths
\[
L_{L,1}=\frac5{66},\qquad L_{L,2}=\frac{16}{66},
\qquad \mathcal L_L=\frac7{22},
\]
and the right conditional problem is a single constant-weight interval with
\[
\mathcal L_R=\frac12.
\]
For a constant-weight interval of optical length \(L\), any separated Robin/Dirichlet/Neumann eigenvalue counting function satisfies
\[
N_{BC}(\lambda)=\frac{L\sqrt\lambda}{\pi}+E_{BC}(\lambda),
\qquad |E_{BC}(\lambda)|\le1.
\]
Dirichlet--Neumann bracketing at the left internal interface gives
\[
N_L(\lambda)\le\frac{\mathcal L_L\sqrt\lambda}{\pi}+2.
\]
Replacing the right Robin endpoint by a Dirichlet endpoint gives
\[
N_R(\lambda)\ge\frac{\mathcal L_R\sqrt\lambda}{\pi}-1.
\]
The complementary Dirichlet bracketing on the two left subintervals and Neumann comparison at the right endpoint give
\[
N_L(\lambda)\ge\frac{\mathcal L_L\sqrt\lambda}{\pi}-2,
\qquad
N_R(\lambda)\le\frac{\mathcal L_R\sqrt\lambda}{\pi}+1.
\]
Together these four bounds imply
\[
N_R(\lambda)-N_L(\lambda)
=\frac{(\mathcal L_R-\mathcal L_L)\sqrt\lambda}{\pi}+E(\lambda),
\qquad |E(\lambda)|\le3.
\]
At \(\lambda=\ell_n\), \(N_L(\ell_n)=n\), and hence
\[
N_R(\ell_n)\ge
\frac{\mathcal L_R}{\mathcal L_L}(n-2)-1
=\frac{11}{7}(n-2)-1.
\]
For every \(n\ge8\), the right-hand side is strictly larger than \(n\). Therefore
\[
\boxed{r_n<\ell_n\quad\text{for every }n\ge8.}
\tag{37}
\]
Consequently, the global one-crossing pattern
\[
\ell_1<r_1,\qquad r_n<\ell_n\ (n\ge2)
\]
reduces to the finite comparisons \(\ell_1<r_1\), \(r_2>\ell_1\), and \(r_n<\ell_n\) for \(2\le n\le7\). The transfer-matrix values for these seven modes satisfy all these inequalities. A formal mode-indexed interval root certificate for these finite comparisons is included in the remaining verification gate below.

### 13.2 Explicit short-time negativity

Let
\[
S_R(t)=\sum_{n\ge1}e^{-r_nt},\qquad
S_L(t)=\sum_{n\ge1}e^{-\ell_nt},\qquad
D(t)=S_R(t)-S_L(t).
\]
The counting-function estimates above imply
\[
N_R(\lambda)-N_L(\lambda)
=\frac{\Delta\mathcal L}{\pi}\sqrt\lambda+E(\lambda),
\qquad |E(\lambda)|\le3,
\quad
\Delta\mathcal L=\frac2{11}.
\]
Using
\[
D(t)=t\int_0^\infty e^{-\lambda t}(N_R-N_L)(\lambda)\,d\lambda
\]
and differentiating,
\[
D(t)\le\frac{\Delta\mathcal L}{2\sqrt{\pi t}}+3,
\]
\[
D'(t)\le
-\frac{\Delta\mathcal L}{4\sqrt\pi}t^{-3/2}
+\frac6{e\,t}.
\]
Since
\[
k(t)=e^{\ell_1t}\left[D(t)-e^{-r_1t}+e^{-\ell_1t}\right],
\]
we have
\[
k'(t)=e^{\ell_1t}
\left[D'(t)+\ell_1D(t)+(r_1-\ell_1)e^{-r_1t}\right].
\]
Using the conservative root bounds \(\ell_1<14.234\) and \(r_1-\ell_1<6.724\), the right-hand side is strictly negative for
\[
\boxed{0<t\le t_0:=1.3\times10^{-4}.}
\tag{38}
\]
Indeed, after multiplying the upper bound by \(t^{3/2}\) and setting \(y=\sqrt t\), it is bounded above by
\[
-\frac{\Delta\mathcal L}{4\sqrt\pi}
+\frac6e y
+14.234\frac{\Delta\mathcal L}{2\sqrt\pi}y^2
+(3\cdot14.234+6.724)y^3,
\]
which is already negative at \(y=\sqrt{1.3\times10^{-4}}\) and is increasing in \(y>0\).

### 13.3 Compact-interval enclosure and tail sign

The logarithmic-mean threshold theorem gives
\[
\tau_n=\frac{\log(b_n/a_n)}{b_n-a_n}
=\frac1{\mathsf L(a_n,b_n)},\quad
a_n=r_n-\ell_1,\quad b_n=\ell_n-\ell_1,
\]
and \(\tau_n\) is strictly decreasing. For the benchmark,
\[
\tau_2=0.008206791089103374,\qquad
\tau_{100}=1.5702133953391492\times10^{-6}<t_0.
\]
Hence every summand with \(n\ge101\) is nonpositive throughout \(t\ge t_0\).

On the compact interval
\[
[t_0,\tau_2]=[1.3\times10^{-4},\,0.0082067910891\ldots],
\]
the first 100 modes were enclosed with 80-digit root bisection and 60-digit outward interval arithmetic. The interval was divided into 2,000 subintervals. On each subinterval \(I=[u,v]\), a midpoint estimate was enlarged by the rigorous derivative bound
\[
\sup_{t\in I}|k_{100}''(t)|
\le\sum_{n=2}^{100}
\left(a_n^2e^{-a_nu}+b_n^2e^{-b_nu}\right).
\]
The largest resulting upper bound was
\[
\boxed{
\sup_{t\in[t_0,\tau_2]}k_{100}'(t)
\le-39.4547060659<0.
}
\tag{39}
\]
Thus, conditional on the 100 root brackets being certified as the first 100 eigenvalues and on the global spectral ordering (37) plus the first seven comparisons, the infinite tail is nonpositive and
\[
k'(t)\le k_{100}'(t)<0
\quad(t_0\le t\le\tau_2).
\]
For \(t\ge\tau_2\), all terms are nonpositive by the termwise threshold theorem. Together with (38), this closes the analytic sign argument.

### 13.4 Sturm--Prüfer mode-index certification completed

The first 100 left and right conditional roots have now been independently indexed by interval Prüfer zero counts. For each mode \(n=1,\ldots,100\), the lower and upper endpoints of its high-precision root bracket have zero counts
\[
(n-1,n)
\]
for both the left Robin--Dirichlet problem and the reversed-right Robin--Dirichlet problem. The characteristic function at the two bracket endpoints has opposite interval-certified signs. Sturm oscillation and simplicity of separated eigenvalues therefore identify each bracket as the \(n\)-th eigenvalue; the dense scan is only used to seed brackets.

At \(\lambda_{\max}=1.2\times10^6\), the independent Prüfer counts are 111 left modes and 174 right modes. The first seven eigenvalue intervals give
\[
\ell_1<r_1,\qquad r_n<\ell_n\quad(2\le n\le7).
\]
Also \(r_2>\ell_1\). The counting-function argument in Section 13.1 gives \(r_n<\ell_n\) for all \(n\ge8\). Hence the global one-crossing spectral ordering
\[
\boxed{\ell_1<r_1,\qquad r_n<\ell_n\quad(n\ge2)}
\]
is now established for the benchmark.

The compact-interval enclosure in Section 13.3 uses the same transfer-matrix root seeds and the same initial \(k\)-brackets, with 130 bisections instead of 45. Those brackets are nested inside the 45-bisection brackets certified here. Thus the finite-sum interval enclosure is now tied to the correct first 100 eigenvalues, and the omitted tail is termwise nonpositive.

Combining the short-time analytic bound (38), the compact interval bound (39), and the long-time threshold theorem proves
\[
\boxed{k'(t)<0\quad\text{for every }t>0.}
\]
Consequently the exponentially tilted right residual law is self-decomposable and unimodal. Since the left residual law consists of one zero-inflated exponential factor, the continuous density difference is an exponential times a horizontal-level difference of a unimodal density. Its continuous part has at most two sign changes. The zero-time atom and the initial continuous density are both negative, so the full residual signed measure satisfies
\[
\boxed{S^-(\sigma)\le2.}
\tag{40}
\]

This is a theorem about the residual signed measure. A separate higher-order variation argument is still required to transfer a two-sign-change input bound through the common kernel \(K\) to the physical cumulative-capture difference \(K*\sigma\); TP2 alone only supplies the order-two variation-diminishing statement. The existing first-mode/strict-log-concavity proof in the three-layer manuscript remains the route for its physical \(N_{\rm cross}\le2\) theorem.

Sturm--Prüfer reproducibility package:
- `research/sturm-prufer-index/input.json`
- `research/sturm-prufer-index/verify_sturm_prufer_indices.py`
- `research/sturm-prufer-index/results.json`
- `research/sturm-prufer-index/SHA256SUMS.txt`

Compact-interval package:
- `research/robin-kprime-compact/`

## 14. Finite-mode TP3 test of the common CDF kernel

The physical cumulative-capture difference is \(\Delta=K*\sigma\). Since the residual signed measure now has at most two sign changes in the benchmark, a direct order-three variation-diminishing theorem for the common CDF kernel would be a natural route to transfer that bound to \(\Delta\).

For a finite spectral truncation, the common CDF has Laplace transform
\[
\widehat K_N(p)=\frac1p\prod_{n=1}^N\frac{1+p/\mu_n}{1+p/\lambda_n}
\]
and partial-fraction form
\[
K_N(t)=1+\sum_{n=1}^N c_n e^{-\lambda_nt},\qquad t>0.
\]
A fixed \(3\times3\) minor was tested at
\[
t=(0.0693240273,\,0.0989831667,\,0.2845742056),
\]
\[
s=(-0.0089908380,\,0.0427065584,\,0.0760922330).
\]
The same minor is negative for all truncations:
\[
\begin{array}{c|r}
N&\det[K_N(t_i-s_j)]\\\hline
20&-1.9215851\times10^{-2}\\
40&-1.9318958\times10^{-2}\\
60&-1.9352445\times10^{-2}\\
80&-1.9369036\times10^{-2}\\
100&-1.9378944\times10^{-2}\\
120&-1.9385530\times10^{-2}\\
140&-1.9390230\times10^{-2}\\
160&-1.9393749\times10^{-2}\\
170&-1.9395196\times10^{-2}
\end{array}
\]
All positive arguments \(t_i-s_j\) are at least \(0.0228909\); the one negative argument gives a structural zero in the first row. The determinant converges numerically to approximately \(-1.94\times10^{-2}\).

This is strong finite-mode evidence against TP3 of the common CDF kernel. Since \(K_N(t)\to K(t)\) at each positive continuity point, the limiting determinant is the limit of these finite determinants. A rigorous tail enclosure is still required to certify that the limiting determinant remains negative. Until then, no infinite-spectrum failure of TP3 is claimed.

Reproduction package:
- `research/common-kernel-tp3-diagnostic/input.json`
- `research/common-kernel-tp3-diagnostic/check_common_kernel_tp3.py`
- `research/common-kernel-tp3-diagnostic/results.json`
- `research/common-kernel-tp3-diagnostic/SHA256SUMS.txt`

## 15. Exact bridge to the physical cumulative-capture difference

For equal branch probabilities \(P_L=P_R=P\), define the residual CDF difference
\[
G(t)=F_L(t)-F_R(t),\qquad F_i(t)=\rho_i([0,t]).
\]
Its Laplace transform is
\[
\widehat G(p)=\frac{\widehat\rho_L(p)-\widehat\rho_R(p)}p.
\]
From the logarithmic-mean interpolation identity,
\[
\widehat q(p)\widehat{\bar\rho}(p)
=\frac{\widehat\rho_L(p)-\widehat\rho_R(p)}p,
\]
and hence
\[
\boxed{G=q*\bar\rho.}
\tag{41}
\]

Let \(\kappa\) be the common-delay probability density, so that \(K(t)=\int_0^t\kappa(u)\,du\) and \(\widehat K(p)=\widehat\kappa(p)/p\). The physical cumulative-capture difference
\[
\Delta(t)=P(K*\rho_R)(t)-P(K*\rho_L)(t)
\]
therefore satisfies
\[
\boxed{
\Delta(t)=-P(\kappa*G)(t)
=-P(\kappa*q*\bar\rho)(t).
}
\tag{42}
\]
This identity removes the time derivative from the residual-measure representation and exposes the exact smoothing operator that acts on the residual CDF difference.

### Lemma 4 (the residual CDF difference has at most one sign change)

For the one-crossing benchmark, the residual signed measure
\[
\sigma=P(\rho_R-\rho_L)
\]
has a negative atom at zero and a continuous density that is negative near both endpoints and has at most two sign changes. Since
\[
G(0+)=P\left(\frac{\ell_1}{r_1}-0\right)>0,\qquad
G(\infty)=0,\qquad
G'(t)=-\frac1P s_\sigma(t),
\]
the derivative \(G'\) is positive near zero and near infinity and has at most two sign changes. Its only possible nontrivial sign pattern is \(+,-,+\). Thus \(G\) first increases, then decreases, and finally increases to zero from below. Consequently
\[
\boxed{S^-(G)\le1.}
\tag{43}
\]
If the middle negative interval is nonempty, \(G\) has exactly one sign change from positive to negative.

This is a stronger and more directly relevant input statement than \(S^-(\sigma)\le2\): the physical cumulative-capture difference is obtained by smoothing a one-sign-change function \(G\), rather than a two-sign-change measure \(\sigma\).

### Remaining physical variation problem

Equation (42) reduces the physical crossing question to
\[
S^-(\kappa*G)\stackrel{?}{\le}S^-(G)\le1.
\]
The common CDF kernel \(K(t-s)\) is TP2, but the convolution kernel in (42) is its density \(\kappa(t-s)\). TP2 of the CDF does not imply TP2 of its density. In fact, the finite-mode common CDF has a negative TP3 minor, so no higher-order TP assumption should be made without proof.

The exact next task is to establish a one-sign-change variation-diminishing property for the specific common-delay density \(\kappa\) acting on the residual CDF difference \(G\), or to exploit the additional shape information \(G'=+,-,+\). The physical benchmark's exact one-crossing theorem remains independently established by the first-mode strict-log-concavity argument. Equation (42) provides a new route for connecting the common-kernel and residual-measure theories, but the variation-diminishing step is not yet proved.

## 16. Shape of the common-delay density and the remaining convolution obstruction

The exact physical identity (42) involves the common-delay density \(\kappa=K'\), not the CDF kernel \(K\). Its Laplace transform is
\[
\boxed{
\widehat\kappa(p)=
\prod_{n\ge1}\frac{1+p/\mu_n}{1+p/\lambda_n}.
}
\tag{44}
\]
For a finite truncation, write
\[
K_N(t)=1+\sum_{n=1}^N c_n e^{-\lambda_nt},
\qquad
\kappa_N(t)=\sum_{n=1}^N a_n e^{-\lambda_nt},
\quad a_n=-\lambda_nc_n.
\]
The translation kernel \(\kappa_N(t-s)\) is TP2 precisely when \(\log\kappa_N\) is concave on its positive support. It is RR2 when \(\log\kappa_N\) is convex there.

Using the first ten full Robin eigenvalues and the first ten spectral-minimum rates of the benchmark, the partial-fraction coefficients of \(\kappa_{10}\) have signs
\[
(+,+,-,+,+,+,+,-,-,-).
\]
The density is positive and decreasing at all twelve tested times from \(10^{-4}\) to \(1\), but its logarithmic curvature
\[
(\log\kappa_{10})''
=\frac{\kappa_{10}''}{\kappa_{10}}
-\left(\frac{\kappa_{10}'}{\kappa_{10}}\right)^2
\]
changes sign at
\[
\boxed{t_*=0.1014619320894\ldots.}
\]
It is negative at \(t=0.1\) and positive at \(t=0.12\), remaining positive at the later tested times. Thus this finite approximation is neither globally TP2 nor globally RR2 as a translation kernel. The density is not a PF2 kernel at this truncation.

This rules out the direct argument that \(\kappa\) is globally log-concave and hence variation diminishing. It also does not establish a failure theorem for the infinite density: the sign change of the finite-\(N\) logarithmic curvature must be shown to persist under the infinite spectral limit before making that claim.

The remaining physical crossing problem is now precisely
\[
\Delta(t)=-P(\kappa*G)(t),\qquad S^-(G)\le1.
\]
A general one-sign-change variation-diminishing theorem for arbitrary positive \(\kappa\) is false, and the finite common-delay density is not PF2. The next useful route is to exploit the special tail structure of \(\kappa\) and \(G\), rather than a global shape class:
1. derive the dominant exponential tail of \(\kappa\) from the first full Robin pole \(\lambda_1\);
2. evaluate the weighted residual-CDF moment \(\widehat G(-\lambda_1)=\int_0^\infty e^{\lambda_1t}G(t)\,dt\), which fixes the eventual sign of \(\kappa*G\);
3. seek a monotone-ratio or one-turning-point theorem for the ratio of the positive and negative parts of \(\kappa*G\), using the actual spectral products.

Reproduction package: `research/common-kernel-density-shape/`.

## 17. Rigorous sign of the physical late-time tail

The exact identity
\[
\Delta(t)=-P(\kappa*G)(t),\qquad G=F_L-F_R,
\]
allows the eventual physical sign to be determined from one exponential moment of \(G\).

Let \(\lambda_1\) be the first full Robin--Robin eigenvalue. The first pole of
\[
\widehat\kappa(p)=\prod_{n\ge1}\frac{1+p/\mu_n}{1+p/\lambda_n}
\]
is simple at \(p=-\lambda_1\), with residue
\[
A_1=\lambda_1\left(1-\frac{\lambda_1}{\mu_1}\right)
\prod_{n\ge2}
\frac{1-\lambda_1/\mu_n}{1-\lambda_1/\lambda_n}>0.
\]
The next pole is at \(-\lambda_2\), so the common-delay density has the dominant tail
\[
\kappa(t)\sim A_1e^{-\lambda_1t}.
\tag{45}
\]

The exponential moment of the residual CDF difference is
\[
\widehat G(-\lambda_1)
=\int_0^\infty e^{\lambda_1t}G(t)\,dt
=\frac{M_L(\lambda_1)-M_R(\lambda_1)}{-\lambda_1},
\tag{46}
\]
where
\[
M_L(\lambda_1)=
\frac{1-\lambda_1/r_1}{1-\lambda_1/\ell_1},
\qquad
M_R(\lambda_1)=
\prod_{n\ge2}
\frac{1-\lambda_1/\ell_n}{1-\lambda_1/r_n}.
\]

The sign \(M_L>M_R\) can be proved without evaluating the infinite product. The right conditional problem is a constant-coefficient interval of optical length \(\mathcal L_R=1/2\), Dirichlet at the source and Robin at the outer endpoint. Robin--Neumann eigenvalue monotonicity gives
\[
r_n\ge \left(\frac{(n-\tfrac12)\pi}{\mathcal L_R}\right)^2
=4\pi^2(n-\tfrac12)^2.
\]
For \(n\ge2\), since \(\ell_n>r_n>\lambda_1\),
\[
\begin{aligned}
\log M_R
&=\sum_{n\ge2}
\log\left[
1+\frac{\lambda_1(1/r_n-1/\ell_n)}
{1-\lambda_1/r_n}
\right]\\
&\le
\frac{\lambda_1}{1-\lambda_1/r_2}
\sum_{n\ge2}\frac1{r_n}\\
&\le
\frac{\lambda_1}{1-\lambda_1/(9\pi^2)}
\frac{\frac{\pi^2}{2}-4}{4\pi^2}.
\end{aligned}
\tag{47}
\]
Using the certified first-mode bounds
\[
\lambda_1<5.852,\quad
\ell_1<14.2331,\quad
r_1>20.9567,\quad
\lambda_1>5.8515,
\]
gives
\[
\boxed{\log M_R<0.148342,\qquad
M_R<1.15991,\qquad
M_L>1.22398.}
\tag{48}
\]
Thus
\[
\boxed{\widehat G(-\lambda_1)<0.}
\tag{49}
\]

Combining (45)--(49), with the exponential-moment dominated-convergence condition supplied by the same spectral gap, yields
\[
(\kappa*G)(t)\sim
A_1\widehat G(-\lambda_1)e^{-\lambda_1t}<0,
\]
and therefore
\[
\boxed{\Delta(t)>0\quad\text{for all sufficiently large }t.}
\tag{50}
\]
At short times \(G(t)>0\) and \(\kappa>0\), so \(\kappa*G>0\) and \(\Delta(t)<0\). Hence the physical cumulative-capture difference has at least one sign change, with its initial and final signs now established analytically.

A 100-mode numerical evaluation gives
\[
M_L=1.22399035,\quad M_R^{(100)}=1.06840042,\quad
\widehat G(-\lambda_1)\approx-0.02658960,
\]
\[
A_1^{(100)}\approx6.31067573,\qquad
-P A_1^{(100)}\widehat G(-\lambda_1)
\approx+0.08389916P.
\]
These numerical values illustrate the rigorous sign result; the proof of (48) uses the analytic eigenvalue lower bound and certified first-mode intervals, not the truncated product.

This determines the late-time sign, but does not alone exclude additional intermediate crossings. The remaining task is a one-turning variation theorem for the specific convolution \(\kappa*G\), using the one-sign-change structure of \(G\), the dominant-pole sign, and the special spectral form of \(\kappa\).

## 18. Probabilistic factorization of the common delay and a one-crossing ratio criterion

The common-delay transform admits an exact factor-by-factor probability representation:
\[
\widehat K(p)=\frac1p\prod_{n\ge1}
\frac{1+p/\mu_n}{1+p/\lambda_n}
=\frac1p\prod_{n\ge1}
\left[
\frac{\lambda_n}{\mu_n}
+\left(1-\frac{\lambda_n}{\mu_n}\right)
\frac{\lambda_n}{p+\lambda_n}
\right].
\tag{51}
\]
Let \(B_n\) be independent Bernoulli variables with
\[
\mathbb P(B_n=0)=\frac{\lambda_n}{\mu_n},\qquad
\mathbb P(B_n=1)=1-\frac{\lambda_n}{\mu_n},
\]
and let \(E_n\sim\operatorname{Exp}(\lambda_n)\), independently. Then the common delay has the distributional representation
\[
\boxed{T_K\overset d=\sum_{n\ge1}B_nE_n.}
\tag{52}
\]
For the benchmark, \(\lambda_n/\mu_n\to(\mathcal L_R/\mathcal L)^2=0.37345679\ldots<1\), while \(\lambda_n\asymp n^2\). Hence
\[
\sum_n\mathbb E[B_nE_n]
=\sum_n\frac{1-\lambda_n/\mu_n}{\lambda_n}<\infty.
\]
The series converges almost surely, and \(\prod_n\lambda_n/\mu_n=0\), so the common delay has no atom at zero. This gives a direct probabilistic construction of the common kernel, independent of partial fractions.

### A one-crossing criterion adapted to a fixed input

Suppose \(G\) has one sign change at \(c\):
\[
G(s)\ge0\quad(0<s<c),\qquad G(s)\le0\quad(s>c).
\]
For \(t>c\), split
\[
(\kappa*G)(t)=A(t)-B(t),
\]
where
\[
A(t)=\int_0^c\kappa(t-s)G(s)\,ds,\qquad
B(t)=\int_c^t\kappa(t-s)|G(s)|\,ds.
\]
Thus the physical one-crossing question is equivalent to controlling
\[
R(t)=\frac{A(t)}{B(t)}.
\]
If \(R\) is strictly decreasing on \((c,\infty)\), then \(\kappa*G\) has at most one zero there. Together with positivity for \(t\le c\) and the negative late-time sign established in Section 17, this gives exactly one crossing.

Writing \(\ell_\kappa=(\log\kappa)'\), the logarithmic derivatives of \(A\) and \(B\) are weighted averages of \(\ell_\kappa(t-s)\), with the additional moving-boundary contribution in \(B'\). This identifies the needed inequality precisely: the older positive part of \(G\) must lose relative weight against its newer negative part as \(t\) increases. Global log-concavity of \(\kappa\) is a sufficient condition, but the finite-mode diagnostic in Section 16 shows why that global condition is not available as a direct proof route.

A useful refinement is to use the Bernoulli-exponential factorization (52) to split
\[
\kappa=\kappa_1*\kappa_{\ge2},
\]
where \(\kappa_1\) is the density-plus-atom law of \(B_1E_1\). One can then study the one-crossing ratio after the first exponential smoothing and use the remaining independent factors sequentially. A factorwise variation theorem for this special input class would avoid requiring the full common density to be PF2.

## 19. Single-factor crossing criterion and obstruction to unrestricted preservation

For one spectral factor, write
\[
q=\frac{\lambda}{\mu}\in(0,1),\qquad
T f(t)=qf(t)+(1-q)y(t),\qquad
y(t)=\lambda\int_0^t e^{-\lambda(t-s)}f(s)\,ds.
\]
Then \(y'=\lambda(f-y)\).

Assume \(f(t)>0\) for \(t<c\), \(f(t)=-u(t)<0\) for \(t>c\), with \(u>0\) on \((c,\infty)\). For \(t>c\) while \(y(t)>0\), define
\[
R(t)=\frac{y(t)}{u(t)},\qquad r_u(t)=-\frac{u'(t)}{u(t)}.
\]
A direct calculation gives
\[
R'=-\lambda(1+R)+Rr_u.
\]
The output vanishes precisely when
\[
R=R_*:=\frac{q}{1-q}=\frac{\lambda}{\mu-\lambda}.
\]
At any such zero,
\[
\boxed{
R'=\frac{\lambda}{\mu-\lambda}\,[r_u(t)-\mu].
}
\tag{53}
\]

**Lemma 5 (single-factor one-crossing criterion).** If
\[
r_u(t)<\mu
\]
at every \(t>c\) for which \(R(t)=R_*\), then \(Tf\) has at most one sign change on \((c,\infty)\), from positive to negative. Indeed, every intersection of \(R\) with \(R_*\) is transversal and downward; a second intersection would require an upward crossing. Once \(y\le0\), both terms in \(Tf=-qu+(1-q)y\) are negative. Since \(Tf>0\) before \(c\), the whole output has at most one sign change.

A convenient stronger sufficient condition is \(r_u(t)<\mu\) for all \(t>c\). This criterion is adapted to the actual residual-CDF input: for the \(n\)-th common-delay factor, \(\mu=\mu_n\), \(\lambda=\lambda_n\), and \(u=-G\) after its unique crossing.

### Unrestricted one-crossing preservation is false

The condition on the logarithmic decay rate cannot be dropped. Take \(\lambda=1\), \(q=1/2\), and let \(f\) be positive on \([0,1)\), followed by a sequence of narrow, deep negative pulses separated by shallow negative intervals. Then \(f\) has exactly one sign change, but
\[
Tf=\tfrac12 f+\tfrac12\int_0^t e^{-(t-s)}f(s)\,ds
\]
can alternate in sign repeatedly: a deep pulse makes the direct term negative while the exponential memory remains positive; after the pulse, the direct term becomes shallow while the memory remains positive; a later pulse repeats the effect. For example, use \(f=1\) on \([0,1)\), \(f=-100\) on each of \([1,1.001)\) and \([2,2.001)\), and \(f=-0.01\) elsewhere after \(t=1\). At \(t=0.5\), \(1.0005\), \(1.5\), \(2.0005\), and \(2.5\), the signs of \(Tf\) are respectively
\[
(+,-,+,-,+).
\]
The piecewise-constant example can be smoothed near its jump points without changing these strict signs. Thus a general positive Bernoulli--exponential factor does not preserve one-crossing inputs.

### Consequence for the Robin problem

The infinite Bernoulli--exponential representation remains useful, but a factor-by-factor proof requires verifying the rate condition (53) for the evolving input after every preceding factor. It is not enough to know that the original \(G\) has one sign change. The logarithmic-decay-rate bound and the factorwise induction are established in the companion `research/common-kernel-density-shape/INFINITE_SPECTRAL_FACTOR_INDUCTION_2026-12-09.md`. This closes the infinite-product one-crossing argument for the benchmark; general input classes remain a separate extension.

## References

- Karlin, S. (1968). *Total Positivity, Vol. I*. Stanford University Press.
- Simon, T. (2014). Total positivity of a Cauchy kernel. *Journal of Approximation Theory* **184**, 238--253. DOI: [10.1016/j.jat.2014.05.014](https://doi.org/10.1016/j.jat.2014.05.014).
- Nahmias, S. and Proschan, F. (1979). Sign changes in linear combinations of derivatives and convolutions of Pólya frequency functions. *International Journal of Mathematics and Mathematical Sciences* **2**(1), 91--101. DOI: [10.1155/S0161171279000090](https://doi.org/10.1155/S0161171279000090).
- Sato, K. (1999). *Lévy Processes and Infinitely Divisible Distributions*. Cambridge University Press. See the Lévy-measure characterization of self-decomposable laws (Theorem 15.10 and Corollary 15.11).
- Yamazato, M. (1978). Unimodality of infinitely divisible distribution functions of class L. *Annals of Probability* **6**, 523--531.
