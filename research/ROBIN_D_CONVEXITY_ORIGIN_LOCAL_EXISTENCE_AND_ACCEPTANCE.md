# Origin positivity: local existence theorem and numerical acceptance gate

## 1. Local existence is immediate once the origin coefficient is certified

Recall
\[
E(r)=\frac{\mathcal D''(r)}r=\int_0^1B(r\theta)\,d\theta,
\]
where
\[
B(s)=
-C_Z'''(z_*-s)-C_Z'''(z_*+s)
-h_X''''(a+s)-h_X''''(a-s).
\]
The function \(B\) is even and continuous near zero, and
\[
B(0)=\mathcal D'''(0).
\]
If a rigorous enclosure proves \(B(0)>0\), continuity alone implies that there exists \(r_0>0\) with \(B(s)>0\) on \([0,r_0]\). Then
\[
\boxed{E(r)>0,\qquad 0\le r\le r_0.}
\]
This proves existence of a nonempty origin interval without computing a Taylor remainder or a bound on \(B''\). It does not provide a numerical value of \(r_0\).

The current high-precision finite-mode candidate is
\[
B(0)\approx1.52426431132\times10^{11},
\]
but this remains exploratory and is not an interval lower bound.

## 2. Why the direct \(B\)-box method remains preferable

To produce an explicit \(r_0\), evaluate \(B\) directly on interval boxes. This requires only:
- \(C_Z'''\), hence signed spectral moments \(S_0,\ldots,S_5\);
- \(h_X''''\), hence \(f_X,\ldots,f_X^{(4)}\) and \(F_X\).

The Taylor bound based on \(B''\) instead requires \(C_Z^{(5)}\) and \(h_X^{(6)}\). Thus the direct box method is the preferred implementation. Use a centered Taylor enclosure only on the first box if natural interval evaluation loses too much through dependency.

## 3. A root-aware interval formulation

The values \(a=u_\psi\) and \(z_*\) must remain interval variables. Suppose
\[
a\in[a_-,a_+],\qquad z_*\in[z_-,z_+],
\]
and \(J=[s_-,s_+]\). Evaluate the four arguments as
\[
z_*-J=[z_- -s_+,z_+-s_-],
\quad z_*+J=[z_-+s_-,z_++s_+],
\]
\[
a-J=[a_- -s_+,a_+-s_-],
\quad a+J=[a_-+s_-,a_++s_+].
\]
Then combine outward-rounded enclosures of the spectral sums and density derivatives. Do not substitute point approximations for the moving roots in a claimed certificate.

For the \(Z\) terms, the infinite tail must be bounded after multiplication by \(\rho_j^k\), up to \(k=5\). For the \(X\) terms, the tail must be bounded after multiplication by \(\eta_j^k\), up to \(k=4\). The signed residues must be retained; absolute tail bounds may be used only for the omitted tail, not to replace cancellation in the finite sum.

## 4. Acceptance and stopping rule

The origin stage is accepted when there is an explicit \(r_0>0\) and a finite interval partition \(J_k\) of \([0,r_0]\) such that
\[
\inf B(J_k)>0
\]
for every box, with all root and infinite-tail uncertainties included.

If the first direct box at zero fails only because of dependency inflation, use the evenness \(B'(0)=0\) and a local Taylor enclosure for that box. Do not raise the derivative order across the whole origin interval.

Once all boxes pass, record the minimum certified lower bound and close the origin stage. Do not repeat the same checks absent a concrete error or changed input.

## 5. Current execution status

No new outward-rounded interval computation has been executed in this continuation. In particular:
- \(B(0)>0\) is supported by the existing high-precision truncated calculation but not yet certified;
- no explicit \(r_0\) has been produced;
- no interval boxes for \(B\) have been accepted;
- the origin stage remains open.

This note records the proof reduction and the exact acceptance gate. It does not promote exploratory values to a rigorous result.
