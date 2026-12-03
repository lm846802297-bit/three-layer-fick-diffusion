# Brascamp--Lieb strict gap extended through \(t_0=0.01103\)

## 1. Theorem

For the fixed static equal-resistance three-layer Robin benchmark with \(\kappa=4\), define
\[
A_X(u)=-h_X'(u),\qquad C_Z(s)=-(\log f_Z(s))'',
\]
and
\[
\mathcal H_t(u)=
\frac{A_X(u)C_Z(t-u)}{A_X(u)+C_Z(t-u)}.
\]
Let \(\pi_t\) be the conditional law with density
\[
p_t(u)=\frac{F_X(u)f_Z(t-u)}{F_T(t)},\qquad 0<u<t.
\]
The asymmetric one-dimensional Brascamp--Lieb inequality, together with the endpoint comparison certificate, yields
\[
\Delta(t):=h_X'(t)-h_T'(t)
\ge \mathbb E_{\pi_t}\mathcal H_t(U)-A_X(t).
\]

The present theorem extends the strict comparison to the full interval
\[
\boxed{
\Delta(t)>22.726634>0,\qquad 0<t\le t_0=0.01103.
}
\]

## 2. Reused certified bounds

The endpoint comparison certificate gives
\[
A_X(t)>1063,\qquad 0<t\le t_0,
\]
and
\[
-C_Z(s)<98,\qquad 0<s\le t_0.
\]
The global curvature theorem gives
\[
C_Z(s)>0\quad(0<s<z_*),\qquad
C_Z(s)<0\quad(s>z_*),
\]
with
\[
0.01102<z_*<0.01103.
\]

The existing optical-envelope and phase-mass certificates give, uniformly for \(0<t\le t_0\),
\[
\mathbb P_{\pi_t}\left(0.48\le \frac Ut\le0.92\right)>0.851,
\]
and
\[
\boxed{
\mathcal H_t(xt)>1.218\,A_X(t),
\qquad 0.48\le x\le0.92.
}
\]
The upper endpoint of the delayed optical argument on this central interval is
\[
(1-0.48)t_0=0.0057356<0.01102<z_*.
\]
Thus \(C_Z((1-x)t)>0\) throughout the central interval.

## 3. Localization of the negative harmonic-curvature contribution

For \(t\le z_*\), \(C_Z(t-u)\ge0\) on the entire convolution interval, so \(\mathcal H_t(u)\ge0\).

For \(z_*<t\le t_0\), the negative part is supported where
\[
t-u>z_*,\qquad
\frac ut<1-\frac{z_*}{t}
\le1-\frac{0.01102}{0.01103}
=\frac1{1103}
<0.001.
\]
This interval lies strictly to the left of the central region \(u/t\in[0.48,0.92]\).

On the negative-curvature strip, write \(c=-C_Z(t-u)\). Then \(0<c<98\) and \(A=A_X(u)>1063\). Since
\[
\mathcal H_t(u)=-\frac{Ac}{A-c},
\]
we obtain
\[
-\mathcal H_t(u)
<
\frac{1063\cdot98}{1063-98}
=\frac{104174}{965}
<108.
\]
Outside this strip, \(\mathcal H_t(u)\ge0\) whenever \(u/t\) lies outside the central interval.

## 4. The weighted expectation

Let \(p_c\) denote the conditional central mass. Combining the central lower bound with the global negative-part bound gives
\[
\begin{aligned}
\frac{\mathbb E_{\pi_t}\mathcal H_t(U)}{A_X(t)}
&>
1.218\,p_c-\frac{108(1-p_c)}{A_X(t)}\\
&>
1.218(0.851)-\frac{108(0.149)}{1063}\\
&=
1.0213797121354656632173095014\ldots\\
&>1.
\end{aligned}
\]
Consequently
\[
\boxed{
\Delta(t)>
\left(1.0213797121354656-1\right)A_X(t)
>22.726634>0.
}
\]
This proves the strict Brascamp--Lieb comparison on the complete interval \(0<t\le t_0\), including the thin region \(z_*<t\le t_0\).

## 5. Reproducibility and dependency boundary

The scalar checker uses exact rational arithmetic. It performs no root isolation, residue evaluation, spectral summation, or time scan. Its source, frozen input, native output, and SHA-256 fingerprints are stored alongside this report.

The proof reuses the archived interval outputs for:
- the endpoint comparison \(A_X(t_0)>1063\) and \(-C_Z(t_0)<98\);
- the \(\alpha_X\) envelopes;
- the \(\gamma_Z\) envelopes;
- the conditional central-mass lower bound;
- the monotone correction-factor ratio.

The \(\alpha_X\)-envelope and phase-mass source scripts are not present in the current research branch; their native outputs and provenance records are present, including the original source hashes. The gamma and monotone-score source scripts are present. This is an archival source-recovery item; the mathematical extension above is checked against the frozen certified outputs and does not rerun their spectral calculations.

## 6. Status

The Brascamp--Lieb inequality is now established for
\[
\boxed{0<t\le0.01103.}
\]
The later-time region \(t>0.01103\) remains for the first-spectral-edge/interpolation route and the final capture-rate unimodality theorem.