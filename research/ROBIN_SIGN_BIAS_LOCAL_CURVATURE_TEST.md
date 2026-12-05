# Robin sign-bias local curvature test

## 1. Exact reduction at the two turning points

Let \(a=u_\psi\) be the minimum of \(\psi_X=f_X'/F_X\), and let \(z_*\) be the unique zero of \(C_Z=-(\log f_Z)''\). For the aligned-time branch bias
\[
L(r)=\log\frac{p_*(a+r)}{p_*(a-r)},
\]
the exact identities are
\[
L''(r)=
A_X(a-r)-A_X(a+r)-C_Z(z_*-r)+C_Z(z_*+r),
\qquad A_X=-h_X'.
\]
At \(r=0\), \(L''(0)=0\), and
\[
\boxed{
L''(r)=2r\,[h_X''(a)+C_Z'(z_*)]+O(r^3).
}
\]
Thus the local strict-concavity coefficient is
\[
\boxed{
\mathcal G_*=-C_Z'(z_*)-h_X''(a).
}
\tag{1.1}
\]

## 2. Simplifying the \(X\)-side using the score-minimum equation

Write
\[
q_X=(\log f_X)',\qquad h_X=f_X/F_X,\qquad
\psi_X=h_Xq_X.
\]
At \(a=u_\psi\), \(\psi_X'(a)=0\), so
\[
q_X'(a)=q_X(a)[h_X(a)-q_X(a)].
\]
Using
\[
h_X''=h_X[(q_X-h_X)(q_X-2h_X)+q_X'],
\]
we obtain the exact formula
\[
\boxed{
h_X''(a)=2h_X(a)^2[h_X(a)-q_X(a)].
}
\tag{2.1}
\]
This avoids a direct third-derivative calculation of \(f_X\) on the right-hand side.

## 3. Simplifying the \(Z\)-side at its curvature zero

Let
\[
S_k(z)=\sum_{j\ge2}A_j\rho_j^k e^{-\rho_jz},
\]
so that
\[
f_Z=S_0,\quad f_Z'=-S_1,\quad
f_Z''=S_2,\quad f_Z'''=-S_3.
\]
At \(z_*\),
\[
S_0S_2-S_1^2=0.
\]
Since \(C_Z=-(\log f_Z)''\), this gives
\[
\boxed{
-C_Z'(z_*)
=-\frac{S_3(z_*)}{S_0(z_*)}
+\left(\frac{S_1(z_*)}{S_0(z_*)}\right)^3.
}
\tag{3.1}
\]
The sign in (3.1) is important: \(C_Z'(z_*)<0\) for a positive-to-negative curvature crossing, so the displayed quantity is positive.

Combining (2.1) and (3.1), the first acceptance test is
\[
\boxed{
\mathcal G_*=
-\frac{S_3}{S_0}
+\left(\frac{S_1}{S_0}\right)^3
-2h_X(a)^2[h_X(a)-q_X(a)]>0.
}
\tag{3.2}
\]

## 4. Corrected exploratory 100-mode evaluation

A root-definition error in the first exploratory pass has been corrected. The relevant turning point is the root of
\[
\psi_X'(a)=0,\qquad \psi_X=f_X'/F_X,
\]
not the root of \(q_X'=0\), where \(q_X=(\log f_X)'\). The latter is a different point, near \(0.0230993\).

Using the correct equation, the 100-mode calculation gives
\[
\begin{aligned}
a&=0.0144307180068361996801201055074\ldots,\\
z_*&=0.0110231554306793050395557022530\ldots,\\
h_X(a)&=105.07108063525303483511\ldots,\\
q_X(a)&=-33.47536955118142853970\ldots,\\
h_X''(a)&=3059086.77388111111601\ldots.
\end{aligned}
\]
The \(Z\)-moments are unchanged:
\[
\begin{aligned}
S_0&=44.37457635785868357961\ldots,\\
S_1&=5358.251332114845490676\ldots,\\
S_2&=647011.4127191178979185\ldots,\\
S_3&=5387354.226167050898224\ldots.
\end{aligned}
\]
Thus
\[
-C_Z'(z_*)=1639217.53126182418089\ldots,
\]
and
\[
\boxed{
\mathcal G_*=-1419869.24261928693512\ldots<0.
}
\tag{4.1}
\]
The alignment time is
\[
t_*=a+z_*=0.0254538734375155047197\ldots.
\]
Truncations at 40, 60, 80 and 100 modes agree to all displayed digits.

## 5. What this does and does not establish

The corrected exploratory result gives the opposite inequality, with a large margin. It therefore predicts \(L''(r)>0\) for sufficiently small \(r>0\). The proposed global strict-concavity criterion cannot hold on the full interval. This does not exclude a unique nonzero root of \(L\); it only rules out the current proof route based on \(L''<0\) from the origin.

It does **not** establish \(L''<0\) on all \(0<r<z_*\), nor does it prove that \(L'\) has only one zero globally. The full criterion
\[
C_Z(z_*-r)-C_Z(z_*+r)>
\int_{a-r}^{a+r}h_X''(u)\,du
\]
still needs a separate global interval check. In addition, the \(X\)-side score-shape short-time remainder and the infinite tails of the \(X,Z\) spectral sums must be included in a rigorous certificate.

## 6. Fixed next acceptance test

First construct outward-rounded enclosures for
\[
a,\quad z_*,\quad h_X(a),\quad q_X(a),\quad
S_0(z_*),\ldots,S_3(z_*),
\]
using the existing root brackets, residue formulae and Gaussian tails. The exploratory result predicts \(\mathcal G_*<0\), so the acceptance test should certify a strictly negative upper endpoint. This will close the local sign and confirm that \(L''>0\) immediately to the right of the origin.

The next structural target is not global concavity but a one-crossing theorem for
\[
\mathcal D(r)=C_Z(z_*-r)-C_Z(z_*+r)
-\int_{a-r}^{a+r}h_X''(u)\,du.
\]
The endpoint behavior is \(\mathcal D(r)<0\) for sufficiently small \(r>0\) according to the local test, while \(\mathcal D(r)\to+\infty\) as \(r\uparrow z_*\) because of the optical singularity in \(C_Z(z_*-r)\). Prove that \(\mathcal D\) has exactly one zero, changing from negative to positive. No such one-crossing result is established yet.
