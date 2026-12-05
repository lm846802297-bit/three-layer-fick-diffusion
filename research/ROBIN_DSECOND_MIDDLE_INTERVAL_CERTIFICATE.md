# Interval certificate for the first middle segment of \(\mathcal D''\)

## 1. Target

The origin segment has already been accepted:
\[
\mathcal D''(r)>0,\qquad 0<r\le10^{-4}.
\]
The next segment is certified directly from
\[
\mathcal D''(r)=C_Z''(z_*-r)-C_Z''(z_*+r)
-h_X'''(a+r)+h_X'''(a-r).
\]

## 2. Spectral and root enclosures

The interval run reuses the same full characteristic-root/residue framework as the origin certificate:
- \(X\): 102 global characteristic roots, each isolated with wave-number half-width \(10^{-35}\); all Sturm node counts are verified. The first 100 density residues and rates are interval-valued.
- \(Z\): 150 right-half roots, each isolated with half-width \(10^{-30}\) in its Prüfer phase cell. The corresponding 149 density residues and rates are interval-valued; the certified \(L_1,R_1,\lambda_2\) brackets are reused.
- The derived roots \(a,z_*\) are contracted by two interval mean-value steps using the full interval residuals and the previously certified derivative lower bounds.
- The omitted density tails are included through the Gaussian residue/rate envelopes, with the first omitted \(Z\) mode at 151 and the \(X\) tail beginning at 101.

Arithmetic: mpmath 70 decimal digits and mpmath.iv 50 interval digits.

## 3. Taylor-box enclosure

For a box \(J=[r_c-d,r_c+d]\), expand the four terms in \(\mathcal D''\) to first order about their interval centers:
\[
C_Z''(z_*-r_c),\quad C_Z''(z_*+r_c),\quad
h_X'''(a+r_c),\quad h_X'''(a-r_c).
\]
The linear terms use \(C_Z'''\) and \(h_X''''\). The remainders are bounded by
\[
\frac{d^2}{2}\sup|C_Z''''|
\quad\text{and}\quad
\frac{d^2}{2}\sup|h_X'''''|,
\]
respectively, on the full argument boxes. The formulas for \(C_Z''''\) and \(h_X'''''\) are evaluated from the normalized spectral moments and density/CDF ratios, with the root/residue intervals and Gaussian tails retained.

The segment
\[
[10^{-4},10^{-3}]
\]
is covered by 45 contiguous boxes of width \(2\times10^{-5}\). Every interval lower endpoint is strictly positive.

## 4. Certified result

The smallest box lower bound is attained on the first box:
\[
J_0=[10^{-4},1.2\times10^{-4}],
\]
with
\[
\boxed{
\inf_{r\in J_0}\mathcal D''(r)
\ge1.9910951496308092763\times10^6.
}
\]
The lower bounds increase across the 45 boxes; the final box has lower bound
\[
1.57467357888505348\times10^8.
\]
Therefore
\[
\boxed{
\mathcal D''(r)>0,\qquad 10^{-4}\le r\le10^{-3}.
}
\tag{4.1}
\]

Combining this with the accepted origin segment gives
\[
\boxed{
\mathcal D''(r)>0,\qquad 0<r\le10^{-3}.
}
\tag{4.2}
\]

## 5. Acceptance and remaining interval

The interval \([0,10^{-3}]\) is now closed. The next compact-middle target is
\[
10^{-3}\le r\le0.9z_*.
\]
The exploratory 475-point scan supports positivity there, but it is not an interval certificate. The remaining optical layer \(r>0.9z_*\) is reserved for the differentiated reflection-path estimate. No global strict-convexity or unique sign-bias reversal theorem is claimed yet.

## 6. Reproducibility artifacts

- robin_Dsecond_middle_edge_certificate.py
- robin_Dsecond_middle_edge_input.json
- robin_Dsecond_middle_edge_output.txt
- robin_Dsecond_middle_edge_provenance.json

Runtime: 13.86 s on Linux x86_64, Python 3.13.5, mpmath 1.3.0, NumPy 2.3.5, SciPy 1.17.0; five CPUs visible, no GPU used.


## 7. Extension to the next middle segment

The same full characteristic-root/residue interval framework was reused, with the same 102 \(X\)-roots and 150 \(Z\) right-half roots. The Taylor-box width was increased to \(2\times10^{-4}\), giving 25 contiguous boxes on
\[
[10^{-3},6\times10^{-3}].
\]
Every box has a strictly positive lower bound. The smallest is on the first box:
\[
[10^{-3},1.2\times10^{-3}],\qquad
\boxed{\inf\mathcal D''\ge1.6619487794224615\times10^7.}
\]
The final box \([5.8\times10^{-3},6.0\times10^{-3}]\) has lower bound
\[
2.3180013831535733\times10^{10}.
\]
Thus
\[
\boxed{
\mathcal D''(r)>0,\qquad
10^{-3}\le r\le6\times10^{-3}.
}
\tag{7.1}
\]

Combining §§4 and 7 closes the continuous interval
\[
\boxed{
\mathcal D''(r)>0,\qquad
0<r\le6\times10^{-3}.
}
\tag{7.2}
\]

The second run's source, input, native output and provenance are:
- robin_Dsecond_middle_edge_certificate.py (updated to the 0.001--0.006 run)
- robin_Dsecond_1e3_to_6e3_input.json
- robin_Dsecond_1e3_to_6e3_output.txt
- robin_Dsecond_1e3_to_6e3_provenance.json

The first run's exact source is preserved separately as robin_Dsecond_1e4_to_1e3_certificate.py.


## 8. Extension through \(r=0.0094\)

A third interval run extends the same Taylor-box method over
\[
[0.006,0.0094].
\]
The partition consists of 64 boxes of width \(4.921875\times10^{-5}\) on \([0.006,0.00915]\), followed by 13 boxes of width \(1.9230769\times10^{-5}\) on \([0.00915,0.0094]\). All 77 boxes have strictly positive lower bounds.

The minimum is on the first box:
\[
[0.006,0.00604921875],\qquad
\boxed{\inf\mathcal D''\ge3.2477597646936061762\times10^{10}.}
\]
The minimum lower bound on the final 13-box segment is
\[
7.4067158924344077824\times10^{12}.
\]
Hence
\[
\boxed{
\mathcal D''(r)>0,\qquad 0.006\le r\le0.0094.
}
\tag{8.1}
\]
Combining §§4, 7 and 8 gives the certified compact interval
\[
\boxed{
\mathcal D''(r)>0,\qquad 0<r\le0.0094.
}
\tag{8.2}
\]

The next bridge is short: the reflection certificate is available for time arguments \(s\le0.0015\). Since the lower certified root bound is \(z_*>0.0110231424\), this reflection interval begins at
\[
r\ge z_*-0.0015>0.0095231424.
\]
Thus only the small gap \([0.0094,0.0095232]\) needs another compact Taylor-box cover before the optical-endpoint estimate can be applied.


## 9. Compact-middle interval now reaches the reflection threshold

A fourth interval run bridges the remaining gap to the short-time reflection regime:
\[
[0.0094,\ z_*^- -0.0015]
=[0.0094,\ 0.00952314243079731249215\ldots].
\]
The interval is covered by 13 contiguous Taylor boxes. Every lower bound is positive; the minimum is
\[
\boxed{
\inf\mathcal D''\ge1.5073823989274155149\times10^{13}.
}
\]
Therefore the compact-middle certificate is now
\[
\boxed{
\mathcal D''(r)>0,\qquad
0<r\le z_*^- -0.0015.
}
\tag{9.1}
\]
Since \(z_*\ge z_*^-\), the remaining interval satisfies
\[
0<z_*-r\le0.0015.
\]
It lies entirely inside the time range of the existing short-time reflection decomposition. Thus only the differentiated reflection-path estimate through the derivative order needed for \(C_Z''\) remains to close the optical endpoint.

Artifacts:
- robin_Dsecond_94e3_to_reflection_certificate.py
- robin_Dsecond_94e3_to_reflection_input.json
- robin_Dsecond_94e3_to_reflection_output.txt
- robin_Dsecond_94e3_to_reflection_provenance.json
