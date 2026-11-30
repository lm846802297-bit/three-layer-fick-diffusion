# Origin Taylor certificate for Robin \(\mathcal D''\)

## 1. Even integral representation

Define
\[
B(s)=
-C_Z'''(z_*-s)-C_Z'''(z_*+s)
-h_X''''(a+s)-h_X''''(a-s).
\]
Then \(B\) is even and
\[
\mathcal D''(r)=\int_0^r B(s)\,ds,\qquad
E(r):=\frac{\mathcal D''(r)}r
=\int_0^1B(r\theta)\,d\theta.
\]
In particular,
\[
B(0)=E(0)=\mathcal D'''(0)
=-2C_Z'''(z_*)-2h_X''''(a).
\]
Because \(B\) is even, \(B'(0)=0\).

## 2. A rigorous quadratic Taylor lower bound

Let
\[
M(r_0)=\sup_{0\le s\le r_0}|B''(s)|.
\]
Taylor's theorem with integral remainder gives
\[
B(s)\ge B(0)-\frac12M(r_0)s^2,
\qquad 0\le s\le r_0.
\]
Averaging over \(s=r\theta\) yields
\[
\boxed{
E(r)\ge E(0)-\frac{M(r_0)}6r^2,
\qquad 0\le r\le r_0.
}
\tag{2.1}
\]
Thus an outward-rounded enclosure
\[
E(0)\ge E_{0,\rm low}>0,\qquad
M(r_0)\le M_{\rm up}
\]
proves
\[
\boxed{
E(r)\ge E_{0,\rm low}-\frac{M_{\rm up}}6r_0^2>0
\quad(0\le r\le r_0).
}
\tag{2.2}
\]
This gives a one-shot origin certificate, with no mesh scan.

## 3. Derivative order required for the remainder

Direct differentiation gives
\[
B''(s)=
-C_Z^{(5)}(z_*-s)-C_Z^{(5)}(z_*+s)
-h_X^{(6)}(a+s)-h_X^{(6)}(a-s).
\]
Consequently it is sufficient to certify
\[
\boxed{
M(r_0)\le
2\sup_{|v-z_*|\le r_0}|C_Z^{(5)}(v)|
+
2\sup_{|u-a|\le r_0}|h_X^{(6)}(u)|.
}
\tag{3.1}
\]
The derivative order is important: a quadratic remainder for \(E\) requires \(C_Z^{(5)}\) and \(h_X^{(6)}\), not merely the derivatives entering \(\mathcal D''\).

For the delayed density, set \(S_k(s)=\sum_jA_j\rho_j^ke^{-\rho_js}\), \(m_k=S_k/S_0\). The recurrence
\[
m_k'=-m_{k+1}+m_1m_k
\]
generates \(C_Z^{(n)}\) recursively from \(C_Z=m_1^2-m_2\). In particular \(C_Z^{(5)}\) requires normalized moments only through \(m_7\), i.e. \(S_0,\ldots,S_7\).

For the base reverse hazard, \(h_X^{(6)}\) can be generated recursively from \(h_X=f_X/F_X\), \(F_X'=f_X\). It requires density derivatives through \(f_X^{(6)}\). Both are available from the existing eigenvalues and residues; no new spectral root calculation is required.

## 4. Corrected local coefficient

The local coefficient is
\[
E(0)=-2C_Z'''(z_*)-2h_X''''(a).
\]
It must be evaluated from the explicit spectral-moment and density-derivative formulae, with the certified root intervals for \(a,z_*\), and with signed infinite-tail bounds. The previous value
\[
1.52426431132\times10^{11}
\]
came from differentiating the finite-mode exploratory expression and is not an outward-rounded enclosure.

The first acceptance test is therefore
\[
\boxed{
\operatorname{lower}\left[-2C_Z'''(z_*)-2h_X''''(a)\right]>0.
}
\tag{4.1}
\]
Only after (4.1) passes should the remainder bound (3.1) be computed.

## 5. Important endpoint-proof dependency

The existing short-time reflection certificate bounds the reflected density correction and its first two time derivatives. The sharp asymptotic for \(C_Z''\), however, involves four derivatives of \(\log f_Z\), and the local Taylor remainder above requires still higher derivatives. Therefore the endpoint statement
\[
(z_*-r)^5\mathcal D''(r)\to 24/121
\]
is structurally predicted by the optical expansion, but a fully quantitative proof must extend the differentiated reflection estimate to the required derivative order (at least four for the endpoint limit, and five for the origin-remainder route if the same representation is used).

This is a verification dependency, not a change to the formal asymptotic coefficient.

## 6. Fixed acceptance criteria

The origin segment is accepted only when both conditions hold:
1. an outward-rounded interval for \(E(0)\) has strictly positive lower endpoint;
2. an outward-rounded upper bound \(M_{\rm up}\) makes the right side of (2.2) strictly positive for the chosen \(r_0\).

No positivity of \(E(r)\) is inferred from the existing 475-point scan. No new spectrum computation is required; only higher spectral moments and differentiated tail bounds are needed.


## 7. First finite-mode interval Taylor test

A finite-mode interval implementation was executed using mpmath.iv at 30 decimal interval digits, with the underlying spectral sums evaluated at 60 decimal digits and 100 density modes on each side. It evaluates \(B(0)\) and bounds
\[
M(r_0)\le
|C_Z^{(5)}(z_*-s)|+|C_Z^{(5)}(z_*+s)|
+|h_X^{(6)}(a+s)|+|h_X^{(6)}(a-s)|
\]
uniformly for \(s\in[0,r_0]\), then applies
\[
B(s)\ge B(0)-\frac12M(r_0)r_0^2.
\]

The finite-mode interval output is:
\[
B(0)\in[
1.5242643113213767978196078077687\times10^{11},
1.5242643113213767978196078211532\times10^{11}].
\]
The resulting lower bounds are:

| \(r_0\) | finite-mode lower bound for \(B(s)\) |
|---:|---:|
| \(10^{-5}\) | \(1.52398450150705125429\times10^{11}\) |
| \(5\times10^{-5}\) | \(1.50937158041431749501\times10^{11}\) |
| \(10^{-4}\) | \(1.42465906391014769044\times10^{11}\) |
| \(2\times10^{-4}\) | \(7.93819043704282848593\times10^{10}\) |

Thus the finite-mode interval calculation passes through \(r_0=2\times10^{-4}\), with a positive lower bound. The preferred conservative candidate for the next full-model certificate is \(r_0=10^{-4}\).

**Scope:** this is not yet a full Robin interval certificate. The roots and residues are fixed high-precision point inputs, and the infinite spectral tails are not enclosed. The interval arithmetic rigorously bounds the finite sums over the stated \(s\)-intervals, conditional on those point inputs. The full-model acceptance still requires root/residue enclosures and signed tail bounds for \(S_0,\ldots,S_7\) and the \(X\)-density derivatives through order six.

A direct natural-interval evaluation of \(B(s)\) was also tested. With 20 boxes on \([0,0.002]\), dependency inflation produced lower bounds below zero. The centered even-function Taylor form is therefore the more effective local implementation.

Artifacts:
- robin_spectral_base.py
- robin_origin_B_taylor_finite.py
- robin_origin_B_taylor_input.json
- robin_origin_B_taylor_output.txt
- robin_origin_B_taylor_provenance.json
