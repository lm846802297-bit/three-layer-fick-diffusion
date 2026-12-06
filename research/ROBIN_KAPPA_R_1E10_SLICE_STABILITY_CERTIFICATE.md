# Explicit local parameter stability on a right-Robin slice

## 1. Theorem

Fix
\[
(D_1,D_2,D_3)=\left(25,\frac14,1\right),\qquad
(w_1,w_2,w_3)=\left(\frac{25}{66},\frac4{33},\frac12\right),
\qquad x_0=\frac12,\qquad \kappa_L=4,
\]
and vary the right Robin coefficient over
\[
\boxed{\kappa_R\in[4-10^{-10},\,4+10^{-10}].}
\]
For the cumulative-capture difference
\[
\Delta_{\kappa_R}(t)=A_L(t;\kappa_R)-A_R(t;\kappa_R),
\]
the number of positive-time zeros is exactly
\[
\boxed{
N_{\rm cross}(\kappa_R)=
\begin{cases}
2,&4-10^{-10}\le\kappa_R<4,\\[1mm]
1,&4\le\kappa_R\le4+10^{-10}.
\end{cases}}
\]
Every positive-time zero is simple. The first zero is uniformly enclosed by
\[
\boxed{0.06410<\tau_1(\kappa_R)<0.06415.}
\]
On the two-crossing side, the second zero satisfies \(t_2>1\).

This is an explicit computer-assisted theorem on a nonzero parameter interval; no maximality claim is made.

## 2. Static imbalance and the bifurcation point

The total branch resistances, including the Robin wall resistance, are
\[
\mathcal R_L
=\frac14+\frac{25/66}{25}+\frac{4/33}{1/4}
=\frac34,\qquad
\mathcal R_R=\frac1{\kappa_R}+\frac12.
\]
Thus
\[
\boxed{
d_\infty(\kappa_R):=\Delta_{\kappa_R}(\infty)
=\frac{\mathcal R_R-\mathcal R_L}
{\mathcal R_L+\mathcal R_R}
=\frac{4-\kappa_R}{4+5\kappa_R}.
}
\]
In particular,
\[
d_\infty>0\quad(\kappa_R<4),\qquad
d_\infty=0\quad(\kappa_R=4),\qquad
d_\infty<0\quad(\kappa_R>4),
\]
and \(d_\infty'(4)=-1/24\ne0\). The static tie is crossed transversely.

The optical lengths are unchanged:
\[
d_L=\frac7{22}<\frac12=d_R.
\]
Hence the early-time capture difference is positive uniformly along the parameter interval.

## 3. One positive lobe of the filtered derivative ratio

Define the physical first-mode filters
\[
G_L=A_L+\frac{A_L'}{\lambda_1(\kappa_R)},\qquad
G_R=A_R+\frac{A_R'}{\lambda_1(\kappa_R)},\qquad
r_{\kappa_R}=\frac{G_R'}{G_L'}.
\]
The exact spectral factorization has the form
\[
r_{\kappa_R}(t)=C_{\kappa_R}
\frac{N_{\kappa_R}(t)}{D_{\kappa_R}(t)},\qquad C_{\kappa_R}>0,
\]
where
\[
N_{\kappa_R}=F_T(h_T-\alpha),\qquad
D_{\kappa_R}=F_X(h_X+\beta)>0,
\]
with \(\alpha=c-a>0\), \(\beta=b-c>0\), and positive tilted suffix CDFs \(F_X,F_T\).

The previously certified independent-wall box
\[
(\kappa_L,\kappa_R)\in[3.99999,4.00001]^2
\]
gives
\[
h_T'(t)<h_X'(t)\le0\qquad(t>0).
\]
The uniform optical saddle bounds establish \((\log r_{\kappa_R})'>0\) for \(0<t\le0.0015\). The signed endpoint contour certificate gives
\[
-0.02217866239229656110187
<N_{\kappa_R}(0.106)
<-0.02217866226117446320752
\]
throughout the parameter interval. Since \(h_T\) is strictly decreasing, this fixes the unique right endpoint of the positive component.

For the remaining finite-time region, set
\[
Q=N_{\kappa_R}'D_{\kappa_R}
-N_{\kappa_R}D_{\kappa_R}'.
\]
Then \(r'=C_{\kappa_R}Q/D_{\kappa_R}^2\). The outward interval calculation establishes:
- \(Q>0\) on the initial increasing region;
- every zero of \(Q\) in the transition region is a strict downward zero;
- \(Q<0\) on the final region.

The certificate covers 715 unique time panels. The first ten time blocks use the full parameter interval (555 panels). The final two blocks use 100 adjacent closed parameter subintervals of width \(2\times10^{-12}\), with 160 time panels per subinterval. This gives 16,555 panel-box checks. All 100 subintervals pass, with no unresolved boxes. The minimum outward shape margin is
\[
\boxed{M_{\min}>0.7787680732382445209845257695.}
\]
Therefore \(r_{\kappa_R}\) has exactly one positive component and one nondegenerate maximum.

## 4. At most two capture zeros, counted with multiplicity

The first-mode identity gives
\[
\frac{d}{dt}\left(e^{\lambda_1t}\Delta_{\kappa_R}(t)\right)
=\lambda_1e^{\lambda_1t}(G_L-G_R),
\]
and
\[
(G_L-G_R)'=G_L'(1-r_{\kappa_R}),\qquad G_L'>0.
\]
The single positive lobe of \(r_{\kappa_R}\) implies that the level equation \(r_{\kappa_R}=1\) has at most two positive solutions, counted with multiplicity.

To include tangencies, put
\[
F=e^{\lambda_1t}\Delta_{\kappa_R},\qquad H=G_L-G_R.
\]
Then \(F(0)=H(0)=0\), \(F'=\lambda_1e^{\lambda_1t}H\), and \(H'=G_L'(1-r_{\kappa_R})\). Generalized Rolle applied twice shows that if the positive zeros of \(\Delta_{\kappa_R}\) have total multiplicity \(M\), then \(r_{\kappa_R}=1\) has at least \(M\) positive solutions counted with multiplicity. Hence
\[
\boxed{M\le2.}
\]

## 5. The first crossing is uniformly simple

The direct cumulative-response contour certificate gives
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
-0.802627913<\Delta_{\kappa_R}'(t)<-0.802321946
\quad(0.064\le t\le0.0642).
\]
Thus the first crossing is unique and simple, with
\[
0.06410<\tau_1(\kappa_R)<0.06415.
\]
A separate contour enclosure gives
\[
-0.0046743537049534637585
<\Delta_{\kappa_R}(0.07)
<-0.0046740612511179882211.
\]
The multiplicity bound \(M\le2\), together with the early-time positive sign and the bracket signs, excludes any earlier zero.

## 6. Uniform late-time monotonicity

The spectral enclosures are
\[
\begin{aligned}
5.85153416379512624417&<\lambda_1<5.85153416388412761674,\\
15.80112306459889284223&<\lambda_2<15.80112306469077280806,\\
20.95679720059563687662&<b=R_1<20.95679720264671509878.
\end{aligned}
\]
The first modal coefficient satisfies
\[
0.08360011797391115027<a_1(\kappa_R)
<0.08360011803950943247.
\]
Half-interval interlacing gives \(\lambda_3\ge b\). For \(n\ge4\), Neumann min--max comparison gives
\[
\lambda_n\ge\frac{\pi^2}{4}(n-1)^2>2.4(n-1)^2.
\]
The normalized eigenfunction trace estimate yields \(|a_n|<15\).

The first-mode contribution to \(\Delta'(1)\) exceeds
\[
0.0014066551392151756348982882495,
\]
while the absolute higher-mode tail is below
\[
0.0000329252938472412341538706564.
\]
Consequently,
\[
\boxed{\Delta_{\kappa_R}'(t)>0\qquad(t\ge1)}
\]
with lower margin
\[
0.0013737298453679344007444175932.
\]
Also,
\[
\boxed{\Delta_{\kappa_R}(1)<-0.0002383132577452562464.}
\]

For \(\kappa_R<4\), the limit \(d_\infty\) is positive. Strict late-time increase from a negative value therefore gives exactly one simple second zero after \(t=1\). For \(\kappa_R\ge4\), the limit is nonpositive, so no late zero exists. The multiplicity bound excludes an additional intermediate zero in either case. This proves the theorem.

## 7. Logarithmic escape of the second crossing

For \(\kappa_R<4\), the late modal expansion is
\[
\Delta_{\kappa_R}(t)
=d_\infty-a_1e^{-\lambda_1t}+O(e^{-\lambda_2t}).
\]
Since
\[
d_\infty=\frac{4-\kappa_R}{24}
+O((4-\kappa_R)^2),
\]
the second zero obeys
\[
\boxed{
t_2(\kappa_R)=
\frac1{\lambda_{1,0}}
\log\left(\frac{24a_{1,0}}{4-\kappa_R}\right)+o(1)
\quad(\kappa_R\uparrow4).
}
\]
The certified baseline intervals are
\[
\lambda_{1,0}^{-1}\in[0.17089535359325675,0.17089535359585606],
\]
\[
24a_{1,0}\in[2.0064028313738676,2.0064028329482264].
\]
The second zero escapes to infinity logarithmically; it is lost at the static tie through the late-time limit.

## 8. Computation and implementation audit

The filtered-ratio certificate uses 40-decimal mpmath interval arithmetic, sixth-order time Taylor enclosures, and analytic contour alias/truncation bounds. The endpoint and crossing certificates use 55 decimal digits; the spectral tail uses 60 digits. All scientific computations were run locally in the ChatGPT Linux environment. No GitHub Actions scientific computation was used, and the previously accepted 112-mode scan was not repeated.

The source routine advances each contour node from one time-panel centre to the next. Its in-place update is intentional: starting from \(z_0\) at \(T_0-\Delta t/2\), each panel multiplies by \(\rho=e^{p\Delta t}\), so panel \(j\) uses \(z_j=z_0\rho^{j+1}\) at \(T_0+(j+1/2)\Delta t\). A separate non-mutating implementation evaluates this explicit formula directly and has independently passed 25 representative parameter subintervals.

## 9. Scope and next extension

The certified interval is
\[
\kappa_R\in[4-10^{-10},4+10^{-10}].
\]
A direct full-box test at radius \(10^{-9}\) becomes inconclusive on the time block \([0.060,0.080]\): the interval shape enclosure straddles zero. This is interval overestimation, not a physical counterexample. Extending the radius requires a signed parameter-response enclosure for the filtered-ratio shape, followed by a second-order remainder bound.

The theorem here is the completed \(10^{-10}\) slice result. The qualitative six-parameter neighborhood theorem remains a separate, broader statement.
