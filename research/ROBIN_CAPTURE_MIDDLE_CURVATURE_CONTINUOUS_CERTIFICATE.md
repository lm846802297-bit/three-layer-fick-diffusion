# Continuous middle-interval curvature certificate

## Result

The lower-middle interval is continuously certified:
\[
\boxed{\mathcal R(t)<-224.71533334<0,
\qquad \frac1{256}\le t\le0.0675.}
\]

The calculation actually covers a slightly larger interval, ending at
\[
t_{\max}=\frac{1}{16(3849/4000)^2}
=\frac{1000000}{14814801}
=0.0675000629438087\ldots>0.0675.
\]

## Common saddle parameter

Use
\[
u_T=\frac1{4\sqrt t},\qquad
u_X=\frac7{11}u_T,\qquad t=\frac1{16u_T^2}.
\]
The computed parameter interval is
\[
\frac{3849}{4000}\le u_T\le4.
\]
Throughout it, both moment engines satisfy their certified domain \(u\le4\).

## Mean-value certificate

For each rational box \(I=[a,b]\), with midpoint \(m\), the code evaluates an outward interval enclosure of \(\mathcal R(m)\) and of \(d\mathcal R/du_T\) on the full box. The derivative is obtained from the fourth cumulant \(\kappa_4\):
\[
\phi=\frac{z''}{1+z}-\left(\frac{z'}{1+z}\right)^2,
\]
\[
\frac{d\phi}{dt}=\frac{z'''}{1+z}
-\frac{3z'z''}{(1+z)^2}
+\frac{2(z')^3}{(1+z)^3},
\]
\[
\frac{d\mathcal R}{du_T}
=-\frac1{8u_T^3}\frac{d\mathcal R}{dt}.
\]
Each box is accepted only if
\[
\overline{\mathcal R(m)}
+\overline{\sup_I|\mathcal R_{u_T}|}\frac{b-a}{2}<0.
\]

## Continuous-cover results

| Quantity | Certified result |
|---|---:|
| Rational boxes | 838 |
| Accepted boxes | 838 |
| Failed boxes | 0 |
| Minimum negative margin | \(224.715333341533\ldots\) |
| Maximum interval upper bound | \(-224.715333341533\ldots\) |
| Maximum \(|d\mathcal R/du_T|\) bound | \(519930.265505\ldots\) |

The minimum margin occurs in box 751; the maximum interval upper bound occurs in box 380. All 838 box indices are present exactly once and in contiguous order.

## Numerical provenance

- ChatGPT Linux container; Python 3.13.5; mpmath 1.3.0.
- mpmath.iv at 60 decimal digits.
- Five CPU worker processes; GPU unused.
- CDF contour: 257 Gaussian nodes, step \(1/32\), cutoff 8.
- Raw-moment outward radius: \(1.3\times10^{-10}\), valid for \(u\le4\).
- Moment support: robin_threshold_cdf_moment_support.py, Git blob 24c936de001a0e07fce3a92c65ce8c94e405e7df.
- Driver SHA-256: a16f8a91c3b6d7cf1f9f58b8bb480c9ac7cb6ea18bab5ff115c3d596f132be90.
- Support SHA-256: b5f26dd2132023e50e83fd2466e8d2f148c1c8e35d8e0b1ea1c3b25164674441.
- Per-box lower and upper bounds are retained in the local CSV artifact; the aggregate and 52-chunk run manifest are archived in the repository JSON output.

## Scope

This closes [1/256,0.0675]. The separate threshold-neighborhood certificate closes [0.114,t_star). The remaining interval is
\[
\boxed{0.0675<t<0.114}.
\]
