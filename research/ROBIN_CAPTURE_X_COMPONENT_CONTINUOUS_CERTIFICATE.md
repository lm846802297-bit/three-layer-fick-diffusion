# Continuous X-component curvature certificate

## 1. Target

For the X endpoint, define
\[
\phi_X(t)=(\log(h_X(t)+\beta))''.
\]
The target interval is
\[
\frac{49}{30976}\le t\le\frac1{256}.
\]
With \(\beta_X=49/1936\) and \(u_X=d_X/(2\sqrt t)\), \(d_X=7/22\), this is equivalent to
\[
\frac{28}{11}\le u_X\le4.
\]

## 2. Exact derivative identity

Let \(J_0,\ldots,J_4\) be the common-normalized CDF contour moments and \(m_k=J_k/J_0\). Define
\[
\kappa_2=m_2-m_1^2,\quad
\kappa_3=m_3-3m_1m_2+2m_1^3,
\]
\[
\kappa_4=m_4-4m_1m_3-3m_2^2+12m_1^2m_2-6m_1^4.
\]
Put
\[
a=m_1+\frac12,\quad b=\kappa_2+2u_X^2-\frac12,
\]
\[
c=\kappa_3-6u_X^2+1,\quad d_4=\kappa_4+24u_X^2-3.
\]
Then
\[
z=-\frac{t}{2\beta_X}+\frac{\lambda_Xt^2}{\beta_X}+\frac{ta}{\beta_X},
\]
\[
z'=-\frac1{2\beta_X}+\frac{2\lambda_Xt}{\beta_X}+\frac{2a+b}{\beta_X},
\]
\[
z''=\frac{2\lambda_X}{\beta_X}+\frac{2a+4b+c}{\beta_Xt},
\qquad
z'''=\frac{6b+6c+d_4}{\beta_Xt^2}.
\]
Since \(\phi_X=z''/(1+z)-(z'/(1+z))^2\),
\[
\boxed{
\frac{d\phi_X}{du_X}
=-\frac{2\beta_X}{u_X^3}
\left[
\frac{z'''}{1+z}
-\frac{3z'z''}{(1+z)^2}
+\frac{2(z')^3}{(1+z)^3}
\right].
}
\]

## 3. Continuous cover

The interval [28/11,4] was partitioned into 1,455 equal rational boxes:
\[
I_i=[u_i,u_{i+1}],\qquad u_{i+1}-u_i=\frac{16}{16005}.
\]
For each box, the midpoint \(u_{i,c}\) was evaluated with 60-digit outward interval arithmetic. The fourth cumulant gives an interval enclosure of \(\phi_X'\) on the full box. The acceptance lower bound is
\[
L_i=\underline{\phi_X(u_{i,c})}
-\overline{\sup_{u\in I_i}|\phi_X'(u)|}\frac{|I_i|}{2}.
\]
All 1,455 boxes satisfy \(L_i>0\).

The global minimum is
\[
\boxed{\min_i L_i=612.563169792068403969878009\ldots>612.56316.}
\]
It occurs in box 1030:
\[
u_X\in\left[\frac{11444}{3201},\frac{57236}{16005}\right].
\]
The maximum derivative absolute-value bound over all boxes is
\[
\sup_i\overline{\sup_{I_i}|\phi_X'|}<57134.697910.
\]

Consequently,
\[
\boxed{\phi_X(u_X)>612.56316\quad(28/11\le u_X\le4),}
\]
or equivalently,
\[
\boxed{R_X(t)<-612.56316\quad(49/30976\le t\le1/256).}
\]

## 4. Numerical provenance and reproducibility

- Environment: ChatGPT Linux container, Linux 6.18.64 x86_64, glibc 2.41.
- Python 3.13.5; mpmath 1.3.0; mpmath.iv at 60 decimal digits.
- Five CPU worker processes; GPU unused.
- CDF contour: 257 Gaussian nodes, step 1/32, cutoff 8.
- Outward raw-moment radius: \(1.3\times10^{-10}\), from the archived fourth-moment CDF quadrature certificate; the entire X cover satisfies \(u_X\le4\).
- Spectral roots and residues were reused, not recomputed.
- The 1,455 boxes were executed in checkpointed chunks. Accumulated worker wall time: 228.613 s.
- Per-box lower bounds and derivative upper bounds are preserved in the companion CSV certificate. Lower bounds are rounded downward to \(10^{-12}\), derivative upper bounds upward to \(10^{-6}\).

## 5. Scope

This certificate supplies the quantitative X-component margin used in the optical bridge and remaining-interval proofs. The combined full-domain theorem \(\mathcal R(t)<0\) on \(0<t<t_\star\) is now closed; see ROBIN_CAPTURE_RATE_CURVATURE_FINAL_REDUCTION.md and ROBIN_REMAINING_INTERVAL_CONTINUOUS_CERTIFICATE.md.
