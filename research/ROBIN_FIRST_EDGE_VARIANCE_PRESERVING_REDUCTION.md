# First-edge covariance correction: variance-preserving reduction at theta=1

## 1. Exact identity

For
\[
\pi^0_{t,\theta}(du)=
\frac{f_X(u)f_{Z_\theta}(t-u)}{f_\theta(t)}\,du,
\quad q_X=(\log f_X)',
\quad C_X=-q_X',
\]
the convolution-curvature identity is
\[
\boxed{
C_\theta(t)=
\mathbb E_{\pi^0}[C_X(U)]
-\operatorname{Var}_{\pi^0}(q_X(U)).
}
\tag{1}
\]
At a zero of \(Q_{\rho_2,\theta}=R_{\rho_2,\theta}''\), upward crossing is equivalent to
\[
C_\theta(t)<\Gamma_{\rho_2,\theta}(t).
\]
The earlier sufficient condition
\[
\mathbb E_{\pi^0}[C_X^+(U)]<\Gamma_{\rho_2,\theta}
\]
discards the variance term. The theta=1 diagnostic below shows that this discarded term is quantitatively essential: the compact positive-curvature expectation is about \(4.78\times10^4\), while \(\Gamma\) is about \(1.615\times10^4\). The actual \(C_\theta\), after subtracting the conditional score variance, is about \(1.451\times10^4\).

The correct target is
\[
\boxed{
\operatorname{Var}_{\pi^0}(q_X(U))
>
\mathbb E_{\pi^0}[C_X(U)]-\Gamma_{\rho_2,\theta}(t).
}
\tag{2}
\]

## 2. Deterministic partition lower bound for the score variance

Let
\[
0=x_0<x_1<\cdots<x_n=t,
\qquad I_i=[x_{i-1},x_i],
\]
and put \(p_i=\pi^0(I_i)\). On the benchmark, the certified score-shape theorem gives \(q_X'(u)<0\) for \(0<u<t_c\), with \(t_c<0.0231\). At the theta=1 edge root, \(t<t_c\), so \(q_X\) is decreasing over the whole conditional interval.

For \(i<j\), monotonicity gives
\[
q_X(U_i)-q_X(U_j)
\ge q_X(x_i)-q_X(x_{j-1}),
\qquad U_i\in I_i,\ U_j\in I_j.
\]
Using the independent-copy identity
\[
\operatorname{Var}(q_X(U))
=\frac12\mathbb E[(q_X(U)-q_X(V))^2],
\]
we obtain
\[
\boxed{
\operatorname{Var}_{\pi^0}(q_X(U))
\ge
\sum_{i<j}p_ip_j
\big[q_X(x_i)-q_X(x_{j-1})\big]^2.
}
\tag{3}
\]
The right side only requires lower bounds on bin masses and endpoint score differences. It does not require global log-concavity of \(\pi^0\).

## 3. Theta=1: 400-mode diagnostic

For the fixed kappa=4 benchmark, the exploratory 400-mode calculation gives
\[
\rho_2=87.7085463258298894\ldots
\]
and a finite-product first-edge zero at
\[
t_{\rm edge}^{(400)}
\simeq0.0176533967815958445.
\]
At this point,
\[
h_\theta\simeq173.2412070690,\qquad
q_\theta\simeq52.4135655870,
\]
\[
\Gamma_{\rho_2,\theta}\simeq16147.04278424,
\]
\[
C_\theta\simeq14506.69436134.
\]
Thus the finite-mode crossing margin is positive:
\[
\Gamma-C_\theta\simeq1640.34842290.
\]

The compact positive-curvature expectation over
\[
0.001\le u\le t_{\rm edge}^{(400)}-0.001
\]
is
\[
I_{X,\rm comp}\simeq47805.45559006.
\]
Therefore the simple bound \(I_X<\Gamma\) is far too strong.

Partitioning this compact interval into 2000 equal bins, with 8-point Gauss-Legendre evaluation of the bin masses, gives the diagnostic variance lower-bound value
\[
V_{\rm bin}^{(400)}\simeq32947.19735147.
\]
The variance required to absorb the compact expectation is
\[
I_{X,\rm comp}-\Gamma\simeq31658.41280581.
\]
The difference is
\[
\boxed{
V_{\rm bin}^{(400)}
-(I_{X,\rm comp}-\Gamma)
\simeq1288.78454566>0.
}
\tag{4}
\]
The two endpoint strips from \(0.0005\) to \(0.001\) contribute approximately \(0.4346\) to \(I_X\); the still smaller optical tails below \(0.0005\) remain to be bounded analytically.

This is a diagnostic, not yet an interval certificate: the 400 characteristic roots were bracketed in double precision, the spectral products and residues were truncated at 400 modes, and the bin quadrature and endpoint tails have not been enclosed outwardly. The close agreement of the 100-, 200-, and 400-mode edge-crossing margins motivates the interval stage.

## 4. Exact next proof task

The next certificate should cover the following three objects on the same time box around the first-edge zero:

1. An upper bound for \(I_X(t,1)\), using interval quadrature on the compact interval and optical reflection bounds on the endpoint tails.
2. A lower bound for the right side of (3), using interval bin masses and interval endpoint values of \(q_X\).
3. An interval enclosure of the finite-product and infinite-product spectral tail, sufficient to isolate the true zero of \(Q_{\rho_2,1}\).

The acceptance inequality is
\[
\boxed{
\sum_{i<j}p_ip_j
[q_X(x_i)-q_X(x_{j-1})]^2
>
I_X(t,1)-\Gamma_{\rho_2,1}(t).
}
\tag{5}
\]
This preserves the variance correction instead of discarding it.

After the theta=1 endpoint is certified, the same construction can be continued over theta. The singular endpoint theta=0 is handled separately by \(C_0=C_X\), while the interior theta-range requires a uniform enclosure of the conditional density and first-edge root curve.

## 5. Reproducibility status

The source, frozen input, and native output are archived alongside this report. The current calculation is exploratory and uses no outward interval root or residue enclosures. No all-theta first-edge crossing theorem is claimed.


### 3.1 Finite-mode convergence diagnostic

The same source was run with \(N=100,200,400,800\). The edge root and the variance margin after the preliminary endpoint envelopes move consistently:

| \(N\) | \(t_{\rm edge}^{(N)}\) | variance margin |
|---:|---:|---:|
| 100 | 0.01754160191 | 844.65 |
| 200 | 0.01761597932 | 1140.98 |
| 400 | 0.01765339678 | 1288.35 |
| 800 | 0.01767216929 | 1361.83 |

The margin remains positive throughout this truncation sequence. The values are convergence diagnostics, not interval enclosures; the infinite-product residue tail is still to be bounded.


## 7. Direct convolution evaluation: avoid the T residue product

For the first-edge certificate, the finite-product expansion of \(f_T\) is not essential. Since \(T=X+Z\) with independent components,
\[
f_T(t)=\int_0^t f_X(u)f_Z(t-u)\,du,
\qquad
F_T(t)=\int_0^t F_X(u)f_Z(t-u)\,du.
\tag{6}
\]
The optical endpoint conditions \(f_X(0+)=f_X'(0+)=0\) imply
\[
\boxed{
f_T^{(k)}(t)=
\int_0^t f_X^{(k)}(u)f_Z(t-u)\,du,
\qquad k=0,1,2.
}
\tag{7}
\]
Thus \(f_T,f_T',f_T'',F_T\) can be enclosed using only the already available \(X\)- and \(Z\)-spectral expansions and their Gaussian tails. This avoids constructing the infinite product multiplying each \(T\)-pole and avoids a separate high-mode \(T\)-residue estimate.

The first-edge exponential numerator can also be evaluated without the \(T\)-residue series. Put
\[
K_Z(w)=\int_0^w e^{-\rho_2(w-v)}f_Z(v)\,dv.
\]
Then
\[
\boxed{
I_{\rho_2,T}(t)
=\int_0^t e^{-\rho_2(t-x)}f_T(x)\,dx
=\int_0^t f_X(u)K_Z(t-u)\,du.
}
\tag{8}
\]
For the \(Z\)-spectral expansion \(f_Z(v)=\sum_j A_j e^{-\rho_jv}\),
\[
K_Z(w)=
\sum_j A_j
\frac{e^{-\rho_jw}-e^{-\rho_2w}}{\rho_2-\rho_j},
\tag{9}
\]
with the \(j=2\) term interpreted as \(A_2we^{-\rho_2w}\). The first-edge quantity is therefore
\[
R_{\rho_2}(t)=\frac{I_{\rho_2,T}(t)}{F_T(t)}.
\]
After computing \(h_T=f_T/F_T\) and \(A_T=-h_T'\), the exact ODE gives
\[
Q_{\rho_2}(t)=
[(\rho_2+h_T)^2+A_T]R_{\rho_2}
-[h_T(\rho_2+h_T)+A_T].
\tag{10}
\]
Equations (7)--(10) give a direct interval-quadrature route for isolating the first-edge zero, with only the \(X,Z\) spectra as inputs.

The variance partition bound (3) is evaluated under
\[
\pi^0_t(du)=\frac{f_X(u)f_Z(t-u)}{f_T(t)}\,du,
\]
so its bin masses can use exactly the same interval integrand as (7). The compact expectation \(I_X\) also uses this measure. This allows the edge root, curvature expectation, and variance lower bound to share a single interval quadrature partition and a common error budget.

The low-mode infinite-product bound in the companion T-residue note remains useful as an independent cross-check, but it is no longer required for the primary interval computation.


## 8. Extended finite-mode convergence through 2000 modes

A further local finite-mode diagnostic was run at \(N=1600\) and \(N=2000\), keeping the variance-preserving partition at 2000 bins and 8-point Gauss-Legendre quadrature. The finite-mode first-edge roots continue toward the independently certified full-transfer edge interval:
\[
t_{\rm edge}^{(1600)}=0.01768157228426141,\qquad
t_{\rm edge}^{(2000)}=0.01768345425675588,
\]
while the full-transfer interval certificate gives
\[
t_{\rm edge}\in[0.01769098680016,0.01769098680024].
\]
The post-endpoint diagnostic margins are
\[
\begin{array}{c|c}
N&V_{\rm bin}^{\rm lower}-I_X^{\rm upper}+\Gamma\\\hline
1600&1398.5207652\\
2000&1405.8547210
\end{array}
\]
with variance lower bounds \(32922.6836\) and \(32921.0290\), respectively. The margin remains positive and stabilizes near \(1.4\times10^3\).

These are additional finite-mode point diagnostics. The N=2000 left endpoint quadrature emitted a roundoff warning, and the local reconstituted script does not have the same source fingerprint as the archived upstream script. Accordingly, these values are not used as a rigorous certificate. The rigorous \(\theta=1\) result remains the separate full-transfer Arb projection:
\[
\boxed{\text{projection margin lower bound}>891.2183801.}
\]
The extended output and runtime provenance are archived in
robin_first_edge_theta1_variance_reduction_extended_convergence_output.txt and
robin_first_edge_theta1_variance_reduction_provenance.json.
