# Infinite spectral-factor induction for the one-crossing Robin theorem

**Date:** 2026-12-09  
**Status:** analytic induction completed for the fixed three-layer Robin benchmark; the common-kernel limit is controlled by weak convergence and the previously established endpoint signs.

## 1. Result

Let
\[
G(t)=F_L(t)-F_R(t)
\]
be the residual CDF difference in the spectral-minimum common-kernel factorization. Let
\[
\mu_n=\min\{\ell_n,r_n\},\qquad
a_n=\frac{\lambda_n}{\mu_n},
\]
and define
\[
T_nf(t)=a_nf(t)+(1-a_n)\lambda_n
\int_0^t e^{-\lambda_n(t-s)}f(s)\,ds.
\]
For the three-layer benchmark, the first-factor interval certificate gives
\[
S^-(T_1G)=1,\qquad
\rho_1(t):=-\frac{d}{dt}\log[-T_1G(t)]
<77.219839605580<\mu_2.
\tag{1}
\]

The central induction proves that every finite product has exactly one positive-to-negative crossing:
\[
\boxed{S^-(T_NT_{N-1}\cdots T_1G)=1
\quad\text{for every }N\ge1.}
\tag{2}
\]
Taking the infinite-spectrum limit then gives
\[
\boxed{S^-(\kappa*G)\le1.}
\tag{3}
\]
The established endpoint signs,
\[
(\kappa*G)(t)>0\quad\text{for sufficiently small }t>0,
\qquad
(\kappa*G)(t)<0\quad\text{for sufficiently large }t,
\]
upgrade (3) to exactly one sign change. Since the physical cumulative-capture difference is \(\Delta=-P(\kappa*G)\), it has exactly one negative-to-positive reversal.

## 2. Spectral min--max inequality

The full Robin--Robin operator has form domain \(H^1(0,L)\). Restricting to functions that vanish at the source point gives the direct sum of the left Robin--Dirichlet and right Dirichlet--Robin operators. Its form domain is a subspace of the full form domain.

Let \(\zeta_n\) be the nth eigenvalue of this direct-sum operator. The min--max principle gives
\[
\lambda_n\le\zeta_n.
\]
The direct-sum spectrum is the union of \(\{\ell_j\}\) and \(\{r_j\}\). The side whose nth eigenvalue is \(\mu_n=\min(\ell_n,r_n)\) contributes at least n eigenvalues not exceeding \(\mu_n\), so
\[
\zeta_n\le\mu_n.
\]
Consequently
\[
\boxed{\lambda_n\le\mu_n.}
\tag{4}
\]
Because both conditional spectra are strictly increasing, their pointwise minimum is strictly increasing:
\[
\boxed{\lambda_n\le\mu_n<\mu_{n+1}.}
\tag{5}
\]
This is the only spectral ordering needed in the induction. It does not require a global ordering between \(\ell_n\) and \(r_n\).

## 3. One-factor ODE and decay-rate propagation

The operator \(T_n\) is convolution with the probability measure
\[
\nu_n=\frac{\lambda_n}{\mu_n}\delta_0+
\left(1-\frac{\lambda_n}{\mu_n}\right)
\lambda_ne^{-\lambda_nt}\mathbf1_{t>0}\,dt.
\]
Its Laplace transform is
\[
\widehat\nu_n(p)=\frac{1+p/\mu_n}{1+p/\lambda_n}.
\]
Direct differentiation gives
\[
\boxed{
f_n'(t)+\lambda_nf_n(t)
=\lambda_nf_{n-1}(t)+a_nf_{n-1}'(t).
}
\tag{6}
\]

Suppose \(f_{n-1}\) has exactly one positive-to-negative crossing at \(c_{n-1}\), and
\[
\rho_{n-1}(t):=-\frac{d}{dt}\log[-f_{n-1}(t)]<\mu_n,
\qquad t>c_{n-1}.
\tag{7}
\]
Before \(c_{n-1}\), both \(f_{n-1}\) and its exponential-memory average are positive, so \(f_n>0\). At any zero \(t_*\) of \(f_n\), necessarily \(t_*>c_{n-1}\), and (6) gives
\[
\boxed{
f_n'(t_*)=
\lambda_nf_{n-1}(t_*)
\left(1-\frac{\rho_{n-1}(t_*)}{\mu_n}\right)<0.
}
\tag{8}
\]
Thus every zero is a strict downward crossing.

The negative tail is also preserved. The first factor has
\[
f_1(t)\sim-C_1e^{-\lambda_1t},\qquad C_1>0.
\tag{9}
\]
If
\[
f_{n-1}(t)\sim-C_{n-1}e^{-\lambda_1t},\qquad C_{n-1}>0,
\]
then, since \(\lambda_n>\lambda_1\) for \(n\ge2\),
\[
\lambda_n\int_0^t e^{-\lambda_n(t-s)}f_{n-1}(s)\,ds
\sim
-\frac{\lambda_nC_{n-1}}{\lambda_n-\lambda_1}
e^{-\lambda_1t}.
\]
It follows that
\[
f_n(t)\sim-C_ne^{-\lambda_1t},
\]
where
\[
C_n=C_{n-1}\left[
a_n+(1-a_n)\frac{\lambda_n}{\lambda_n-\lambda_1}
\right]>0.
\tag{10}
\]
Hence \(f_n\) is negative for sufficiently large t. Since it is positive before \(c_{n-1}\) and every zero is a strict downward crossing, it has exactly one crossing.

It remains to propagate the decay-rate hypothesis. For \(t>c_n\), put
\[
u=-f_{n-1}>0,\qquad v=-f_n>0.
\]
Using (6) and \(f_{n-1}'=\rho_{n-1}u\),
\[
f_n'=\lambda_nv-
\lambda_n\left(1-\frac{\rho_{n-1}}{\mu_n}\right)u.
\]
Therefore
\[
\boxed{
\rho_n(t):=-\frac{d}{dt}\log[-f_n(t)]
=\lambda_n-
\lambda_n\left(1-\frac{\rho_{n-1}(t)}{\mu_n}\right)
\frac{u(t)}{v(t)}
<\lambda_n\le\mu_n<\mu_{n+1}.
}
\tag{11}
\]
Thus (7) implies the corresponding condition for the next factor.

The base case is (1), established by the outward-interval calculation in
\`second-factor-T2/decay_bound_results.json\`. Induction proves (2) for every finite N.

## 4. Infinite-spectrum limit

The factor measure \(\nu_n\) has the Bernoulli--exponential representation
\[
X_n=B_nE_n,\qquad
\Pr(B_n=1)=1-\frac{\lambda_n}{\mu_n},
\qquad E_n\sim\operatorname{Exp}(\lambda_n).
\]
Let
\[
T_N=\sum_{n=1}^N B_nE_n.
\]
Since
\[
\sum_{n\ge1}\mathbb E[B_nE_n]
=\sum_{n\ge1}\frac{1-\lambda_n/\mu_n}{\lambda_n}
\le\sum_{n\ge1}\frac1{\lambda_n}<\infty,
\]
the nondecreasing sequence \(T_N\) converges almost surely to a finite random variable \(T_\infty\).

For the benchmark,
\[
\frac{\lambda_n}{\mu_n}\longrightarrow\frac{121}{324}<1.
\]
Hence
\[
\Pr(T_\infty=0)=\prod_{n\ge1}\frac{\lambda_n}{\mu_n}=0.
\]
In fact \(T_\infty\) is atomless: almost surely at least one Bernoulli variable is active, and conditional on the first active index, its exponential waiting time has a continuous distribution independent of the remaining sum.

Extend G causally by \(\widetilde G(x)=G(x)\) for \(x\ge0\) and zero for \(x<0\). Then
\[
f_N(t)=T_N^{\rm op}G(t)
=\mathbb E[\widetilde G(t-T_N)].
\]
For every fixed \(t>0\), the only discontinuity of the integrand occurs when \(T_\infty=t\), an event of probability zero. Since G is bounded, dominated convergence yields
\[
f_N(t)\longrightarrow
f_\infty(t):=\mathbb E[\widetilde G(t-T_\infty)]
=(\kappa*G)(t).
\tag{12}
\]

If \(f_\infty\) had two sign changes, there would be three fixed times with alternating strict signs. Pointwise convergence would force the same three signs for all sufficiently large finite N, contradicting (2). Thus
\[
S^-(f_\infty)\le1.
\]
The already established short-time and dominant-pole signs give \(f_\infty>0\) initially and \(f_\infty<0\) finally. Therefore it has exactly one sign change.

## 5. Physical conclusion

Combining the finite-factor induction, the atomless infinite-delay limit, and the established endpoint signs proves
\[
\boxed{
S^-(\kappa*G)=1,\qquad
S^-(\Delta)=1.
}
\]
The physical cumulative-capture difference has exactly one reversal, from negative to positive.

This gives a new proof route for the benchmark: one certified first-factor decay-rate estimate controls the entire infinite spectral product. No TP3 property of the common density and no factorwise derivative-shape assumption for the higher modes are required.

## 6. Reproducibility references

- First-factor CDF and moment certificates: \`first-factor-T1/cdf-sign-certificate-100-mode/\` and \`first-factor-T1/interval_bounds_results.json\`.
- Second-factor global decay-rate certificate: \`second-factor-T2/decay_bound_input.json\`, \`verify_T2_decay_bound.py\`, and \`decay_bound_results.json\`.
- The min--max construction and common-kernel representation: \`COMMON_TP2_KERNEL_ASYMMETRIC_ROBIN_2026-12-08.md\`.
- The physical short-time and dominant-pole endpoint signs: \`RESIDUAL_MEASURE_SIGN_VARIATION_STAGE1_2026-12-08.md\`, Section 17.
