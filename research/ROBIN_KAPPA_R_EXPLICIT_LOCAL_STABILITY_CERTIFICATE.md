# Explicit one-parameter stability certificate near the equal-resistance benchmark

## 1. Theorem

Fix the geometry and left Robin rate at the benchmark:
\[
(D_1,D_2,D_3)=\left(25,\frac14,1\right),\qquad
(w_1,w_2,w_3)=\left(\frac{25}{66},\frac4{33},\frac12\right),
\qquad x_0=\frac12,\qquad \kappa_L=4.
\]
Vary only the right Robin rate over the explicit closed interval
\[
\boxed{\kappa_R\in[4-10^{-12},\,4+10^{-12}].}
\]
Let
\[
\Delta_{\kappa_R}(t)=A_L(t;\kappa_R)-A_R(t;\kappa_R).
\]
Then every positive-time zero of \(\Delta_{\kappa_R}\) is simple, and
\[
\boxed{
N_{\rm cross}(\kappa_R)=
\begin{cases}
2,&4-10^{-12}\le\kappa_R<4,\\[1mm]
1,&4\le\kappa_R\le4+10^{-12}.
\end{cases}}
\]
The first zero is uniformly enclosed by
\[
\boxed{0.06410<\tau_1(\kappa_R)<0.06415.}
\]
When \(\kappa_R<4\), the second zero satisfies \(t_2>1\).

This is an explicit computer-assisted theorem on a nonzero one-dimensional parameter interval. The interval is certified, not asserted to be maximal.

## 2. Static splitting probability gives the bifurcation surface

The branch resistances, including the Robin wall resistance, are
\[
\mathcal R_L
=\frac14+\frac{25/66}{25}+\frac{4/33}{1/4}
=\frac34,
\qquad
\mathcal R_R=\frac1{\kappa_R}+\frac12.
\]
The zero-frequency capture difference is therefore
\[
\boxed{
d_\infty(\kappa_R)
:=\Delta_{\kappa_R}(\infty)
=\frac{\mathcal R_R-\mathcal R_L}
{\mathcal R_L+\mathcal R_R}
=\frac{4-\kappa_R}{4+5\kappa_R}.
}
\]
Hence \(d_\infty>0\) for \(\kappa_R<4\), \(d_\infty=0\) at the benchmark, and \(d_\infty<0\) for \(\kappa_R>4\). The static-tie point is a regular crossing of this parameter path because
\[
d_\infty'(4)=-\frac1{24}\ne0.
\]

The optical lengths are unchanged along this path:
\[
d_L=\frac7{22}<\frac12=d_R.
\]
The strict optical gap gives the early-time sign
\[
\Delta_{\kappa_R}(t)>0
\qquad (t\downarrow0)
\]
uniformly on the interval.

## 3. The filtered derivative ratio has one positive lobe and one peak

Let \(a=L_1\), \(b=R_1\), and \(c=\lambda_2\) denote the first left half-eigenvalue, the first right half-eigenvalue, and the second full eigenvalue, respectively. The exact filtered-ratio factorization is
\[
r_{\kappa_R}(t)
=C_{\kappa_R}
\frac{N_{\kappa_R}(t)}{D_{\kappa_R}(t)},
\qquad C_{\kappa_R}>0,
\]
where
\[
N_{\kappa_R}=f_T-(c-a)F_T
=F_T(h_T-\alpha),\qquad \alpha=c-a>0,
\]
and
\[
D_{\kappa_R}=f_X+(b-c)F_X
=F_X(h_X+\beta),\qquad \beta=b-c>0.
\]
Here \(F_X,F_T\) are the tilted suffix CDFs, \(f_X,f_T\) their densities, and \(h_X=(\log F_X)'\), \(h_T=(\log F_T)'\). In particular \(D_{\kappa_R}>0\).

The previously certified independent-wall box in commit `7d89cbc8ea1d78e18eb04c80cbc24e3fdac3d496` (see `research/REVERSED_HAZARD_UNIFORM_WALL_BOX.md`, blob `89dcf366f05eec0d19949096f4a035fb77764327`)
\[
(\kappa_L,\kappa_R)\in[3.99999,4.00001]^2
\]
establishes \(h_T'<h_X'\le0\) for every \(t>0\), and includes the present one-parameter interval. Thus \(h_T\) is strictly decreasing from \(+\infty\) to \(0\). The signed-response contour enclosure gives
\[
N_{\kappa_R}(0.106)<0
\]
throughout the interval. Consequently \(N_{\kappa_R}\) has exactly one zero \(t_\star(\kappa_R)<0.106\); the positive component of \(r_{\kappa_R}\) is \((0,t_\star)\).

### 3.1 Uniform analytic control at the origin

The reused uniform wall-box proof gives the saddle representation
\[
F_W(t)=C_W e^{ct-d_W^2/(4t)}t^{-1/2}J_W(t),
\qquad d_X=\frac7{22},\quad d_T=\frac12,
\]
and the explicit bounds
\[
\left|\frac{J_W'}{J_W}\right|<\frac{40}{x_Wt}
=\frac{80}{d_W},\qquad
\left|\frac{J_W''}{J_W}\right|<\frac{270}{x_Wt^2}
=\frac{540}{d_Wt},
\qquad x_W=\frac{d_W}{2t}.
\]
Since \(a>14.23\), these imply, for \(0<t\le0.0015\),
\[
h_T-h_X>
\frac{d_T^2-d_X^2}{4t^2}
-\frac{80}{d_T}-\frac{80}{d_X}
>\frac{0.037}{t^2}-412,
\]
\[
h_T-\alpha
=a+\frac{d_T^2}{4t^2}-\frac1{2t}
+\frac{J_T'}{J_T}
>\frac{0.06}{t^2},
\]
and
\[
h_T'
=-\frac{d_T^2}{2t^3}+\frac1{2t^2}
+(\log J_T)''
>-\frac{0.128}{t^3}.
\]
The last two inequalities follow by substituting \(d_T=1/2\) and the displayed uniform bounds; after multiplication by the corresponding powers of \(t\), their lower margins are positive at \(t=0.0015\) and increase towards the origin. The wall-box bounds were proved for independent rates in \([3.99999,4.00001]^2\), which contains the present slice.
Since
\[
(\log r_{\kappa_R})'
=h_T-h_X+\frac{h_T'}{h_T-\alpha}
-\frac{h_X'}{h_X+\beta}
\]
and \(h_X'\le0\), it follows that
\[
(\log r_{\kappa_R})'
>
\frac{0.037}{t^2}-412-\frac{0.128}{0.06t}>0
\qquad (0<t\le0.0015).
\]
The final lower bound is positive at \(t=0.0015\) and increases as \(t\downarrow0\). Thus \(r_{\kappa_R}\) starts at zero and increases strictly.

### 3.2 Outward interval enclosure on the remaining time interval

For
\[
Q(t)=N_{\kappa_R}'(t)D_{\kappa_R}(t)
-N_{\kappa_R}(t)D_{\kappa_R}'(t),
\]
we have \(r'=C_{\kappa_R}Q/D_{\kappa_R}^2\). The exact contour integrals for \(N,D_{\kappa_R}\) and their first two time derivatives were enclosed on 715 closed time panels, with the full parameter interval included in the transfer factors. The time Taylor degree is six; contour aliasing and truncation are bounded analytically.

The 12 contiguous blocks establish:
- \(N>0\) and \(Q>0\) from \(0.0015\) through \(0.030\);
- \(N>0\) and \(Q'<0\) at every zero of \(Q\) on \([0.030,0.039]\);
- \(Q<0\) on \([0.039,0.106]\).

The smallest outward shape margin over all panels is
\[
M_{\min}>0.77876807458.
\]
The endpoint enclosure \(N(0.106)<0\), together with strict decrease of \(h_T\), gives \(N<0\) for every \(t\ge0.106\). Hence \(r_{\kappa_R}\) has exactly one positive component, with one nondegenerate maximum, and is negative after that component.

## 4. At most two physical crossings

Define the physical first-mode filters
\[
G_L=A_L+\frac{A_L'}{\lambda_1},\qquad
G_R=A_R+\frac{A_R'}{\lambda_1},
\]
where \(\lambda_1\) is the first full eigenvalue of the perturbed system. Then
\[
\frac{d}{dt}\!\left(e^{\lambda_1t}\Delta_{\kappa_R}(t)\right)
=\lambda_1e^{\lambda_1t}(G_L-G_R),
\]
and
\[
(G_L-G_R)'=G_L'(1-r_{\kappa_R}).
\]
The denominator certificate gives \(G_L'>0\). Since \(r_{\kappa_R}\) has one positive lobe with a single maximum and is negative afterwards, the level equation \(r_{\kappa_R}=1\) has at most two positive-time solutions.

If \(\Delta_{\kappa_R}\) had \(m\) distinct positive-time zeros, the first-mode identity and two applications of Rolle's theorem, using \(G_L(0)=G_R(0)=0\), would force at least \(m\) positive solutions of \(r_{\kappa_R}=1\). Therefore
\[
\boxed{N_{\rm cross}(\kappa_R)\le2.}
\]

## 5. The first crossing is uniformly simple

The direct cumulative-response contour enclosure gives
\[
\Delta_{\kappa_R}(t)>0
\quad\text{on }[0.06405,0.06410],
\]
\[
\Delta_{\kappa_R}(t)<0
\quad\text{on }[0.06415,0.06420],
\]
and
\[
-0.802618<\Delta_{\kappa_R}'(t)<-0.802333
\quad\text{for }0.064\le t\le0.0642.
\]
Thus there is exactly one simple first crossing in
\[
0.06410<\tau_1(\kappa_R)<0.06415.
\]
A separate point enclosure gives
\[
-0.004674208940305
<\Delta_{\kappa_R}(0.07)
<-0.004674206015766.
\]

## 6. Uniform late-time monotonicity and the second crossing

The first eigenvalue and first modal coefficient satisfy
\[
5.8515341638391819<\lambda_1<5.8515341638400720,
\]
\[
0.08360011800638229<a_1<0.08360011800703829.
\]
The second full eigenvalue is enclosed by
\[
\lambda_2>15.80112306464437.
\]
The half-interval interlacing gives \(\lambda_3\ge b=R_1\), with
\[
b>20.95679720078023.
\]
For \(n\ge4\), Neumann min--max comparison with \(D_{\min}=1/4\) gives
\[
\lambda_n\ge\frac{\pi^2}{4}(n-1)^2>2.4(n-1)^2.
\]
For \(L^2\)-normalized eigenfunctions, the one-dimensional trace estimate gives
\[
\|\phi_n\|_\infty^2\le1+4\sqrt{\lambda_n},
\qquad
|a_n|\le\frac{4+\kappa_R}{\lambda_n}
(1+4\sqrt{\lambda_n})<15. Consequently the first-mode contribution to \(\Delta'(1)\) exceeds \(0.0014066551398\), while the absolute higher-mode tail is below \(0.00003292529385\). Therefore
\[
\boxed{\Delta_{\kappa_R}'(t)>0\qquad(t\ge1)}
\]
with a certified lower margin \(0.0013737298459\) at \(t=1\). The same modal estimate gives
\[
\boxed{\Delta_{\kappa_R}(1)<-0.0002383132619.}
\]

If \(\kappa_R<4\), then \(d_\infty>0\). Since \(\Delta(1)<0\) and \(\Delta\) increases strictly to \(d_\infty\), there is exactly one simple second crossing after \(t=1\). The at-most-two theorem excludes further crossings.

If \(\kappa_R\ge4\), then \(d_\infty\le0\). Strict increase from the negative value \(\Delta(1)\) to a nonpositive limit excludes a late crossing. A second crossing between \(0.07\) and \(1\) would require two additional crossings to return to the negative value at \(t=1\), contradicting the at-most-two theorem. Thus only the first crossing remains.

This proves the stated one-/two-crossing classification.

## 7. Logarithmic escape of the second crossing

For \(\kappa_R<4\), write \(\delta_\kappa=4-\kappa_R>0\). The static imbalance satisfies
\[
d_\infty=\frac{\delta_\kappa}{24}+O(\delta_\kappa^2).
\]
The late modal expansion
\[
\Delta_{\kappa_R}(t)
=d_\infty-a_1e^{-\lambda_1t}
+O(e^{-\lambda_2t})
\]
therefore gives
\[
\boxed{
t_2(\kappa_R)
=\frac1{\lambda_{1,0}}
\log\!\left(\frac{24a_{1,0}}{4-\kappa_R}\right)+o(1)
\qquad(\kappa_R\uparrow4).
}
\]
The certified constants are
\[
\lambda_{1,0}^{-1}\in[0.1708953535945434,\,0.1708953535945695],
\]
\[
24a_{1,0}\in[2.0064028321531751,\,2.0064028321689189].
\]
The second crossing is lost at infinite time, rather than by a finite-time tangency.

## 8. Reproducibility and scope

The six source files, input JSON, native interval outputs, source SHA-256 hashes, Git blob hashes, Python/MPMath versions, CPU model, and memory record are stored alongside this note in ROBIN_KAPPA_R_EXPLICIT_SLICE_PROVENANCE.json.

The filtered-ratio calculation uses 40-decimal interval arithmetic, 715 contiguous time panels, sixth-order time Taylor enclosures, and analytic contour alias/truncation bounds. The endpoint and crossing calculations use 55-decimal interval arithmetic; the late spectral tail uses 60 decimal digits. The calculations were executed locally in the ChatGPT Linux environment, not by GitHub Actions.

This result is a certified one-dimensional slice. It does not quantify a six-dimensional radius or assert a maximal interval in \(\kappa_R\). The broader qualitative six-parameter neighborhood theorem remains a separate result.


## 10. Sharpened first-crossing enclosure from the local-time sensitivity theorem

The uniform slope certificate in Section 5 and the exact benchmark bracket in the separate one-crossing theorem can be combined with the analytic bound
\[
|\partial_{\kappa_R}\Delta(t;\kappa_R)|
\le\frac{2}{e\kappa_R}.
\]
On the full interval \([4-10^{-12},4+10^{-12}]\), the first crossing lies in \([0.064,0.0642]\) and
\[
|\partial_t\Delta(\tau_1(\kappa_R);\kappa_R)|>0.802333.
\]
The implicit-function theorem therefore gives
\[
|\tau_1'(\kappa_R)|
\le
\frac{2}{e(4-10^{-12})(0.802333)}
<0.229257.
\]
Combining this with
\[
0.06411105444155<\tau_1(4)<0.06411105444156
\]
gives the sharper uniform enclosure
\[
\boxed{
0.064111054441320
<
\tau_1(\kappa_R)
<
0.064111054441790
}
\]
for every \(\kappa_R\in[4-10^{-12},4+10^{-12}]\). Endpoints are rounded outward.

This is an analytic post-processing of the already archived slope and baseline-root certificates. It requires no new spectral root, residue, contour panel, or parameter scan. The full local-time Taylor and root-stability derivation is in ROBIN_LOCAL_TIME_TAYLOR_AND_CROSSING_STABILITY_THEOREM.md.
