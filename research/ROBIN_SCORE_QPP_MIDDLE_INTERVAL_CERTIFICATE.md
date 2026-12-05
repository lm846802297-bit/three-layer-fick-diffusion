# Robin score third-cumulant interval certificate: middle-time closure

## 1. Certified result

For the fixed static equal-resistance three-layer Robin benchmark at \(\kappa=4\), the interval computation proves
\[
\boxed{
Q_3(t):=f_X'''(t)f_X(t)^2
-3f_X'(t)f_X''(t)f_X(t)+2f_X'(t)^3>278.82635598
}
\]
for every
\[
\boxed{0.0015\le t\le0.0231.}
\]
Since
\[
Q_3=f_X^3(\log f_X)'''
=f_X^3q_X'',
\]
this gives \(q_X''>0\) throughout the complete middle interval.

In the positive spectral-moment notation
\[
S_k(t)=\sum_{j\ge2}B_j\eta_j^ke^{-\eta_jt},
\]
the exact relation is
\[
Q_3=-\left(S_3S_0^2-3S_1S_2S_0+2S_1^3\right).
\]
Thus the target third-cumulant numerator is strictly negative on this interval.

## 2. Spectral certification

- 82 global characteristic roots were enclosed with 50-digit outward interval arithmetic and bracket half-width \(10^{-30}\).
- Interval Sturm--Pruefer node counts were exactly \(0,1,\ldots,81\), fixing the root indices.
- The 79 residues \(B_i\), \(i=2,\ldots,80\), were evaluated from the exact characteristic derivative.
- The infinite tail beginning at \(i=81\) was retained using
  \[
  |B_i|\le3\times10^7 i^2,\qquad
  14i^2\le\eta_i\le100\pi^2i^2.
  \]
  The resulting derivative tails through order 12 were included in the Taylor coefficients and the uniform remainder.

No truncated-spectrum sign inference was used.

## 3. Taylor-box certification

The target \(Q_3\) was expanded at a common centre on each time box:
\[
Q_3(t_c+h)=\sum_{n=0}^{8}a_nh^n+\mathcal R_9(h).
\]
The coefficients retain the correlations among \(f_X,f_X',f_X'',f_X'''\). A uniform bound on \(|Q_3^{(9)}|\) controls the remainder.

<badge color="success">PASS</badge>

| Check | Result |
|---|---:|
| Taylor degree | 8 |
| Interval boxes | 2,161 |
| Maximum box width | \(9.9954\times10^{-6}\) |
| Uniform \(|Q_3^{(9)}|\) bound | \(1.95232\times10^{54}\) |
| Maximum Taylor remainder | 10.46425 |
| Minimum certified lower bound for \(Q_3\) | 278.82636 |

The worst box is the first one,
\[
[0.0015,\ 0.00150999537251272559],
\]
where the outward enclosure is
\[
Q_3\in[278.82635598,\ 391.73093108].
\]

## 4. Reproducibility

Source: robin_score_qpp_middle_interval_certificate.py

Input manifest: robin_score_qpp_middle_interval_certificate_input.json

Native output: robin_score_qpp_middle_interval_certificate_output.txt

Provenance: robin_score_qpp_middle_interval_certificate_provenance.json

Source SHA-256:
3bec1adce9b8d1a5af1824000c542c174d022ec33efcd1ab5498259f8ae41596

Input SHA-256:
6e005ef311485c2b9445885afe2f89662604e4d869bac0abe4608c4053265556

Native-output SHA-256:
b21cc3da5dcf4b5d862a4e7673606486469b7459e824eceaf050fd5802aa6161

Runtime: Python 3.13.5, mpmath 1.3.0, NumPy 2.3.5, SciPy 1.17.0, Linux 6.18.57 x86_64, five visible CPU cores, no GPU. Wall time 33.40 seconds.

## 5. Combined short- and middle-time conclusion

The companion analytic transfer-matrix derivation proves
\[
q_X''(t)>2.65\times10^{10}>0,\qquad 0<t\le0.0015.
\]
Combining the two results gives
\[
\boxed{
q_X''(t)>0,\qquad 0<t\le0.0231.
}
\]
Equivalently,
\[
\boxed{
S_3S_0^2-3S_1S_2S_0+2S_1^3<0,
\qquad 0<t\le0.0231.
}
\]

The remaining score-shape task is now on the late side: establish that \(q_X'\) stays nonnegative after its first zero, and combine that with \(q_X<0\) there. The present certificate does not claim that late-time statement.


## 6. Notation correction

The native output previously printed `Q3 = f_X^3 (log f_X)''`. The correct identity is
\[
Q_3=f_X^3(\log f_X)'''=f_X^3q_X''.
\]
The interval target and all reported numerical bounds are unchanged; only the derivative-order label was corrected. The corrected native output is archived with the same result values.
