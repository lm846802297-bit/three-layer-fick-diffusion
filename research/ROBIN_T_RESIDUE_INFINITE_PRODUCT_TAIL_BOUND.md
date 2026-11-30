# Infinite-product tail bound for the first T spectral residues

## 1. Product structure

The combined renewal variable \(T_c=X_c+Z_c\) has Laplace transform
\[
\widehat f_T(s)=\prod_{i\ge2}\frac{1+s/\sigma_i}{1+s/\eta_i},
\qquad 0<\eta_i<\rho_i<\sigma_i.
\]
At the pole \(s=-\eta_i\), its density residue is related to the \(X_c\) residue by
\[
B_{T,i}
=B_{X,i}\prod_{j\ge2}
\frac{1-\eta_i/\sigma_j}{1-\eta_i/\rho_j}.
\]
For a truncation at \(N\), write
\[
P_{i,N}=\prod_{j>N}
\frac{1-\eta_i/\sigma_j}{1-\eta_i/\rho_j},
\qquad
B_{T,i}=B_{T,i}^{(N)}P_{i,N}.
\]
Because \(\rho_j<\sigma_j\) and \(\eta_i<\rho_j\) for \(j>N\), every omitted factor is greater than one.

## 2. An explicit analytic bound

For \(\eta<\rho<\sigma\),
\[
\begin{aligned}
\log\frac{1-\eta/\sigma}{1-\eta/\rho}
&=\int_\rho^\sigma\frac{\eta}{x(x-\eta)}\,dx\\
&\le-\log(1-\eta/\rho)\\
&\le\frac{\eta}{\rho-\eta}.
\end{aligned}
\tag{1}
\]

The right-half Robin characteristic equation is
\[
Y_R(k)=\cos(k/2)+\frac4k\sin(k/2).
\]
Its \(j\)-th positive root lies in the Prüfer cell
\[
(2j-1)\pi<k_{R,j}<2j\pi.
\]
Consequently,
\[
\rho_j=R_j-c>(2j-1)^2\pi^2-c.
\]
For \(j>N\), define
\[
a_{i,N}
=1-\frac{c+\eta_i}{(2N+1)^2\pi^2}>0.
\]
Then
\[
\rho_j-\eta_i
\ge a_{i,N}\pi^2(2j-1)^2.
\]
Since
\[
\sum_{j>N}\frac1{(2j-1)^2}
\le\int_N^\infty\frac{dx}{(2x-1)^2}
=\frac1{2(2N-1)},
\]
we obtain the explicit enclosure
\[
\boxed{
0<\log P_{i,N}
\le
\frac{\eta_i}
{2\pi^2(2N-1)a_{i,N}}.
}
\tag{2}
\]
Therefore
\[
\boxed{
1<P_{i,N}\le
\exp\!\left[
\frac{\eta_i}
{2\pi^2(2N-1)a_{i,N}}
\right].
}
\tag{3}
\]

This bound needs only a lower bound on the right-half roots. No upper bound on \(\sigma_j\) is required.

## 3. Numerical size for the first residues

Using the 800-mode exploratory values \(c\simeq15.801123064644834\) and \(N=800\), the resulting upper factors are:

| Pole index \(i\) | \(\eta_i\) | Upper bound on \(\log P_{i,800}\) | Upper bound on \(P_{i,800}\) |
|---:|---:|---:|---:|
| 2 | 37.42745 | 0.00118580 | 1.00118651 |
| 3 | 118.20573 | 0.00374509 | 1.00375212 |
| 4 | 204.20062 | 0.00646968 | 1.00649065 |
| 5 | 356.90234 | 0.01130779 | 1.01137196 |
| 6 | 555.56170 | 0.01760208 | 1.01775791 |
| 7 | 726.38279 | 0.02301442 | 1.02328130 |
| 8 | 990.71313 | 0.03138969 | 1.03188754 |
| 9 | 1297.13012 | 0.04109868 | 1.04195492 |
| 10 | 1523.52461 | 0.04827227 | 1.04945635 |
| 11 | 1771.60466 | 0.05613313 | 1.05773850 |

In particular, the omitted infinite product changes the first residue by at most about \(0.119\%\) under this bound. This is sufficiently sharp to make an interval enclosure of the leading T residues practical.

## 4. How this enters the first-edge certificate

For a fixed low mode \(i\), the finite product \(B_{T,i}^{(N)}\) can be enclosed using the already available interval root and residue machinery. Equation (3) then encloses the infinite-product correction without recomputing additional roots.

The remaining tasks are:

1. Replace the exploratory \(c,\eta_i\) values by outward intervals.
2. Verify the Prüfer root cells and lower bound \(\rho_j>(2j-1)^2\pi^2-c\) for all \(j>N\).
3. Propagate the resulting residue intervals through \(f_T,f_T',f_T''\) at the first-edge time box.
4. Bound the high-\(i\) density tail separately using its Gaussian spectral suppression.

The present result closes one specific uncertainty in the finite-product approximation: the infinite product multiplying each fixed low T residue has an explicit analytic upper bound. It does not yet certify the complete first-edge root or the all-\(\theta\) crossing theorem.
