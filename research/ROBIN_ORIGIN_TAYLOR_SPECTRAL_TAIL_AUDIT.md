# Spectral-tail audit for the origin Taylor certificate

## 1. Target arguments

The proposed origin interval is
\[
0\le s\le r_0=10^{-4},
\]
with root enclosures
\[
a\in(0.0144,0.0145),\qquad z_*\in(0.01102,0.01103).
\]
Uniformly over these root brackets and the full \(s\)-interval, all arguments satisfy
\[
z_*\pm s\ge 0.01102-0.0001=0.01092,
\]
\[
a\pm s\ge 0.0144-0.0001=0.0143.
\]
These conservative lower endpoints can be used directly in the Gaussian tail majorants. They do not require replacing the moving roots by point approximations.

## 2. Z spectral tail through the moments required by \(C_Z'''\)

The existing right-half Robin certificate provides, for \(j\ge51\),
\[
|A_j|\le 265.424329828643\,j,\qquad
\pi^2j^2\le\rho_j\le4\pi^2j^2.
\]
For \(0\le k\le5\) and \(s\ge0.01092\),
\[
\left|\sum_{j\ge51}A_j\rho_j^k e^{-\rho_js}\right|
\le
265.424329828643(4\pi^2)^k
\sum_{j\ge51}j^{2k+1}e^{-\pi^2(0.01092)j^2}.
\]
The ratio of successive majorant terms is
\[
q_{j,k}=\left(1+\frac1j\right)^{2k+1}
e^{-\pi^2(0.01092)(2j+1)}.
\]
It decreases with \(j\), and at \(j=51\) it is below \(1.87\times10^{-5}\). Thus the complete tail is bounded by the first term divided by \(1-q_{51,k}\).

The resulting conservative decimal orders are:

| moment | tail upper bound |
|---|---:|
| \(S_0\) | \(10^{-117}\) |
| \(S_1\) | \(10^{-112}\) |
| \(S_2\) | \(10^{-107}\) |
| \(S_3\) | \(10^{-102}\) |
| \(S_4\) | \(10^{-97}\) |
| \(S_5\) | \(10^{-92}\) |

These are analytic tail bounds using the previously certified residue and rate inequalities. The finite part \(A_2,\ldots,A_{50}\) must still be evaluated with their outward-rounded root/residue intervals on each argument box.

## 3. X density tail through the derivatives required by \(h_X''''\)

The existing late-time Robin certificate provides, for \(i\ge101\),
\[
|B_i|\le3\times10^7i^2,\qquad
2.4i^2\le\eta_i\le100\pi^2i^2.
\]
For \(0\le k\le6\) and \(t\ge0.0143\),
\[
\left|\sum_{i\ge101}B_i(-\eta_i)^ke^{-\eta_it}\right|
\le
3\times10^7(100\pi^2)^k
\sum_{i\ge101}i^{2k+2}e^{-2.4(0.0143)i^2}.
\]
The successive-term ratio is
\[
q_{i,k}=\left(1+\frac1i\right)^{2k+2}
e^{-2.4(0.0143)(2i+1)}.
\]
It decreases with \(i\); at \(i=101\) it is below \(1.09\times10^{-3}\). Hence the first term divided by \(1-q_{101,k}\) bounds the entire tail.

The resulting conservative decimal orders are:

| derivative | tail upper bound |
|---|---:|
| \(f_X\) | \(10^{-140}\) |
| \(f_X'\) | \(10^{-133}\) |
| \(f_X''\) | \(10^{-126}\) |
| \(f_X'''\) | \(10^{-119}\) |
| \(f_X''''\) | \(10^{-112}\) |
| \(f_X^{(5)}\) | \(10^{-105}\) |
| \(f_X^{(6)}\) | \(10^{-98}\) |

The origin \(B\)-box method only needs through \(f_X''''\). The higher derivatives are needed only if a Taylor remainder for \(B\) is used.

## 4. What this audit closes

The infinite spectral tails are now quantitatively negligible at the origin interval scale, conditional on the existing certified growth bounds. In particular, the required \(Z\) moments \(S_0,\ldots,S_5\) and \(X\) density derivatives through order four have explicit Gaussian tail majorants with the bounds above.

This removes the high-frequency tail as a likely obstacle to the origin certificate.

## 5. What remains open

The following steps are still required before claiming a full-model interval certificate:

1. Propagate the certified intervals for the first 50 \(Z\) roots/residues and first 100 \(X\) roots/residues into \(S_0,\ldots,S_5\) and \(f_X,\ldots,f_X''''\) on the moving argument boxes.
2. Refine \(z_*\) and \(a\) by interval Newton (or retain their certified brackets with interval subdivision) and propagate those root uncertainties.
3. Evaluate the rational expressions for \(C_Z'''\) and \(h_X''''\) with outward rounding.
4. Produce a positive lower bound for \(B(s)\) on the chosen interval, or a Taylor lower bound with the certified tail errors added.

The bounds in §§2–3 are tail estimates only; they are not substitutes for the finite-root interval propagation. The finite-mode interval Taylor output from the previous stage remains conditional on point roots and residues.


## 6. Executed tail-bound audit

The Gaussian majorants in §§2–3 were evaluated directly using the conservative root-bracket endpoints \(z_*^-=0.01102\), \(a^-=0.0144\), and \(r_0=10^{-4}\). The argument lower bounds are \(0.01092\) for \(Z\) and \(0.0143\) for \(X\).

The largest required omitted tails are
\[
\boxed{
\sup |S_5^{\rm tail}|<10^{-92.5548},\qquad
\sup |(f_X^{(6)})^{\rm tail}|<10^{-98.5418}.
}
\]
For the direct \(B\)-box formula, only \(S_0,\ldots,S_5\) and \(f_X,\ldots,f_X''''\) are needed, so the relevant omitted tails are even smaller.

The first-term ratios are below \(1.87\times10^{-5}\) for the \(Z\) moments and below \(1.09\times10^{-3}\) for the \(X\) derivatives. The Gaussian majorant terms decrease thereafter, so the geometric comparison is valid over the entire omitted tail.

This closes the *analytic size estimate* for the omitted modes, conditional on the previously certified residue/rate envelopes. It does not yet propagate the finite root/residue interval uncertainty through the rational expressions for \(C_Z'''\) and \(h_X''''\). The finite-mode Taylor lower bounds therefore remain conditional until that finite interval propagation and root refinement are executed.

The run source, exact input, native output and provenance are archived as:
- robin_origin_tail_bounds.py
- robin_origin_tail_bounds_input.json
- robin_origin_tail_bounds_output.txt
- robin_origin_tail_bounds_provenance.json
