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

**Step 4: eigenfunction parameter derivatives.** Put \(k_n=\sqrt{\lambda_n}\) and use the scaled flux state
\[
Y(x)=\left(u(x),\frac{D(x)u'(x)}{k_n}\right).
\]
Across a segment of width \(h\) in a layer of diffusivity \(D\), its exact transfer matrix is
\[
T(D,h;k_n)=
\begin{pmatrix}
\cos\theta&D^{-1/2}\sin\theta\\
-D^{1/2}\sin\theta&\cos\theta
\end{pmatrix},
\qquad \theta=\frac{k_nh}{\sqrt D}.
\]
For the left-normalized solution \(u(0)=1\), \(D_1u'(0)=\kappa_L\), the initial state is \(Y(0)=(1,\kappa_L/k_n)\). Each transfer matrix and its inverse have uniformly bounded norms on Q1. Differentiating a layer phase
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

The uniform growth structure is supplemented by explicit Q1 constants in Section 6. The numerical tail certificate covers the full parameter-derivative jet through time order five on \([0.025,0.070]\) and the moving-threshold bracket. The finite modal block, central response jet, late-time threshold enclosure, short-time interval cover, and global crossing-count assembly are supplied by the companion Q1 certificates. Together they complete the Q1-specific at-most-two-crossings proof. The broader quantitative persistence problem for arbitrary compact parameter neighborhoods is treated separately.


## 6. Explicit Q1 constants and a numerical tail certificate

The physical Q1 enclosure is contained in the following coarse rational bounds:
\[
\begin{gathered}
24.999<D_1<25.001,\quad
0.249999<D_2<0.250001,\quad
0.999999<D_3<1.000001,\\
h_1=z>0.37,\qquad h_2=\frac12-z>0.12,\qquad h_3=\frac12,
\qquad 0<\kappa_L,\kappa_R<5.
\end{gathered}
\]
In particular \(D_{\min}>0.24\), \(D_{\max}<26\).

### 6.1 Explicit eigenvalue bounds

The Robin form dominates the Neumann form:
\[
q_\theta[u]\geq0.24\int_0^1|u'|^2dx.
\]
Hence the min-max principle gives
\[
\lambda_n\geq0.24\pi^2(n-1)^2.
\]
For \(n\geq19\), using \(\pi^2>9.86\) and \((n-1)/n\geq18/19\),
\[
\lambda_n>2.1n^2.
\]

For the upper bound, define the optical layer lengths
\[
\ell_j=\frac{h_j}{\sqrt{D_j}},\qquad
L_{\rm opt}=\ell_1+\ell_2+\ell_3.
\]
The Q1 enclosure implies
\[
\ell_1>0.0725,\qquad \ell_2>0.239,\qquad
\ell_3>0.499,
\]
so \(L_{\rm opt}>0.81\) and \(\ell_3>0.49\).
For a fixed \(n\geq19\), take
\[
m_1=\left\lfloor\frac{n\ell_1}{L_{\rm opt}}\right\rfloor,\quad
m_2=\left\lfloor\frac{n\ell_2}{L_{\rm opt}}\right\rfloor,\quad
m_3=\left\lfloor\frac{n\ell_3}{L_{\rm opt}}\right\rfloor+3.
\]
Then \(m_1+m_2+m_3\geq n\). Use the first \(m_j\) Dirichlet sine modes supported on each individual layer and extended by zero to the other layers. These trial functions belong to the Robin form domain and vanish at all layer endpoints, so their Robin boundary contributions vanish. The maximum Rayleigh quotient on their span is bounded by
\[
\pi^2\max_j\left(\frac{m_j}{\ell_j}\right)^2
\leq\pi^2\left(\frac{n}{0.81}+\frac{3}{0.49}\right)^2
<24n^2.
\]
Thus, for every \(\theta\in Q1\) and \(n\geq19\),
\[
\boxed{2.1n^2\leq\lambda_n(\theta)\leq24n^2.}
\tag{6.1}
\]
We take
\[
n_0=19,\qquad c_\lambda=2.1,\qquad C_\lambda=24.
\]

### 6.2 Uniform eigenfunction amplitudes and eigenvalue derivatives

For \(n=19\), the Neumann lower bound and the Q1 layer-width bounds give the following outward lower bounds on the three phase advances:
\[
q_{1n}h_1>2.0051,\qquad
q_{2n}h_2>6.6067,\qquad
q_{3n}h_3>13.8053.
\]
They increase with \(n\). On each layer, the integral of a squared sinusoid with phase advance at least \(2\) is at least one quarter of the layer width. Since \(\|\phi_n\|_2=1\) and every layer width is at least \(0.12\), its sinusoidal amplitude on every layer is less than \(6\). Consequently,
\[
\|\phi_n\|_\infty\leq6,\qquad n\geq19.
\]

For diffusivities and Robin parameters, the Hellmann--Feynman identities yield
\[
|\partial_{D_j}\lambda_n|
\leq\frac{\lambda_n}{0.24}\leq100n^2,
\qquad
|\partial_{\kappa_L}\lambda_n|,
|\partial_{\kappa_R}\lambda_n|\leq36.
\]
At the moving interface, use the layer-2 side:
\[
|J_{\phi_n}(z)|
=|D_2\phi_n'(z+)|
\leq6\sqrt{0.251}\,k_n<3.1k_n.
\]
Together with
\[
\left|\frac1{D_2}-\frac1{D_1}\right|
\leq\frac2{0.24},
\]
the interface shape derivative gives
\[
|\partial_z\lambda_n|
\leq\frac2{0.24}(3.1)^2\lambda_n
<2000n^2.
\]
Therefore
\[
\boxed{
|\partial_\alpha\lambda_n|\leq C_{\partial\lambda}n^2,
\qquad C_{\partial\lambda}=2000.
}
\tag{6.2}
\]

### 6.3 Explicit transfer-matrix derivative bound

For the scaled state in Step 4,
\[
\|T(D,h;k)\|_F^2
\leq2+D+D^{-1}.
\]
The Q1 diffusivity intervals therefore give
\[
\|T_1\|<5.21,\qquad
\|T_2\|<2.51,\qquad
\|T_3\|<2.01.
\]
For \(n\geq19\), (6.1)--(6.2) imply
\[
|\partial_\alpha k_n|<700n,\qquad k_n<4.9n.
\]
Since \(h_j\leq1/2\), \(D_j>0.24\), \(D_j<26\), and the six physical coordinate derivatives of \(h_j,D_j\) have absolute value at most one, direct differentiation of
\[
\theta_j=\frac{k_nh_j}{\sqrt{D_j}}
\]
gives
\[
|\partial_\alpha\theta_j|<750n,\qquad
\|\partial_\alpha T_j\|_F<7000n.
\]
The product rule, including both moving widths \(h_1,h_2\) for \(\alpha=z\), gives
\[
\|\partial_\alpha(T_3T_2T_1)\|<109000n.
\]
The initial vector satisfies
\[
\|Y(0)\|<1.1,\qquad
\|\partial_\alpha Y(0)\|<\frac{1668}{n}.
\]
The same estimates hold for partial-layer transfer products, so the left-normalized solution satisfies
\[
\|u_n\|_\infty<30,\qquad
\|\partial_\alpha u_n\|_\infty<130000n.
\]

Let \(N_n=\int_0^1u_n(x)^2dx\). On the first layer the unnormalized oscillation amplitude is at least one, and the phase advance exceeds \(2\); hence
\[
N_n>\frac{h_1}{4}>0.09.
\]
Differentiating the three layer integrals gives
\[
|\partial_\alpha N_n|<7800000n.
\]
For \(\alpha=z\), the two moving-interface terms cancel because \(u_n(z-)=u_n(z+)\). Normalization \(\phi_n=u_n/\sqrt{N_n}\) now yields
\[
\boxed{
\|\partial_\alpha\phi_n\|_\infty<5\times10^9n,
\qquad n\geq19.
}
\tag{6.3}
\]

### 6.4 Explicit modal coefficient constants

Using \(\|\phi_n\|_\infty\leq6\), \(\lambda_n\geq2.1n^2\), and \(\kappa_i<5\),
\[
|c_{in}|
\leq\frac{5\cdot6^2}{2.1n^2}
<90n^{-2}.
\]
Differentiating the coefficient formula and applying (6.2)--(6.3) gives
\[
|\partial_\alpha c_{in}|
\leq
\left[
\frac{36}{2.1}
+\frac{2\cdot5\cdot6\cdot(5\times10^9)}{2.1}
+\frac{5\cdot6^2\cdot2000}{2.1^2}
\right]n^{-1}
<1.5\times10^{11}n^{-1}.
\]
Thus we may take
\[
\boxed{
C_c=90,\qquad C_{\partial c}=1.5\times10^{11}.
}
\tag{6.4}
\]

For \(k=0,\ldots,5\), define
\[
\boxed{
C_{k,Q1}
=24^k(1.5\times10^{11})
+k24^{k-1}(90)(2000)
+24^k(90)(2000),
}
\tag{6.5}
\]
where the middle term is zero for \(k=0\). The resulting constants are:

| \(k\) | \(C_{k,Q1}\) |
|---:|---:|
| 0 | \(1.5000018\times10^{11}\) |
| 1 | \(3.6000045\times10^{12}\) |
| 2 | \(8.640011232\times10^{13}\) |
| 3 | \(2.07360279936\times10^{15}\) |
| 4 | \(4.976646967296\times10^{16}\) |
| 5 | \(1.19439533187072\times10^{18}\) |

### 6.5 Certified cutoff \(N=46\)

Fix
\[
t_-=\frac1{40}=0.025,\qquad
t_+=\frac7{100}=0.070,\qquad
a=c_\lambda t_-=0.0525.
\]
For \(f_{n,k}=n^{2k}e^{-an^2}\), the consecutive ratio
\[
r_{n,k}=\frac{f_{n+1,k}}{f_{n,k}}
=\left(1+\frac1n\right)^{2k}e^{-a(2n+1)}
\]
is strictly decreasing in \(n\), since
\[
\frac{d}{dn}\log r_{n,k}
=-\frac{2k}{n(n+1)}-2a<0.
\]
Consequently, for every \(k=0,\ldots,5\),
\[
\sum_{n>46}n^{2k}e^{-an^2}
\leq
\frac{47^{2k}e^{-a47^2}}{1-r_{47,k}}.
\]
Outward interval evaluation gives \(r_{47,5}<0.008422\). Since \(r_{47,k}\) increases with \(k\) for \(0\leq k\leq5\), the common ratio bound \(r_{47,k}<0.008422\) holds for all six orders. Using the original differentiated-tail factor \(1+t_+=1.07\), equation (6.5) gives the following outward-rounded bounds:

| \(k\) | Uniform response-jet tail upper bound |
|---:|---:|
| 0 | \(6.966\times10^{-40}\) |
| 1 | \(3.693\times10^{-35}\) |
| 2 | \(1.958\times10^{-30}\) |
| 3 | \(1.038\times10^{-25}\) |
| 4 | \(5.503\times10^{-21}\) |
| 5 | \(2.918\times10^{-16}\) |

More explicitly,
\[
\boxed{
E_{i,k,\alpha}(46;t_-,t_+)
\leq
(1+t_+)C_{k,Q1}
\frac{47^{2k}e^{-c_\lambda t_-47^2}}{1-0.008422}.
}
\tag{6.6}
\]
Thus
\[
\boxed{
\max_{\substack{0\leq k\leq5\\i=L,R\\\alpha\in\Theta}}
E_{i,k,\alpha}(46;0.025,0.070)
<2.918\times10^{-16}<10^{-12}.
}
\tag{6.7}
\]
The same envelope bounds the undifferentiated time-derivative tails through order five.

The exact-rational constant checks, 60-digit outward interval tail evaluation, and independent 100-digit Decimal cross-check are archived in the certify_q1_uniform_modal_spectral_tail_constants source/input/output/provenance bundle.

For the Q1 moving-threshold bracket
\[
t_*(Q1)\subset[0.10460,0.10464],
\]
the same geometric majorant is evaluated with \(t_+=0.12\). It gives
\[
\boxed{
\max_{\substack{0\leq k\leq5\\i=L,R\\\alpha\in\Theta}}
\sup_{\theta\in Q1,\,t\in[0.10460,0.10464]}
\left|\partial_t^k\partial_\alpha R_{i,46}\right|
<3.054\times10^{-16}<10^{-12}.
}
\tag{6.8}
\]

**Current scope.** The finite modal-amplitude and eigenvalue first-derivative intervals through mode 46, the infinite spectral tail, the central response jet, the late compact interval, and the moving-threshold endpoint neighborhood are now combined. In particular,
\[
g_{tt}(t,\theta)<0,\qquad
0.025\leq t<t_*(\theta),\quad\theta\in Q1.
\]
The filtered rates are strictly positive on the compact intervals, the moving threshold is a unique simple root on Q1, and the six-coordinate bound \(M_{1/3}(Q1)\) is certified. The uniform short-time Q1 curvature certificate on \(0<t<0.025\) is supplied by the 169-panel interval cover. The global crossing-count assembly is completed in the companion theorem and acceptance manifest; all 19 manifest checks pass.
