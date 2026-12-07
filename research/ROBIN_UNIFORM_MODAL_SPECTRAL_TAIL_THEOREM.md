# Uniform modal growth bounds and an explicit spectral-tail theorem on Q1

## 1. Setting

Let
\[
H_\theta u=-(D_\theta u')',\qquad
D_\theta(x)=
\begin{cases}
D_1,&0<x<z,\\
D_2,&z<x<1/2,\\
D_3,&1/2<x<1,
\end{cases}
\]
with the Robin form
\[
q_\theta[u]=\sum_{j=1}^3D_j\int_{I_j}|u'|^2dx
+\kappa_L|u(0)|^2+\kappa_R|u(1)|^2.
\]
The parameter set \(Q1\) is the compact physical box already fixed in the companion certificates. In particular, all \(D_j,\kappa_L,\kappa_R\) are bounded above and bounded away from zero, and all three layer widths are bounded below by a common \(h_*>0\).

Let \((\lambda_n,\phi_n)\) be the \(L^2(0,1)\)-normalized eigenpairs, ordered increasingly, and let \(x_0=1/2\). The two capture coefficients are
\[
c_{Ln}(\theta)=\frac{\kappa_L\phi_n(0)\phi_n(x_0)}{\lambda_n},
\qquad
c_{Rn}(\theta)=\frac{\kappa_R\phi_n(1)\phi_n(x_0)}{\lambda_n}.
\]
The cumulative capture response has the spectral representation
\[
A_i(t;\theta)=a_i(\theta)-\sum_{n\ge1}c_{in}(\theta)e^{-\lambda_n(\theta)t},
\qquad i=L,R.
\]

## 2. Theorem: uniform high-mode growth bounds

There exist constants \(n_0\in\mathbb N\) and \(C_\lambda,c_\lambda,C_c,C_{\partial c},C_{\partial\lambda}>0\), depending only on the fixed Q1 box, such that for every \(\theta\in Q1\), every \(n\ge n_0\), every \(\alpha\in\{D_1,D_2,D_3,z,\kappa_L,\kappa_R\}\), and \(i=L,R\),
\[
\boxed{
c_\lambda n^2\le\lambda_n(\theta)\le C_\lambda n^2,
}
\tag{2.1}
\]
\[
\boxed{
|c_{in}(\theta)|\le C_c n^{-2},
\qquad
|\partial_\alpha\lambda_n(\theta)|
\le C_{\partial\lambda}n^2,
\qquad
|\partial_\alpha c_{in}(\theta)|
\le C_{\partial c}n^{-1}.
}
\tag{2.2}
\]

The constants are uniform over Q1.

### Proof

**Step 1: uniform Weyl growth.** The optical length
\[
L_{\rm opt}(\theta)=\frac z{\sqrt{D_1}}
+\frac{1/2-z}{\sqrt{D_2}}+\frac{1/2}{\sqrt{D_3}}
\]
is bounded above and below by positive constants on Q1. The one-dimensional regular Sturm--Liouville Weyl estimate, with finitely many transmission interfaces and separated Robin endpoints, is uniform on this compact coefficient family. Hence \(\sqrt{\lambda_n}\asymp n\), which gives (2.1).

**Step 2: normalized eigenfunction amplitudes.** On each layer, an eigenfunction is a sinusoid
\[
\phi_n(x)=R_{jn}\cos\!\left(\frac{\sqrt{\lambda_n}}{\sqrt{D_j}}(x-x_j)-\delta_{jn}\right).
\]
For sufficiently large \(n\), uniformly over Q1,
\[
\int_{I_j}\cos^2\!\left(\frac{\sqrt{\lambda_n}}{\sqrt{D_j}}(x-x_j)-\delta\right)dx
\ge \frac{h_*}{4}
\]
for every phase \(\delta\). Since \(\|\phi_n\|_2=1\), this implies
\[
|R_{jn}|\le \frac{2}{\sqrt{h_*}}.
\]
Thus \(\|\phi_n\|_\infty\le C\) uniformly in \(n,\theta\). In particular, the endpoint and release-point values are uniformly bounded.

**Step 3: eigenvalue derivatives.** For diffusivities, the Hellmann--Feynman formula gives
\[
\partial_{D_j}\lambda_n=\int_{I_j}|\phi_n'|^2dx
\le \frac{\lambda_n}{D_{\min}}.
\]
For Robin parameters,
\[
\partial_{\kappa_L}\lambda_n=|\phi_n(0)|^2,\qquad
\partial_{\kappa_R}\lambda_n=|\phi_n(1)|^2,
\]
which are uniformly bounded. For the moving interface,
\[
\partial_z\lambda_n
=\left(\frac1{D_2}-\frac1{D_1}\right)J_{\phi_n}(z)^2.
\]
The layer-amplitude bound gives \(|J_{\phi_n}(z)|\le C\sqrt{\lambda_n}\). Together with (2.1), all six eigenvalue derivatives are \(O(n^2)\), uniformly on Q1.

**Step 4: eigenfunction parameter derivatives.** Use the scaled transfer state \((\phi_n,D\phi_n'/\sqrt{\lambda_n})\). Its layer transfer matrices have uniformly bounded entries. Differentiating a layer phase
\[
q_{jn}=\frac{\sqrt{\lambda_n}h_j}{\sqrt{D_j}}
\]
with respect to any of the six coordinates gives \(O(n)\): the width derivatives are bounded, \(\partial_\alpha\sqrt{\lambda_n}=O(n)\) by Step 3, and the diffusivities stay away from zero. The differentiated finite product of three scaled transfer matrices therefore gives \(O(n)\) bounds for the derivatives of the unnormalized eigenfunction at the two walls and at \(x_0\). The derivative of its squared \(L^2\) norm is also \(O(n)\); for \(\alpha=z\), the two moving-endpoint terms cancel because \(\phi_n(z-)=\phi_n(z+)\). After normalization,
\[
|\partial_\alpha\phi_n(0)|+
|\partial_\alpha\phi_n(x_0)|+
|\partial_\alpha\phi_n(1)|\le Cn.
\]

**Step 5: modal coefficients.** Since \(\lambda_n\asymp n^2\) and the normalized eigenfunction values are \(O(1)\), the coefficient formulas give \(|c_{in}|\le Cn^{-2}\). Differentiating either coefficient gives terms from the endpoint factors of size \(O(n)/n^2=O(n^{-1})\), and terms from \(\partial_\alpha\lambda_n\) of size
\[
O(n^{-2})\,\frac{O(n^2)}{O(n^2)}=O(n^{-2}).
\]
The direct derivative of \(\kappa_i\) is also \(O(n^{-2})\). Therefore \(|\partial_\alpha c_{in}|\le Cn^{-1}\). This proves (2.2). \(\square\)

## 3. Theorem: uniform differentiated spectral-tail bound

Fix \(0<t_-<t_+<\infty\), an integer \(k\ge0\), and a truncation index \(N\ge n_0\). There is a constant \(C_{k,Q1}>0\), independent of \(N,t,\theta\), such that
\[
\boxed{
\sup_{\substack{\theta\in Q1\\t\in[t_-,t_+]}}
\left|
\partial_t^k\partial_\alpha
\sum_{n>N}c_{in}(\theta)e^{-\lambda_n(\theta)t}
\right|
\le
C_{k,Q1}(1+t_+)
\sum_{n>N}n^{2k}e^{-c_\lambda t_-n^2}.
}
\tag{3.1}
\]
The same right-hand side, after increasing \(C_{k,Q1}\) if necessary, bounds the undifferentiated time-derivative tail
\[
\sup_{\theta,t}
\left|\partial_t^k\sum_{n>N}c_{in}e^{-\lambda_nt}\right|.
\]

### Proof

For one mode,
\[
\partial_t^k(c_{in}e^{-\lambda_nt})
=(-\lambda_n)^kc_{in}e^{-\lambda_nt}.
\]
Differentiating with respect to \(\alpha\) gives
\[
e^{-\lambda_nt}
\left[
(-\lambda_n)^k\partial_\alpha c_{in}
+k(-\lambda_n)^{k-1}c_{in}(-\partial_\alpha\lambda_n)
-t(-\lambda_n)^kc_{in}\partial_\alpha\lambda_n
\right].
\]
Apply (2.1)--(2.2), use \(t\le t_+\), and bound the exponential by \(e^{-c_\lambda t_-n^2}\). Each term is bounded by a constant times \((1+t_+)n^{2k}e^{-c_\lambda t_-n^2}\). Summing proves (3.1). The undifferentiated estimate follows from \(|c_{in}|\le C_cn^{-2}\) and \(\lambda_n\le C_\lambda n^2\). \(\square\)

## 4. Closed incomplete-Gamma enclosure

Set \(a=c_\lambda t_-\). If
\[
N\ge\sqrt{\frac{k}{a}},
\]
then \(x^{2k}e^{-ax^2}\) is decreasing for \(x\ge N\), and the integral test gives
\[
\sum_{n>N}n^{2k}e^{-an^2}
\le \int_N^\infty x^{2k}e^{-ax^2}dx
=\frac12a^{-k-\frac12}
\Gamma\!\left(k+\frac12,aN^2\right).
\]
Consequently,
\[
\boxed{
E_{i,k,\alpha}(N;t_-,t_+)
\le
\frac{C_{k,Q1}(1+t_+)}{2}
(c_\lambda t_-)^{-k-\frac12}
\Gamma\!\left(k+\frac12,c_\lambda t_-N^2\right).
}
\tag{4.1}
\]
This is an explicit, monotonically decreasing tail envelope once the finite constants \(C_{k,Q1}\) and \(c_\lambda\) have been outward-certified.

## 5. Consequence for the Q1 response-jet program

The full response jet can now be split into
\[
\partial_\alpha A_i^{(k)}
=
\partial_\alpha A_{i,\le N}^{(k)}
+
\partial_\alpha A_{i,>N}^{(k)}.
\]
The first term is a finite sum over certified modal roots and modal-amplitude derivatives. The second is bounded by (4.1).

Thus the infinite spectral expansion is reduced to:
1. outward certification of the asymptotic constants \(c_\lambda,C_{k,Q1}\);
2. finite-mode interval evaluation up to \(N\);
3. the incomplete-Gamma tail in (4.1).

The theorem supplies the uniform growth structure and the closed tail formula. It does not yet assign numerical values to \(c_\lambda\) or \(C_{k,Q1}\), and therefore does not yet produce a numerical response-jet tail certificate or \(M_{1/3}(Q1)\).
