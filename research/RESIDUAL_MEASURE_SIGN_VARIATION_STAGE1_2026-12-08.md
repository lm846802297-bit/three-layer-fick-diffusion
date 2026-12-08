# Residual signed measure: spectral crossings, Lévy density, and transform-space oscillation

**Status:** first-stage theorem development, 2026-12-08  
**Scope:** one-dimensional regular natural-scale diffusion with two Robin capture boundaries  
**Connection:** spectral-minimum common-kernel factorization in COMMON_TP2_KERNEL_ASYMMETRIC_ROBIN_2026-12-08.md.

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

These are transform-space and Lévy-measure results. They do not yet establish an upper bound on the sign changes of the time-domain signed measure \(\sigma\).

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

The desired statement is a bound of the form
\[
S^-(P_R\rho_R-P_L\rho_L)\le m+1,
\]
or a sharp refinement under explicit spectral assumptions.

Theorem 1 proves the corresponding \(m\)-variation bound for the Lévy-density difference. Equation (15) proves the same bound for its tail \(q\). Equation (19) expresses the equal-branch residual signed law as the derivative of the smoothed tail. The passage from \(q\) to \(D(q*\bar\rho)\) is the remaining nontrivial step.

The finite-mode benchmark is consistent with the candidate \(m+1\) law-variation bound, but does not prove it. The next mathematical tasks are:

1. Determine whether the interpolation mixture \(\bar\rho=\int_0^1\rho_sds\) is PF2/TP2 under the spectral-minimum construction, or identify a weaker derivative variation-diminishing property sufficient for (19).
2. If the unrestricted \(m+1\) bound fails, construct a counterexample within valid Sturm--Liouville spectra and formulate the sharp replacement in terms of the tail \(q\), the interpolation mixture, or interval-overlap geometry.
3. Extend the result from equal branch probabilities to \(P_L\ne P_R\), where the additional term \((P_R-P_L)\rho_L\) in (18) must be controlled.
4. Obtain an all-mode certified sign pattern for the three-layer benchmark before using its two finite-mode density crossings as a theorem-level illustration.

The existing JStatPhys submission and the three-layer application manuscript remain unchanged.



The desired statement is a bound of the form
\[
S^-(P_R\rho_R-P_L\rho_L)\le m+1,
\]
or a sharp refinement under explicit spectral assumptions.

Theorem 1 proves the corresponding \(m\)-variation bound for the Lévy-density difference. The residual laws themselves are obtained by exponentiating the Lévy exponents:
\[
\widehat\rho_{L,R}(p)
=\exp\left[-\int_0^\infty(1-e^{-pt})\pi_{L,R}(t)\,dt\right].
\]
The passage from a signed difference of Lévy densities to a signed difference of their infinitely divisible laws is nonlinear. The variation-diminishing property of the Laplace transform does not reverse automatically, so this step requires an additional theorem.

The finite-mode benchmark is consistent with the candidate \(m+1\) law-variation bound, but does not prove it. The next mathematical tasks are:

1. Prove a variation-diminishing theorem for the map from an ordered signed Lévy-density difference to the difference of the corresponding subordinator laws, or identify sufficient PF/TP conditions for such a theorem.
2. If the unrestricted \(m+1\) bound fails, construct a counterexample within valid Sturm--Liouville spectra and formulate the sharp replacement in terms of the Lévy-density variation or interval-overlap geometry.
3. Extend the result from equal branch probabilities to \(P_L\ne P_R\), where the level \(P_L/P_R\) enters Theorem 2.
4. Obtain an all-mode certified sign pattern for the three-layer benchmark before using it as a theorem-level illustration.

The existing JStatPhys submission and the three-layer application manuscript remain unchanged.

## References

- Karlin, S. (1968). *Total Positivity, Vol. I*. Stanford University Press.
- Simon, T. (2014). Total positivity of a Cauchy kernel. *Journal of Approximation Theory* **184**, 238--253. DOI: [10.1016/j.jat.2014.05.014](https://doi.org/10.1016/j.jat.2014.05.014).
- Nahmias, S. and Proschan, F. (1979). Sign changes in linear combinations of derivatives and convolutions of Pólya frequency functions. *International Journal of Mathematics and Mathematical Sciences* **2**(1), 91--101. DOI: [10.1155/S0161171279000090](https://doi.org/10.1155/S0161171279000090).
