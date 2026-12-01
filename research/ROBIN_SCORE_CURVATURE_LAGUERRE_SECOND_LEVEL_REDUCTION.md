# Robin score curvature: second-level Laguerre reduction

## 1. The remaining scalar inequality

On the interval where
\[
q_X'(t)<0,\qquad q_X''(t)>0,
\]
the conditional Stein reduction showed that the auxiliary function
\[
D_{t,\theta}(u)
=q_X''(u)+2[q_X(u)-q_\theta(t)]q_X'(u)
\]
has a unique zero if
\[
\left(\frac{q_X''}{-2q_X'}\right)'>q_X'.
\tag{1.1}
\]
This section turns (1.1) into a standard higher-order log-concavity problem.

Put
\[
A_X=-q_X'>0,\qquad
B_X=\frac{q_X''}{-2q_X'}=-\frac12(\log A_X)'.
\]
Then
\[
B_X'-q_X'
=-\frac12\left[(\log A_X)''-2A_X\right].
\]
Since \(q_X=(\log f_X)'\), define the first Laguerre expression
\[
\boxed{
T_X(t)=f_X'(t)^2-f_X(t)f_X''(t)
=f_X(t)^2A_X(t)>0.
}
\tag{1.2}
\]
The identity
\[
\log T_X=2\log f_X+\log A_X
\]
gives
\[
\boxed{
B_X'-q_X'
=-\frac12(\log T_X)''.
}
\tag{1.3}
\]
Equivalently, with
\[
\boxed{
P_X(t)=q_X''(t)^2-q_X'(t)q_X'''(t)-2q_X'(t)^3,
}
\tag{1.4}
\]
we have
\[
\boxed{
B_X'-q_X'=\frac{P_X}{2q_X'^2},
\qquad
(\log T_X)''=-\frac{P_X}{q_X'^2}.
}
\tag{1.5}
\]
Thus the required strict inequality is exactly
\[
\boxed{P_X(t)>0}
\tag{1.6}
\]
or, equivalently, strict log-concavity of \(T_X\) on the interval \(q_X'<0\).

This is a second-level Laguerre inequality: \(T_X\) is the first Laguerre expression of \(f_X\), and the new condition asks that this first Laguerre expression be strictly log-concave.

## 2. A Hankel determinant identity

Write the full Robin spectral expansion as
\[
f_X(t)=\sum_{j\ge2}b_j e^{-\eta_jt},
\]
where the residues \(b_j\) are signed. Define
\[
\mathcal H_3(t)=
\det\begin{pmatrix}
f_X&f_X'&f_X''\\
f_X'&f_X''&f_X'''\\
f_X''&f_X'''&f_X''''
\end{pmatrix}.
\tag{2.1}
\]
Expanding the determinant gives
\[
\begin{aligned}
\mathcal H_3={}&
f_Xf_X''f_X''''-f_X(f_X''')^2
-(f_X')^2f_X''''\\
&+2f_X'f_X''f_X'''-(f_X'')^3.
\end{aligned}
\tag{2.2}
\]
Direct differentiation of \(T_X=f_X'^2-f_Xf_X''\) gives
\[
T_X'=f_X'f_X''-f_Xf_X''',
\qquad
T_X''=(f_X'')^2-f_Xf_X''''.
\]
Consequently,
\[
\boxed{
T_XT_X''-(T_X')^2=f_X\mathcal H_3.
}
\tag{2.3}
\]
Combining (1.2), (1.5), and (2.3),
\[
\boxed{
\mathcal H_3(t)=-f_X(t)^3P_X(t).
}
\tag{2.4}
\]
The target is therefore the strict Hankel-determinant inequality
\[
\boxed{\mathcal H_3(t)<0.}
\tag{2.5}
\]

There is also an exact triple-spectral representation. For every finite truncation, Cauchy--Binet gives
\[
\mathcal H_3(t)=
\sum_{2\le i<j<k}
b_ib_jb_k
(\eta_j-\eta_i)^2
(\eta_k-\eta_i)^2
(\eta_k-\eta_j)^2
e^{-(\eta_i+\eta_j+\eta_k)t}.
\tag{2.6}
\]
The full identity follows on compact subsets of \(t>0\) by the existing differentiated spectral convergence and Gaussian tail bounds. The Vandermonde factor is nonnegative; all sign information is in the products \(b_ib_jb_k\). Since the Robin residues are signed, the proof must control the grouped triple sum rather than infer its sign term by term.

## 3. Endpoint signs

The optical transfer-matrix asymptotic is
\[
f_X(t)\sim C_Xt^{-5/2}e^{-\beta_X/t},
\qquad
\beta_X=\frac{d_X^2}{4}=\frac{49}{1936}.
\]
It follows that
\[
\begin{aligned}
q_X(t)&=\frac{\beta_X}{t^2}-\frac{5}{2t}+O(1),\\
q_X'(t)&=-\frac{2\beta_X}{t^3}+\frac{5}{2t^2}+O(t^{-1}),\\
q_X''(t)&=\frac{6\beta_X}{t^4}-\frac5{t^3}+O(t^{-2}),\\
q_X'''(t)&=-\frac{24\beta_X}{t^5}+\frac{15}{t^4}+O(t^{-3}).
\end{aligned}
\]
Substitution in (1.4) gives
\[
\boxed{
P_X(t)=\frac{16\beta_X^3}{t^9}+O(t^{-8})>0
\quad(t\downarrow0).
}
\tag{3.1}
\]
Thus the desired inequality holds in a sufficiently short optical interval.

Let \(t_c\) be the unique zero of \(q_X'\) on the decreasing-score branch. The existing middle-time score-curvature certificate gives \(q_X''>0\) through the bracket containing \(t_c\). At the zero,
\[
\boxed{P_X(t_c)=q_X''(t_c)^2>0.}
\tag{3.2}
\]
By continuity, the target also holds in a neighborhood of \(t_c\). The only nontrivial region is therefore a compact interval strictly between the optical endpoint and the score minimum.

## 4. Consequence for the zero of D

Let \(\mu=q_\theta(t)\), and suppose \(q_X'<0\), \(q_X''>0\) on \((0,t]\). Then \(q_X\) is strictly decreasing and there is a unique \(u_\mu\in(0,t)\) such that
\[
q_X(u_\mu)=\mu.
\]
With
\[
G_{t,\theta}(u)
=q_X(u)-\mu-\frac{q_X''(u)}{-2q_X'(u)},
\]
the exact identity is
\[
\boxed{
D_{t,\theta}(u)=2[-q_X'(u)]\,[-G_{t,\theta}(u)].
}
\tag{4.1}
\]
Differentiating and using (1.5),
\[
\boxed{
G_{t,\theta}'(u)
=q_X'(u)-B_X'(u)
=-\frac{P_X(u)}{2q_X'(u)^2}.
}
\tag{4.2}
\]
If \(P_X>0\), then \(G_{t,\theta}\) is strictly decreasing. At the optical endpoint,
\[
G_{t,\theta}(u)\sim
\frac{\beta_X}{u^2}-\frac{3}{2u}\longrightarrow+\infty,
\]
whereas
\[
G_{t,\theta}(u_\mu)
=-\frac{q_X''(u_\mu)}{-2q_X'(u_\mu)}<0.
\]
Therefore \(G\) has exactly one zero, and hence
\[
\boxed{
D_{t,\theta}\text{ has exactly one zero in }(0,u_\mu).
}
\tag{4.3}
\]
This uniqueness statement is uniform in the interpolation parameter: the required shape inequality \(P_X>0\) depends only on the base Robin density \(f_X\).

## 5. Reusable literature and the Robin-specific adaptation

A directly analogous problem was studied by M. Planat and P. Solé, “Second-Level Concavity of the Riemann \(\Xi\) Kernel,” arXiv:2608.19160 (2026). They prove strict log-concavity of a first Laguerre expression \(f'^2-ff''\) for the Jacobi-theta kernel. Their proof combines:

1. a local Taylor certificate near the optical/modular endpoint;
2. a leading-term plus exponentially small tail decomposition with derivative bounds;
3. a compact interval argument using directed intervals;
4. a model-specific differential-system argument for the remaining tail.

The theorem is specific to the theta kernel; its Jacobi differential equation and elliptic phase-space identities do not transfer to the Robin density. The useful reusable structure is the first-Laguerre reduction and the leading-path/tail separation.

For the Robin model, the corresponding decomposition is already available:
\[
f_X(t)=K_Xe^{ct}g_q(t)[1+w(t)],
\]
where \(g_q\) is the leading optical path and \(w\) contains the finite transfer-matrix corrections and all reflected paths. The natural adaptation is to control the fourth derivative of \(\log(1+w)\) and propagate the strict positivity of \(P_X\) from the leading optical term.

Reference: [Planat and Solé, arXiv:2608.19160](https://arxiv.org/abs/2608.19160).

## 6. Existing diagnostic and proof status

The archived exploratory file robin_score_D_shape_exploration_output.txt evaluates \(P_X\) on 5,000 points using 101 spectral modes. It reports
\[
1.3778587877\times10^{10}
\lesssim P_X(t)
\lesssim 5.1005874254\times10^{21}
\]
over its sampled region \(q_X'<0\), with the smallest sampled value near \(t=0.0230992\). This is a candidate map only: the scan uses neither outward interval arithmetic nor an infinite-tail enclosure.

The rigorous middle-time machinery already exists in robin_score_qpp_middle_interval_certificate.py: it encloses 82 global roots, 79 exact residues, and the Gaussian infinite tail, and uses common-centre Taylor boxes with derivatives through order 12. The same root/residue infrastructure can evaluate (2.2), which requires \(f_X,\ldots,f_X''''\), without introducing any new spectral roots.

## 7. Fixed acceptance criteria

The proof of \(P_X>0\) on the full decreasing-score interval is accepted when these three checks pass:

1. **Optical interval:** extend the existing transfer-matrix/reflection estimate by one derivative and prove \(P_X>0\) on \(0<t\le0.0015\).
2. **Compact middle interval:** use the existing root and residue enclosures, the analytic infinite tail, and common-centre Taylor boxes to prove \(\mathcal H_3<0\) on \(0.0015\le t\le0.0231\). The certificate must retain correlations among \(f_X,\ldots,f_X''''\).
3. **Domain:** combine the existing \(q_X''>0\) certificate and late \(q_X'>0\) certificate to isolate the unique \(t_c\) with \(q_X'(t_c)=0\), so the target interval is exactly \(0<t<t_c\).

No finite-mode sign inference or point-grid scan is accepted as the proof. No spectrum recomputation is required; the existing characteristic roots, residues, and Gaussian tail bounds are the input.

## 8. Current conclusion

The scalar inequality governing the zero of \(D_{t,\theta}\) has been identified with strict log-concavity of the first Laguerre expression \(T_X=f_X'^2-f_Xf_X''\), and with a single signed third-order spectral determinant. Its optical and score-minimum endpoint signs are established asymptotically. The compact interval [0.0015,0.0231] has now been certified by the outward-rounded third-Hankel determinant computation in Section 11. The remaining interval for this criterion is the optical segment (0,0.0015], where the fourth-order reflected-path remainder is still open.

Once \(P_X>0\) is established, the unique zero of \(D_{t,\theta}\) follows analytically from (4.1)--(4.3); the remaining conditional step is to locate the Green-factor zero and compare the two signed areas in the one-dimensional integral for \(q_\theta''\).


## 9. Explicit optical proof for the leading transfer-matrix path

The leading optical factor is
\[
g_q(t)=\frac{D-2t}{4\sqrt\pi\,t^{5/2}}e^{-D/(4t)},
\qquad D=\frac{49}{484}.
\]
Its score and negative score derivative are
\[
q_0(t)=-\frac2{D-2t}-\frac5{2t}+\frac{D}{4t^2},
\]
\[
A_0(t)=-q_0'(t)
=\frac4{(D-2t)^2}-\frac5{2t^2}+\frac{D}{2t^3}.
\]
Factor
\[
A_0(t)=\frac{D}{2t^3}a(t),\qquad
a(t)=1-\frac{5t}{D}+\frac{8t^3}{D(D-2t)^2}.
\]
For \(0<t\le t_0=0.0015\), the elementary bounds
\[
D>0.101,\qquad D-2t>0.098
\]
give, on writing \(r(t)=8t^3/[D(D-2t)^2]\),
\[
0<r'(t)<0.06,\qquad 0<r''(t)<80.
\]
Consequently
\[
0.925<a(t)<1,\qquad a'(t)<-48.9,\qquad 0<a''(t)<80.
\]
It follows that
\[
(\log a)''=\frac{a''}{a}-\left(\frac{a'}a\right)^2<0.
\]
Since \(T_0=g_q^2A_0\),
\[
\begin{aligned}
(\log T_0)''
&=2q_0'+(\log A_0)''\\
&=-\frac{D}{t^3}+\frac8{t^2}
-\frac8{(D-2t)^2}+(\log a)''\\
&<-\frac{D}{t^3}+\frac8{t^2}<0,
\end{aligned}
\]
where the last inequality uses \(8t<D\) on this interval. Thus the leading optical path already has strict second-level Laguerre concavity throughout \(0<t\le0.0015\), with a large explicit margin.

For the full density write
\[
f_X(t)=K_Xe^{ct}g_q(t)[1+w(t)],
\qquad \ell(t)=\log[1+w(t)].
\]
Then
\[
\boxed{
(\log T_X)''
=(\log T_0)''
+2\ell''
+\left[\log\left(1-\frac{\ell''}{A_0}\right)\right]''.
}
\tag{9.1}
\]
The factor \(e^{ct}\) disappears after two derivatives. Equation (9.1) isolates the only remaining optical estimate: bound the correction terms using \(w,w',w'',w''',w''''\), including the fourth differentiated reflected-path remainder. The existing short-time derivation already controls the first three derivatives; the fourth derivative is the precise extension required for this criterion.

## 10. Refined compact-interval strategy

The middle-time target can be certified directly through the Hankel determinant \(\mathcal H_3\), rather than by separately enclosing the ratios in \(P_X\). The existing certificate already supplies:

- 82 global characteristic-root enclosures with Sturm--Prüfer indexing;
- 79 exact residue intervals;
- an analytic Gaussian tail;
- common-centre Taylor models and derivative tail bounds through order 12.

The determinant (2.2) requires density derivatives only through fourth order. A common-centre Taylor model for its five products can therefore reuse the existing root/residue dependency. The acceptance condition is a strict negative upper enclosure for \(\mathcal H_3\) on every box in \([0.0015,0.0231]\). This preserves the correlations among \(f_X,\ldots,f_X''''\) and is preferable to independent interval evaluation of \(q_X',q_X'',q_X'''\).

The existing 5,000-point exploration places the smallest sampled \(P_X\) near the simple score minimum, where (3.2) predicts a robust positive endpoint value. The compact certificate should therefore retain a comfortable margin if the Taylor boxes are centred on the same interval partition as the existing \(q_X''\) certificate.


## 11. Compact-interval Hankel determinant certificate: PASS

The third Hankel determinant was certified directly, using the same 82 interval-enclosed characteristic roots, 79 residue intervals, and analytic Gaussian spectral tail as the existing \(q_X''\) certificate. No new spectrum was computed.

The target is
\[
\mathcal H_3
=f_Xf_X''f_X''''-f_X(f_X''')^2-(f_X')^2f_X''''
+2f_X'f_X''f_X'''-(f_X'')^3.
\]
The exact identity
\[
\boxed{\mathcal H_3=-f_X^3P_X,\qquad
P_X=(q_X'')^2-q_X'q_X'''-2(q_X')^3}
\]
reduces the second-level Laguerre condition to \(\mathcal H_3<0\).

The interval computation used a degree-8 common-centre Taylor model over 2161 contiguous boxes on \([0.0015,0.0231]\), with maximum box width below \(10^{-5}\). The uniform ninth-derivative bound was
\[
|\mathcal H_3^{(9)}(t)|
\le 9.8174027234372864\times10^{64},
\]
and the maximum Taylor remainder was
\[
5.2620439520383612\times10^{11}.
\]

All 2161 boxes passed. The largest upper endpoint among every outward enclosure was
\[
\boxed{
\sup_{\text{all boxes}}\overline{\mathcal H_3}
\le-5.147990308014475\times10^{13}<0.
}
\]
Consequently,
\[
\boxed{
P_X(t)>0,\qquad 0.0015\le t\le0.0231.
}
\]

This closes the compact-interval part of the scalar condition \(B_X'>q_X'\). In particular, on the portion where \(q_X'<0\),
\[
G_{t,\theta}'(u)
=-\frac{P_X(u)}{2q_X'(u)^2}<0.
\]
The resulting monotonicity is independent of \(\theta\), because \(P_X\) depends only on the base density \(f_X\).

Reproducibility artifacts:

- Source: [robin_score_hankel3_certificate.py](robin_score_hankel3_certificate.py)
- Frozen inputs: [robin_score_hankel3_certificate_input.json](robin_score_hankel3_certificate_input.json)
- Native output: [robin_score_hankel3_certificate_output.txt](robin_score_hankel3_certificate_output.txt)
- Provenance: [robin_score_hankel3_certificate_provenance.json](robin_score_hankel3_certificate_provenance.json)

The short-time interval \(0<t\le0.0015\) remains open for \(P_X\): it requires a fourth-order differentiated reflected-path remainder. The already derived leading optical path has strict second-level Laguerre concavity there, but the complete reflected correction has not yet been certified.


## 12. Full optical interval and unique zero of the conditional \(D\)-kernel

The fourth-order transfer-matrix extension in
[ROBIN_SCORE_THIRD_CUMULANT_SHORT_TIME_ANALYTIC.md](ROBIN_SCORE_THIRD_CUMULANT_SHORT_TIME_ANALYTIC.md)
proves
\[
P_X(t)>0,\qquad 0<t\le0.0015.
\]
Together with the 2161-box Hankel certificate in Section 11, this gives
\[
\boxed{P_X(t)>0,\qquad 0<t\le0.0231.}
\tag{12.1}
\]

The same optical bounds give \(q_X'<0\) and \(q_X''>0\) on
\((0,0.0015]\). The middle-time certificate gives \(q_X''>0\) on
\([0.0015,0.0231]\). The existing late-time \(q_X'\) bridge gives
\(q_X'(0.0231)>0\). Hence \(q_X'\) is strictly increasing on
\((0,0.0231]\), starts negative, and has exactly one zero \(t_c\) in
\((0.0015,0.0231)\). In particular,
\[
q_X'<0,\qquad q_X''>0,\qquad P_X>0
\quad\text{on }(0,t_c).
\tag{12.2}
\]

Now fix any \(t\le t_c\), and put \(\mu=q_\theta(t)\). The conditional score identity gives
\[
\mu=\mathbb E_{\pi^0_{t,\theta}}q_X(U).
\]
Because \(q_X\) is strictly decreasing on \((0,t)\), there is a unique
\(u_\mu\in(0,t)\) satisfying \(q_X(u_\mu)=\mu\).

Recall
\[
B_X(u)=\frac{q_X''(u)}{-2q_X'(u)},\qquad
G_{t,\theta}(u)=q_X(u)-\mu-B_X(u).
\]
The exact identity from Section 4 is
\[
G_{t,\theta}'(u)
=-\frac{P_X(u)}{2q_X'(u)^2}<0.
\]
At the optical endpoint,
\[
G_{t,\theta}(u)\sim
\frac{\beta_X}{u^2}-\frac{3}{2u}\longrightarrow+\infty,
\]
while at \(u_\mu\),
\[
G_{t,\theta}(u_\mu)
=-B_X(u_\mu)<0.
\]
Therefore \(G_{t,\theta}\) has exactly one zero in \((0,u_\mu)\).
Since
\[
D_{t,\theta}(u)=2q_X'(u)G_{t,\theta}(u),
\]
we obtain the uniform-in-\(\theta\) result
\[
\boxed{
D_{t,\theta}\text{ has exactly one zero, changing from negative to positive,}
\quad 0<t\le t_c.
}
\tag{12.3}
\]

This completes the unique-zero theorem for the \(D\)-factor in the conditional
Stein integral. The remaining positivity problem is now concentrated in the
Green factor \(H_{t,\theta}\) and the signed-area comparison
\[
q_\theta''(t)=\int_0^tH_{t,\theta}(u)D_{t,\theta}(u)\,du>0.
\]
In particular, the next task is to locate the zero of \(H_{t,\theta}\) relative
to the now uniquely determined zero of \(D_{t,\theta}\), then certify the
positive-area margin. No further work on the \(D\)-zero uniqueness is needed
unless a new error or counterexample is found.
