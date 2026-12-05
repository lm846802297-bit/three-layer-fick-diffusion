# Robin reverse-hazard shape functionals: separate local and global targets

## 1. Exact differential hierarchy

Let
\[
h(t)=\frac{f_X(t)}{F_X(t)},\qquad A(t)=-h'(t)>0,\qquad
\Lambda(t)=-\frac{A'(t)}{A(t)}.
\]
Define the two curvature functionals
\[
\mathcal P(t)=4[A'(t)]^2-3A(t)A''(t),
\qquad
\mathfrak S(t)=3[A'(t)]^2-2A(t)A''(t).
\]
Since
\[
A'=-\Lambda A,\qquad A''=(\Lambda^2-\Lambda')A,
\]
we have the exact identities
\[
\boxed{\frac{\mathcal P}{A^2}=\Lambda^2+3\Lambda',\qquad
\frac{\mathfrak S}{A^2}=\Lambda^2+2\Lambda'.}
\tag{1.1}
\]
The second functional is the negative-Schwarzian functional:
\[
\mathfrak S>0
\iff S(h)<0
\iff \Lambda'>-\frac12\Lambda^2.
\]
It is the condition used by the unified spectral-edge lemma to imply both the one-crossing property of \(H_{\theta,t}\) and the unique negative-to-positive crossing of \(R_{u,\theta}''\).

For the Brascamp--Lieb envelope, set
\[
\alpha_X(t)=\frac{t^3A(t)}{a_X},\qquad a_X=\frac{49}{968}.
\]
Then
\[
\boxed{\frac{\alpha_X'(t)}{\alpha_X(t)}
=\frac3t-\Lambda(t).}
\tag{1.2}
\]
Thus the needed monotonicity of \(\alpha_X\) on a finite interval is exactly
\[
\Lambda(t)>\frac3t.
\]
It is a separate, local condition. It does not require the global stronger condition \(\mathcal P>0\).

Moreover,
\[
\mathcal P>0\Longrightarrow\mathfrak S>0.
\]
If the optical limit satisfies \(\Lambda(t)\sim3/t\), then \(\mathcal P>0\) also implies \(\Lambda>3/t\) by integrating
\[
(1/\Lambda)'=-\Lambda'/\Lambda^2<1/3.
\]
This makes \(\mathcal P>0\) a convenient sufficient condition, but the next section shows that it is too strong for the Robin benchmark.

## 2. The common stronger condition fails in the middle region

A 100-mode, 60-digit characteristic-root/residue probe was run for the fixed \(\kappa=4\) benchmark. At \(t=0.01\),
\[
\frac{\mathcal P}{A^2}=-470.871936263\ldots<0,
\qquad
\frac{\mathfrak S}{A^2}=31612.4879261\ldots>0,
\]
while
\[
t\Lambda=3.0948\ldots>3.
\]
Therefore the stronger cubic-root condition fails while both the negative-Schwarzian test and the required local \(\alpha_X\)-monotonicity test remain positive.

Selected values are:

| \(t\) | \(\mathcal P/A^2\) | \(\mathfrak S/A^2\) | \(\alpha_X(t)\) |
|---:|---:|---:|---:|
| 0.005 | 22236.68 | 140567.69 | 0.947122 |
| 0.010 | -470.87 | 31612.49 | 0.885474 |
| 0.01103 | -1690.06 | 24893.40 | 0.879 approximately |
| 0.020 | -1335.82 | 6478.74 | 0.863706 |
| 0.050 | 199.92 | 1254.70 | 0.931278 |

The 800-point logarithmic diagnostic on \([0.0015,1]\) found:
- \(\mathcal P/A^2\) sign changes in the brackets \([0.00967045,0.00974948]\) and \([0.0461353,0.0465123]\);
- no sign change of \(\mathfrak S/A^2\), whose sampled minimum was \(1248.67\);
- the sign of \(3-t\Lambda\), equivalently \(\alpha_X'\), changes near \(0.0170\) and \(0.0606\).

These are finite-mode exploratory diagnostics, not interval certificates. The 60-, 80- and 100-mode calculations agree to the displayed precision at \(t=0.01,0.02,0.05\). Direct differentiation of the finite residue sum with mpmath independently reproduces \(A,A',A''\) to relative errors below \(10^{-59}\) at the checked points.

The consequence is structural: do not use \(\mathcal P>0\) as a global acceptance condition. For route A, certify \(\Lambda>3/t\) only on the required finite envelope interval, or certify the \(\alpha_X\) envelopes directly. For route B, work with the weaker negative-Schwarzian condition \(\mathfrak S_\theta>0\).

## 3. Score-coordinate expression for the negative Schwarzian

Write
\[
q=(\log f_X)',\qquad r=h-q.
\]
Then
\[
A=hr,\qquad h'=-hr,\qquad
h''=h\left[q'+r(2h-q)\right].
\]
A direct expansion gives
\[
\boxed{
\frac{\mathfrak S}{h^2}
=3(q')^2+4hrq'+r^2q^2+2rq''.
}
\tag{3.1}
\]
Equivalently,
\[
\boxed{
\frac{\mathfrak S}{h^2}
=3\left(q'+\frac{2hr}{3}\right)^2
+r^2\left(q^2-\frac43h^2\right)+2rq''.
}
\tag{3.2}
\]
The square term must be retained. Dropping it imposes a stronger condition than the exact negative-Schwarzian test.

Equation (3.2) suggests a score-based proof split:
1. where \(q''\ge0\), control the possible negative part of \(r^2(q^2-\frac43h^2)\) with the retained square term and a quantitative lower bound on \(q''\);
2. where \(q'\ge0\) and \(q\le0\), use the positive score-gap terms, and eventually \(q^2\ge\frac43h^2\), to dominate the late-time negative part of \(q''\).

The exact model-specific inequalities needed for this split remain to be established. The endpoint asymptotics already give \(\mathfrak S>0\) near zero and at late times.

## 4. Consequences for route A

The score-convexity lemma remains useful. It reduces \(h_X''\ge0\) to the model-specific score shape
\[
q''>0\quad\text{while }q'<0,
\qquad
q\le0\quad\text{once }q'\ge0.
\]
The existing 100-mode map places the candidate \(q'\)-zero near \(0.0230993\), with the \(q''\)-zero later, near \(0.0314067\). This is the correct target for the score-shape interval proof.

The Brascamp--Lieb middle-time route requires \(\alpha_X\) only on the finite interval \(0<t\le z_*\) (currently \(z_*\simeq0.01103\)). The diagnostic has \(\alpha_X'<0\) there, although it ceases to be decreasing at later times. The acceptance test should therefore be the local inequality \(\Lambda>3/t\) on that interval, or direct Taylor-box enclosures for the \(\alpha_X\) upper and lower envelopes. The global condition \(\mathcal P>0\) is unnecessary.

The score-convexity result is not the final renewal inequality by itself. The exact comparison retains the conditional variance, and the remaining middle-time task is the strict harmonic-curvature estimate
\[
\mathbb E_{\pi_t}\left[
\frac{A_X(U_t)C_Z(t-U_t)}
{A_X(U_t)+C_Z(t-U_t)}
\right]>A_X(t),
\qquad C_Z=-(\log f_Z)''.
\]

## 5. Consequences for route B

The appropriate common shape condition for the spectral-edge route is
\[
\boxed{\mathfrak S_\theta(t)
=3[A_\theta'(t)]^2-2A_\theta(t)A_\theta''(t)>0,
\qquad 0\le\theta\le1.}
\]
Equivalently,
\[
\Lambda_\theta'>-\frac12\Lambda_\theta^2.
\]
This is exactly the negative-Schwarzian condition in the existing unified lemma. It implies the one-crossing property of \(H_{\theta,t}\) and the unique-zero property of \(R_{u,\theta}''\).

The new \(\mathcal P\)-condition is strictly stronger and is not needed. The remaining proof is the all-\(\theta\) sign of \(\mathfrak S_\theta\), or the weaker first-edge score-gap inequality
\[
(\rho_2+h_\theta)\psi_\theta'
+2A_\theta h_\theta(\rho_2+\ell_\theta)>0.
\]
The optical interval still requires the independent short-time Brascamp--Lieb argument.

## 6. Literature and spectral factorization boundary

Reusable results:
- Jedidi and Simon (2015), *Diffusion Hitting Times and the Bell-Shape*, prove bell-shape for conditional hitting-time densities of generalized diffusions under the infinite-support condition on the speed measure. [arXiv:1503.08549](https://arxiv.org/abs/1503.08549).
- Kwaśnicki (2020), *A New Class of Bell-Shaped Functions*, develops the extended generalized gamma-convolution class. [DOI 10.1090/tran/7825](https://doi.org/10.1090/tran/7825).
- Kwaśnicki and Simon (2022), *Characterisation of the Class of Bell-Shaped Functions*, prove the canonical convolution factorization of bell-shaped functions into a Pólya-frequency factor and an AM-CM factor. [DOI 10.1007/s00209-022-02997-7](https://doi.org/10.1007/s00209-022-02997-7).

This factorization is a promising input for the score-shape problem, but none of these results directly states \(h_X''\ge0\) or \(\mathfrak S_\theta>0\).

For the Robin spectral product, the positive-kernel representation
\[
-\log\widehat f_X(s)
=\int_0^\infty\frac{s\,m_X(u)}{u(s+u)}\,du
\]
gives a completely monotone Lévy density. A GGC/Thorin classification additionally requires the associated counting function \(m_X\) to be nondecreasing. In the current benchmark, the first shifted rates are
\[
\eta_2\simeq37.42745,\qquad
\rho_2\simeq87.70855,\qquad
\eta_3\simeq118.20573,
\]
so \(m_X\) drops on \((\rho_2,\eta_3)\). The product is not treated as a GGC, and no GGC closure theorem is used.

## 7. Fixed next targets

1. **Route A:** certify the score shape of \(q_X\), then certify \(\Lambda_X>3/t\) or the direct \(\alpha_X\) envelopes on \(0<t\le z_*\), and close the Brascamp--Lieb harmonic-curvature margin.
2. **Route B:** prove \(\mathfrak S_\theta>0\) for the full interpolation family, or prove the weaker first-edge score-gap inequality. Retain the existing short-time aggregate proof.
3. **Shared algebra:** keep \(\Lambda\) as the common coordinate, but do not impose \(\mathcal P>0\) globally.

No interval certificate or all-\(\theta\) sign theorem is claimed by this exploratory computation.
