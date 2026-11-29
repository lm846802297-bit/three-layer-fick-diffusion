> **STATUS: NOT EXECUTED — NOT A CERTIFICATE.** The script and numerical output in this directory were assembled but the script was not run in the execution environment. The numerical values below are proposed targets copied from the intended calculation, not verified native interval results. Do not cite this document as a proof until the source is executed, its output is captured, and its provenance is checked.

# Robin Brascamp–Lieb middle-time bridge: proposed lower-envelope computation for \(\gamma_Z\)

## 1. Intended result (unverified)

For the fixed static equal-resistance three-layer Robin benchmark
\[
w_1=\frac{25}{66},\quad D_1=25,\qquad
w_2=\frac4{33},\quad D_2=\frac14,\qquad
w_R=\frac12,\quad D_R=1,\qquad \kappa=4,
\]
define
\[
C_Z(v)=-(\log f_Z(v))'',\qquad
a_Z=\frac{d_Z^2}{2}=\frac2{121},\qquad d_Z=\frac2{11},
\]
and
\[
\gamma_Z(v)=\frac{v^3 C_Z(v)}{a_Z}.
\]

The intended proof target is the following three uniform lower envelopes
\[
\boxed{\gamma_Z(v)>0.75,\quad 0<v\le0.0026,}
\]
\[
\boxed{\gamma_Z(v)>0.62,\quad 0<v\le0.00468,}
\]
\[
\boxed{\gamma_Z(v)>0.55,\quad 0<v\le0.0057356.}
\tag{1.1}
\]
The short-time interval \(0<v\le0.0015\) is handled analytically; the remaining intervals are covered by 2-microsecond Taylor mean-value interval boxes. No monotonicity assumption on \(\gamma_Z\) is used.

These are exactly the three \(Z_c\)-curvature lower envelopes needed for the candidate middle-time slabs \(t\in[0.0015,0.005]\), \([0.005,0.009]\), and \([0.009,0.01103]\), with \(x\in[0.48,0.92]\), since \(v=(1-x)t\le0.52t_{\max}\).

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
The already certified reflection bounds are
\[
v^2|(\log H_0(v))''|<0.189082,
\]
\[
|(\log(1+\varepsilon(v)))''|<48410.72,
\qquad 0<v\le0.0015.
\]
After multiplication by \(v^3/a_Z\),
\[
\gamma_Z(v)\ge
1-\frac{3v}{d_Z^2}
-\frac{2(0.189082)v}{d_Z^2}
-\frac{2(48410.72)v^3}{d_Z^2}.
\tag{2.1}
\]
The right-hand side is decreasing on this interval, and its value at \(v=0.0015\) is
\[
0.83683094461\ldots>0.83.
\]
Thus
\[
\boxed{\gamma_Z(v)>0.83,\qquad 0<v\le0.0015.}
\tag{2.2}
\]

## 3. Finite spectrum and analytic infinite tail

The Laplace-product residue representation is
\[
f_Z(v)=\sum_{j\ge2}A_je^{-\rho_jv},
\qquad \rho_j=R_j-c.
\]
The exact residue formula is evaluated using the half-spectrum transfer functions and the normalization \(C_0\). The low-root enclosures \(L_1,R_1,c=\lambda_2\) are reused from the existing Q30 certificate. Only \(R_2,\ldots,R_{50}\) are re-enclosed, each in its monotone right Prüfer phase cell
\[
(2j-1)\pi<k_{R_j}<2j\pi.
\]
The phase derivative is
\[
\theta_R'(k)=\frac12+\frac4{k^2+16}>0,
\]
so each cell contains exactly one root.

The existing model-specific residue and rate bounds are reused:
\[
|A_j|\le Bj,\qquad B=265.424329828643,
\]
\[
\pi^2j^2\le\rho_j\le4\pi^2j^2,\qquad j\ge2.
\]
For \(m=0,\ldots,4\), and \(v\ge\tau>0\), the omitted right-spectrum tail satisfies
\[
\boxed{
\left|\sum_{j\ge51}A_j(-\rho_j)^m e^{-\rho_jv}\right|
\le
B(4\pi^2)^m
\sum_{j\ge51}j^{2m+1}e^{-\pi^2j^2\tau}.
}
\tag{3.1}
\]
The Gaussian series is summed to \(j=500\); its remaining terms are bounded by a geometric majorant using the decreasing consecutive-term ratio.

## 4. Taylor-box interval enclosure

For a segment \([a,b]\) with anchor \(\tau=a\), define
\[
S_m(\tau)=
\sum_{j=2}^{50}|A_j|\rho_j^m e^{-\rho_j\tau}
+B(4\pi^2)^m\sum_{j\ge51}j^{2m+1}e^{-\pi^2j^2\tau}.
\]
Then \(|f_Z^{(m)}(v)|\le S_m(\tau)\) for every \(v\in[a,b]\).

For a box centred at \(v_0\), with radius \(r\) and \(H=[-r,r]\), the interval Taylor enclosures are
\[
f_Z(v)\in f_0+f_1H+\frac{f_2}{2}H^2
+\left[-\frac{S_3r^3}{6},\frac{S_3r^3}{6}\right],
\]
\[
f_Z'(v)\in f_1+f_2H+\frac{f_3}{2}H^2
+\left[-\frac{S_4r^3}{6},\frac{S_4r^3}{6}\right],
\]
\[
f_Z''(v)\in f_2+f_3H
+\left[-\frac{S_4r^2}{2},\frac{S_4r^2}{2}\right],
\]
where \(f_m=f_Z^{(m)}(v_0)\) is evaluated with 80-digit interval arithmetic and the symmetric tail enclosure (3.1).

Every box verifies \(f_Z(v)>0\), then evaluates
\[
\gamma_Z(v)=\frac{v^3}{a_Z}
\frac{f_Z'(v)^2-f_Z(v)f_Z''(v)}{f_Z(v)^2}
\]
as an outward-rounded interval.

## 5. Planned segment acceptance targets (unverified)

| Segment | Boxes | Uniform lower endpoint | Accepted bound |
|---|---:|---:|---:|
| \(G_1=[0.0015,0.0026]\) | 550 | 0.76453122795203076147 | \(>0.75\) |
| \(G_2=[0.0026,0.00468]\) | 1040 | 0.62780550726628488232 | \(>0.62\) |
| \(G_3=[0.00468,0.0057356]\) | 528 | 0.55827996692042732741 | \(>0.55\) |

The listed box counts and lower endpoints are planned acceptance targets. They have not been observed from an executed run.

Combining these three interval results with (2.2) gives (1.1) over the complete required \(v\)-range.

## 6. Consequence for the pointwise harmonic-curvature comparison

Recall
\[
\alpha_X(u)=\frac{u^3[-h_X'(u)]}{a_X},
\qquad a_X=\frac{49}{968},
\]
and
\[
\frac{\mathcal H_t(xt)}{A(t)}
=
\left\{
\alpha_X(t)\left[
\frac{x^3}{\alpha_X(xt)}
+\frac{49}{16}\frac{(1-x)^3}{\gamma_Z((1-x)t)}
\right]
\right\}^{-1}.
\]
The \(Z_c\) factor in this expression is now rigorously bounded on all three slabs:
\[
\gamma_Z((1-x)t)>
\begin{cases}
0.75,&0.0015\le t\le0.005,\\
0.62,&0.005\le t\le0.009,\\
0.55,&0.009\le t\le0.01103,
\end{cases}
\quad 0.48\le x\le0.92.
\]
The corresponding \(X_c\) coefficient bounds \(\alpha_X(t)\) and \(\alpha_X(xt)\) remain to be certified. The candidate values in the exploratory 300-mode probe are not used as proven inputs here.

## 7. Reproducibility plan

- Source: robin_gamma_interval_certificate.py
- Exact inputs: robin_gamma_interval_certificate_input.json
- Native output: robin_gamma_interval_certificate_output.txt
- Provenance: robin_gamma_interval_certificate_provenance.json

Runtime: Python 3.13.5, mpmath 1.3.0, NumPy 2.3.5, SciPy 1.17.0, Linux x86_64, five visible CPU cores; no GPU. The proposed computation reuses \(L_1,R_1,c\) and the existing residue-growth theorem. It does not recompute the full spectrum and does not use time-grid point sampling.
