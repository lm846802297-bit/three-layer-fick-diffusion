# Brascamp–Lieb middle-time bridge: dimensionless curvature monotonicity

## 1. Exact reduction

For the fixed static equal-resistance three-layer Robin benchmark with \(\kappa=4\), define
\[
A(t)=-h_X'(t),\qquad C(t)=-(\log f_Z(t))'',
\]
and
\[
a_X=\frac{49}{968},\qquad a_Z=\frac2{121},
\]
\[
\alpha_X(t)=\frac{t^3A(t)}{a_X},\qquad
\gamma_Z(t)=\frac{t^3C(t)}{a_Z}.
\]

Differentiating gives
\[
\alpha_X'(t)=\frac{t^2}{a_X}(3A+tA'),\qquad
\gamma_Z'(t)=\frac{t^2}{a_Z}(3C+tC').
\]
Using \(F_X'=f_X\) and \(h_X=f_X/F_X\), the signs reduce to the polynomial spectral functionals
\[
\boxed{
\begin{aligned}
P_X(t)={}&3f_X^2F_X-3f_X'F_X^2\\
&+t(3f_Xf_X'F_X-2f_X^3-f_X''F_X^2),
\end{aligned}}
\tag{1.1}
\]
and
\[
\boxed{
\begin{aligned}
P_Z(t)={}&3f_Z(f_Z')^2-3f_Z^2f_Z''\\
&+t(3f_Zf_Z'f_Z''-f_Z^2f_Z'''-2(f_Z')^3).
\end{aligned}}
\tag{1.2}
\]
The exact identities are
\[
\boxed{\alpha_X'(t)=\frac{t^2P_X(t)}{a_XF_X(t)^3}},
\qquad
\boxed{\gamma_Z'(t)=\frac{t^2P_Z(t)}{a_Zf_Z(t)^3}}.
\tag{1.3}
\]
Thus the two desired monotonicity statements follow from \(P_X<0\) and \(P_Z<0\). This removes the quotient structure from the derivative-sign tests.

## 2. Pointwise harmonic-curvature formula

For \(x=u/t\),
\[
\frac{\mathcal H_t(xt)}{A(t)}
=
\left\{
\alpha_X(t)\left[
\frac{x^3}{\alpha_X(xt)}
+\frac{49}{16}\frac{(1-x)^3}{\gamma_Z((1-x)t)}
\right]
\right\}^{-1}.
\tag{2.1}
\]
For fixed positive envelope constants, the denominator in (2.1) is convex in \(x\), since its second derivative is
\[
6\alpha_X(t)\left[
\frac{x}{\alpha_X(xt)_{\rm lower}}
+\frac{49}{16}\frac{1-x}{\gamma_Z((1-x)t)_{\rm lower}}
\right]>0
\]
when the three factors have been replaced by their certified constant bounds. Hence its maximum on \([0.48,0.92]\) is attained at an endpoint.

## 3. Fixed envelope targets

The existing 300-mode probe identifies the following conservative targets. They are recorded as certification targets, not as interval-certified conclusions.

| Time slab | \(\alpha_X(t)\) upper | \(\alpha_X(xt)\) lower | \(\gamma_Z((1-x)t)\) lower |
|---|---:|---:|---:|
| \(I_1=[0.0015,0.005]\) | 1.00 | 0.94 | 0.75 |
| \(I_2=[0.005,0.009]\) | 0.96 | 0.895 | 0.62 |
| \(I_3=[0.009,0.01103]\) | 0.91 | 0.878 | 0.55 |

If these envelopes are certified, (2.1) gives the following endpoint minima:

| Slab | Lower bound for \(\mathcal H_t(xt)/A(t)\) |
|---|---:|
| \(I_1\) | \(>1.2041\) |
| \(I_2\) | \(>1.1937\) |
| \(I_3\) | \(>1.2090\) |

In particular, all three exceed the fixed target \(1.19\). The narrowest margin occurs in \(I_2\).

## 4. Endpoint reduction through monotonicity

If the signs
\[
P_X(t)<0\quad(0.0015\le t\le0.01103),
\]
\[
P_Z(t)<0\quad(0.0015\le t\le0.52\times0.01103)
\]
are certified, then \(\alpha_X\) and \(\gamma_Z\) are decreasing on their respective intervals. Each slab's three envelopes then reduce to endpoint evaluations:

- \(\alpha_X(t)\) upper: evaluate at the slab's lower \(t\)-endpoint;
- \(\alpha_X(xt)\) lower: evaluate at \(u_{\max}=0.92t_{\max}\);
- \(\gamma_Z((1-x)t)\) lower: evaluate at \(v_{\max}=0.52t_{\max}\).

For \(Z_c\), the short-time reflection certificate and the new Taylor-box certificate now give the rigorous lower envelopes recorded in ROBIN_BRASCAMP_LIEB_GAMMA_Z_ENVELOPE_CERTIFICATE.md. For \(X_c\), the corresponding short-time \(\alpha_X\) bound on the full interval needed by \(u=xt\) still requires a separately recorded interval certificate; the earlier exploratory coefficient is not used as a theorem input.

## 5. Spectral Taylor-box implementation

The sign functionals (1.1)–(1.2) are finite polynomial combinations of the residue sums and their derivatives. On a box centred at \(t_0\), expand each spectral sum in a Taylor polynomial. The coefficient intervals include the finite residue enclosures and the analytic Gaussian spectral tail. Bound the next derivative by the Leibniz product rule and the already established residue-growth estimates.

For \(X_c\), reuse
\[
|B_i|\le3\times10^7i^2,\qquad
14i^2\le\eta_i\le100\pi^2i^2,\qquad i\ge81.
\]
For \(Z_c\), reuse
\[
|A_j|\le265.424329828643j,\qquad
\pi^2j^2\le\rho_j\le4\pi^2j^2,\qquad j\ge51.
\]
The first 82 full roots and first 50 right-half roots are sufficient for the finite part; no new full-spectrum calculation is required.

## 6. Acceptance conditions

The pointwise middle-time task closes when the following all pass:

1. Direct interval Taylor boxes certify the three \(\alpha_X(t)\) upper bounds and the three \(\alpha_X(xt)\) lower bounds in Section 3. Proving \(P_X<0\) is an optional way to reduce these to endpoint evaluations, not a required premise.
2. The \(\gamma_Z\) lower envelopes are already certified in ROBIN_BRASCAMP_LIEB_GAMMA_Z_ENVELOPE_CERTIFICATE.md; no \(P_Z<0\) monotonicity claim is needed.
3. The resulting convex endpoint comparison gives \(\mathcal H_t(xt)>1.19A(t)\) for all \(x\in[0.48,0.92]\) and \(t\in[0.0015,z_*]\).

The short-time theorem \(0<t\le10^{-4}\) remains independent. The interval \((10^{-4},0.0015)\) still requires a separate bridge for the full convolution inequality; this note addresses only the pointwise-curvature component of the middle-time Brascamp–Lieb route.

**Status:** the exact derivative identities (1.1)–(1.3) are established. The \(Z_c\) lower envelopes have now passed their native interval run; the \(X_c\) envelopes and the final harmonic-curvature margin remain open.


## 7. Executed status: the \(Z_c\) curvature envelopes are certified

The archived source robin_gamma_interval_certificate.py was executed with its archived input. It passed the short-time reflection estimate on \((0,0.0015]\) and all 2,118 Taylor mean-value interval boxes on the remaining three segments:
\[
\gamma_Z(v)>0.75\quad(0<v\le0.0026),\qquad
\gamma_Z(v)>0.62\quad(0<v\le0.00468),
\]
\[
\gamma_Z(v)>0.55\quad(0<v\le0.0057356).
\]
The native output, runtime, and SHA-256 hashes are recorded in robin_gamma_interval_certificate_provenance.json. This is a direct enclosure of \(\gamma_Z\); no monotonicity of \(\gamma_Z\) is assumed.

The only coefficient family still needed for the pointwise harmonic-curvature bound is \(\alpha_X\). The three \(Z_c\) lower envelopes in Section 3 are now established.
