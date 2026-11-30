# Lower-order origin certificate for Robin \(\mathcal D''\): direct positivity of the even kernel

## 1. Avoid the high-order Taylor remainder

The origin Taylor proposal defines
\[
E(r)=\frac{\mathcal D''(r)}r=\int_0^1B(r\theta)\,d\theta,
\]
where
\[
B(s)=
-C_Z'''(z_*-s)-C_Z'''(z_*+s)
-h_X''''(a+s)-h_X''''(a-s).
\]
The quadratic Taylor remainder for \(B\) requires \(B''\), hence \(C_Z^{(5)}\) and \(h_X^{(6)}\). This is more derivative order than is intrinsic to the target \(\mathcal D''\).

A lower-order route is immediate:
\[
\boxed{
B(s)>0\quad(0\le s\le r_0)
\quad\Longrightarrow\quad
E(r)>0\quad(0\le r\le r_0).
}
\tag{1.1}
\]
Indeed, \(E(r)\) is the average of \(B\) over \([0,r]\), with \(E(0)=B(0)\). Thus direct interval certification of \(B\) only needs \(C_Z'''\) and \(h_X''''\), the derivatives already present in the exact expression for \(\mathcal D''\).

## 2. Interval-box acceptance criterion

Partition \([0,r_0]\) into boxes \(J_k=[s_k^-,s_k^+]\). For each box, compute outward-rounded enclosures
\[
C_Z'''(z_*-J_k),\quad C_Z'''(z_*+J_k),
\]
\[
h_X''''(a+J_k),\quad h_X''''(a-J_k),
\]
using the existing certified enclosures of \(a,z_*\), signed spectral residues, and explicit Gaussian tail bounds.

If the resulting interval evaluation satisfies
\[
\boxed{\inf B(J_k)>0\quad\text{for every }k,}
\tag{2.1}
\]
then \(B>0\) throughout \([0,r_0]\), and (1.1) proves the origin segment. No derivative remainder or estimate of \(B''\) is needed.

Because \(B\) is even and \(B'(0)=0\), a first box adjacent to zero can be evaluated with a centered Taylor form if natural interval evaluation suffers from dependency inflation. That centered form requires at most \(B''\), but it is optional; direct interval subdivision remains the primary method.

## 3. Required spectral moments and derivative formulas

For \(Z\), with \(m_k=S_k/S_0\),
\[
\boxed{
C_Z'''=
m_5-5m_1m_4-10m_2m_3+20m_1^2m_3
+30m_1m_2^2-60m_1^3m_2+24m_1^5.
}
\tag{3.1}
\]
Thus only \(S_0,\ldots,S_5\) are needed.

For \(X\), define \(r_k=f_X^{(k)}/F_X\). The fourth derivative is
\[
\boxed{
\begin{aligned}
h_X''''={}&r_4-5r_0r_3-10r_1r_2
+20r_0^2r_2+30r_0r_1^2\\
&-60r_0^3r_1+24r_0^5.
\end{aligned}
}
\tag{3.2}
\]
Thus only density derivatives through \(f_X^{(4)}\) are needed.

This reduces the spectral moment requirement from \(S_0,\ldots,S_7\) and \(f_X^{(6)}\) in the quadratic-remainder route to \(S_0,\ldots,S_5\) and \(f_X^{(4)}\).

## 4. Uniform handling of the moving roots

The roots \(a\) and \(z_*\) are not exact decimal constants. Their existing rigorous brackets must be carried as intervals. For a box \(J=[s^-,s^+]\), the argument intervals are
\[
z_*-J=[z_*^- -s^+,\,z_*^+-s^-],
\]
\[
z_*+J=[z_*^-+s^-,\,z_*^++s^+],
\]
\[
a-J=[a^- -s^+,\,a^+-s^-],
\]
\[
a+J=[a^-+s^-,\,a^++s^+].
\]
All spectral sums and tail remainders must be enclosed on these full argument intervals. This avoids silently substituting approximate roots into a claimed interval proof.

## 5. Relation to the existing Taylor certificate

The Taylor bound remains a useful fallback if direct interval evaluation of \(B\) is too wide near \(s=0\). But it should not be the default because it raises the derivative order unnecessarily.

A practical hybrid is:
1. direct interval evaluation of \(B\) on most of \([0,r_0]\);
2. a short centered Taylor box at zero only if dependency inflation prevents a positive lower bound;
3. the existing compact-middle certificate for \(\mathcal D''\) beyond \(r_0\);
4. the differentiated optical expansion near \(r=z_*\).

The acceptance criterion is unchanged: all interval lower bounds must be strictly positive. The improvement is that the origin stage normally requires only the derivative orders already present in \(\mathcal D''\).

## 6. Current status

Established algebraically:
- \(E(r)=\int_0^1B(r\theta)d\theta\);
- \(B\) is even and \(B'(0)=0\);
- direct positivity of \(B\) implies positivity of \(E\);
- the direct method requires only \(C_Z'''\) and \(h_X''''\).

Not yet performed:
- outward-rounded interval evaluation of \(B\);
- signed infinite-tail enclosure for \(S_0,\ldots,S_5\);
- interval enclosure of \(f_X,\ldots,f_X^{(4)}\) on the moving argument boxes;
- a numerical choice of \(r_0\) with a certified positive lower bound.

No origin positivity certificate is claimed until these interval checks are executed.
