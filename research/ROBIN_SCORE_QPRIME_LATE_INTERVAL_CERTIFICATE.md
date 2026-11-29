# Robin score derivative: bridge and first-pair dominance

## 1. Certified statement

For the fixed static equal-resistance three-layer Robin benchmark at \(\kappa=4\), define
\[
Q_2(t)=f_X(t)f_X''(t)-f_X'(t)^2=f_X(t)^2q_X'(t).
\]
This certificate proves
\[
\boxed{Q_2(t)>35.3464919960,\qquad 0.0231\le t\le0.025,}
\]
and
\[
\boxed{Q_2(t)>0,\qquad t\ge0.025.}
\]
Therefore
\[
\boxed{q_X'(t)>0,\qquad t\ge0.0231.}
\]

It also gives the interval enclosure
\[
q_X(0.0231)\in
[-45.66486751306323,\,-45.66486751306322],
\]
so the score is strictly negative at the start of this late-time region.

## 2. Exact bridge certificate

The Taylor-box target is
\[
Q_2(t)=f_Xf_X''-(f_X')^2.
\]
The calculation used:
- 102 global characteristic roots, each enclosed by a \(10^{-30}\)-half-width interval;
- interval Sturm--Pruefer node counts exactly \(0,\ldots,101\);
- 99 exact residues \(B_i\), \(i=2,\ldots,100\);
- an analytic infinite tail beginning at \(i=101\), with
  \[
  |B_i|\le3\times10^7i^2,\qquad
  2.4i^2\le\eta_i\le100\pi^2i^2.
  \]

A degree-8 common-centre Taylor model covers 1,900 boxes of width \(10^{-6}\). The ninth derivative is bounded uniformly by
\[
|Q_2^{(9)}|<2.4226647311\times10^{29},
\]
and the maximum Taylor remainder is
\[
1.303948152\times10^{-33}.
\]
Every box passes strict positivity. The minimum lower endpoint occurs in the first box \([0.0231,0.023101]\).

## 3. Late-time first-pair dominance

The exact pair expansion is
\[
Q_2(t)=
\sum_{i<j}B_iB_j(\eta_j-\eta_i)^2
e^{-(\eta_i+\eta_j)t}.
\]
The first pair \((2,3)\) has a positive coefficient. At \(t_0=0.025\), its contribution is bounded below by
\[
L_{23}(t_0)>308623.05344666.
\]
The sum of absolute values of all other pairs among the 99 finite residues is bounded above by
\[
U_{\rm finite}(t_0)<248072.63024955.
\]

For the omitted indices \(i\ge101\), define
\[
T_k(t_0)=\sum_{i\ge101}|B_i|\eta_i^k e^{-\eta_it_0}.
\]
Using the analytic residue and rate bounds, the double-sum estimate
\[
U_{\rm tail}(t_0)
\le2\bigl[T_2S_0+T_0S_2\bigr]
\]
gives
\[
U_{\rm tail}(t_0)<1.884\times10^{-239},
\]
where \(S_k\) denotes the full absolute \(k\)-th spectral moment at \(t_0\).

Thus the relative competition satisfies
\[
\boxed{
E_2(0.025)
=\frac{U_{\rm finite}+U_{\rm tail}}{L_{23}}
<0.803804600723<1.
}
\]
Every competing pair has a strictly larger exponential rate than \(\eta_2+\eta_3\). Hence \(E_2(t)\) is strictly decreasing for \(t\ge0.025\), and the positive first pair dominates the entire remaining spectrum throughout that half-line.

## 4. Score-shape consequence

The separate short- and middle-time certificates establish
\[
q_X''(t)>0,\qquad 0<t\le0.0231.
\]
Together with the present result, this gives:
- \(q_X'\) is strictly positive for \(t\ge0.0231\);
- \(q_X(0.0231)<0\);
- \(q_X(t)\to-\eta_2<0\) as \(t\to\infty\).

The short-time asymptotic gives \(q_X'(t)<0\) near zero. The middle-time certificate proves \(q_X''>0\) on \([0.0015,0.0231]\). The companion transfer-matrix derivation proposes \(q_X''>0\) on \((0,0.0015]\), but its third-derivative reflected-tail bounds have not yet been checked by a separate outward-rounded checker. Accordingly, the implication that \(q_X'\) has exactly one zero on the full interval \((0,0.0231)\) remains conditional on completing that short-time verification.

Once the short-time derivative bounds are independently checked, the score-convexity lemma gives
\[
\boxed{h_X''(t)\ge0\quad(t>0)}
\]
for the fixed benchmark. The present note therefore closes the middle/late score intervals; it does not mark the entire score-shape route as fully certified. The original renewal comparison also requires the separate Brascamp--Lieb harmonic-curvature inequality beyond its certified time range.

## 5. Reproducibility

Source: robin_score_qprime_late_interval_certificate.py

Input: robin_score_qprime_late_interval_certificate_input.json

Native output: robin_score_qprime_late_interval_certificate_output.txt

Provenance: robin_score_qprime_late_interval_certificate_provenance.json

Source Git blob SHA-1:
b84fa00012e9bf3860a812d2d96f579acd015e80

Input SHA-256:
8e4b3a2a05743e96556d098b123f4496d3cbbad2f665566c42091505036361f5

Native-output SHA-256:
d278e4b936a136e50ede2b9eaaa49b055890dfc1561a1d66df2df5904d27411d

Runtime: Python 3.13.5, mpmath 1.3.0, NumPy 2.3.5, SciPy 1.17.0, Linux 6.18.57 x86_64, five visible CPU cores, no GPU. Wall time 26.50 seconds.
