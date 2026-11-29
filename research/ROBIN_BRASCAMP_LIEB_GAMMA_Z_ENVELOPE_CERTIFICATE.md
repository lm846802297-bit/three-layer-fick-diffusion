# Robin Brascamp--Lieb middle-time bridge: certified lower envelopes for \(\gamma_Z\)

<badge color="success">EXECUTED — INTERVAL CERTIFICATE PASSED</badge>

For the fixed static equal-resistance three-layer Robin benchmark
\[
w_1=\frac{25}{66},\quad D_1=25,\qquad
w_2=\frac4{33},\quad D_2=\frac14,\qquad
w_R=\frac12,\quad D_R=1,\qquad \kappa=4,
\]
define
\[
C_Z(v)=-(\log f_Z(v))'',\qquad
a_Z=\frac{d_Z^2}{2}=\frac2{121},
\]
and
\[
\gamma_Z(v)=\frac{v^3C_Z(v)}{a_Z}.
\]

The archived source was executed against its archived input. The native interval run passed all acceptance checks.

## 1. Certified result

\[
\boxed{\gamma_Z(v)>0.75,\quad 0<v\le0.0026,}
\]
\[
\boxed{\gamma_Z(v)>0.62,\quad 0<v\le0.00468,}
\]
\[
\boxed{\gamma_Z(v)>0.55,\quad 0<v\le0.0057356.}
\]

These are uniform outward-rounded interval bounds, not sampled minima. No monotonicity assumption on \(\gamma_Z\) is used.

## 2. Short-time analytic bound

The existing reflection certificate writes
\[
f_Z(v)=K_Ze^{cv}g_Z(v)H_0(v)(1+\varepsilon(v)),
\]
where
\[
g_Z(v)=\frac{d_Z}{2\sqrt{\pi}\,v^{3/2}}
e^{-d_Z^2/(4v)}.
\]
Consequently,
\[
C_Z(v)=\frac{d_Z^2}{2v^3}-\frac{3}{2v^2}
-(\log H_0(v))''-(\log(1+\varepsilon(v)))''.
\]
The existing reflection bounds are
\[
v^2|(\log H_0(v))''|<0.189082,
\]
\[
|(\log(1+\varepsilon(v)))''|<48410.72,
\qquad 0<v\le0.0015.
\]
Therefore
\[
\gamma_Z(v)\ge
1-\frac{3v}{d_Z^2}
-\frac{2(0.189082)v}{d_Z^2}
-\frac{2(48410.72)v^3}{d_Z^2}.
\]
The right-hand side is decreasing on this interval and at \(v=0.0015\) is
\[
0.83683094461\ldots>0.83.
\]
Hence
\[
\boxed{\gamma_Z(v)>0.83,\qquad 0<v\le0.0015.}
\]

## 3. Finite spectrum and analytic infinite tail

The residue representation is
\[
f_Z(v)=\sum_{j\ge2}A_je^{-\rho_jv}.
\]
The low-root enclosures \(L_1,R_1,c=\lambda_2\) were reused from the existing Q30 certificate. The right roots \(R_2,\ldots,R_{50}\) were re-enclosed, each in its strict monotone Prüfer phase cell
\[
(2j-1)\pi<k_{R_j}<2j\pi.
\]
The phase derivative
\[
\theta_R'(k)=\frac12+\frac4{k^2+16}>0
\]
establishes uniqueness in each cell.

The reused model-specific bounds are
\[
|A_j|\le Bj,\qquad B=265.424329828643,
\]
\[
\pi^2j^2\le\rho_j\le4\pi^2j^2.
\]
For \(m=0,\ldots,4\) and \(v\ge\tau>0\), the omitted tail obeys
\[
\left|\sum_{j\ge51}A_j(-\rho_j)^me^{-\rho_jv}\right|
\le B(4\pi^2)^m
\sum_{j\ge51}j^{2m+1}e^{-\pi^2j^2\tau}.
\]
The Gaussian series was summed through \(j=500\); the remaining terms were bounded by a geometric majorant using the consecutive-term ratio.

## 4. Taylor-box interval results

Each segment was covered by Taylor mean-value boxes. The finite residue terms and all derivative tails were evaluated with outward interval arithmetic. Every box verified \(f_Z(v)>0\) before evaluating
\[
\gamma_Z(v)=\frac{v^3}{a_Z}
\frac{f_Z'(v)^2-f_Z(v)f_Z''(v)}{f_Z(v)^2}.
\]

| Segment | Boxes | Certified lower bound | Accepted bound | Worst box |
|---|---:|---:|---:|---|
| \(G_1=[0.0015,0.0026]\) | 550 | 0.76453122795203076147 | \(>0.75\) | [0.002598, 0.0026] |
| \(G_2=[0.0026,0.00468]\) | 1040 | 0.62780550726628488232 | \(>0.62\) | [0.004678, 0.00468] |
| \(G_3=[0.00468,0.0057356]\) | 528 | 0.55827996692042732741 | \(>0.55\) | [0.00573360075757575758, 0.0057356] |

Total: 2,118 Taylor boxes. All passed.

## 5. Consequence for the harmonic-curvature comparison

For \(x=u/t\),
\[
\frac{\mathcal H_t(xt)}{A_X(t)}
=
\left\{
\alpha_X(t)\left[
\frac{x^3}{\alpha_X(xt)}
+\frac{49}{16}\frac{(1-x)^3}{\gamma_Z((1-x)t)}
\right]
\right\}^{-1}.
\]
For \(0.48\le x\le0.92\), the certified \(\gamma_Z\) envelopes cover the complete \(Z_c\)-argument range on the three time slabs:
\[
\gamma_Z((1-x)t)>
\begin{cases}
0.75,&0.0015\le t\le0.005,\\
0.62,&0.005\le t\le0.009,\\
0.55,&0.009\le t\le0.01103.
\end{cases}
\]
Thus the \(Z_c\) coefficient in the Brascamp--Lieb harmonic-curvature bound is now closed.

The \(X_c\) envelopes \(\alpha_X(t)\) and \(\alpha_X(xt)\), followed by the final strict harmonic-curvature comparison, remain open.

## 6. Reproducibility record

- Source: robin_gamma_interval_certificate.py
- Input: robin_gamma_interval_certificate_input.json
- Native output: robin_gamma_interval_certificate_output.txt
- Provenance: robin_gamma_interval_certificate_provenance.json

Source SHA-256: 6d3752f96060373d6c43af4e507e15e242647214b6d78d02c255f17587d807c2

Input SHA-256: 6dc8fa046f65af1d17a49f02aec800fb701241aceb466d918c06858069529f80

Native output SHA-256: 67a2404eaf1ae43169b85ecf425db16b4227cad78c5129a0a97f3943395fcb71

Runtime: Python 3.13.5, mpmath 1.3.0, NumPy 2.3.5, SciPy 1.17.0, Linux 6.18.57 x86_64, five visible CPU cores; no GPU. Wall time: 5.725190 seconds.

The full spectrum was not recomputed. The calculation reused \(L_1,R_1,c\), re-enclosed \(R_2,\ldots,R_{50}\), and retained the analytic infinite spectral tail.
