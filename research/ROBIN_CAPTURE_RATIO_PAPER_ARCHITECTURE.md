# Paper architecture: strict log-concavity of the derivative-response ratio

## 1. Paper scope

**Working title:** *Strict Log-Concavity of a Derivative-Response Ratio in a Three-Layer Fick–Robin System*

The paper proves a strict shape theorem for the derivative-response ratio
\[
r(t)=\frac{G_R'(t)}{G_L'(t)}
\]
in the fixed equal-resistance three-layer Fick–Robin benchmark
\[
\kappa=4,\qquad
(w_1,w_2,w_3)=\left(\frac{25}{66},\frac4{33},\frac12\right),
\qquad
(D_1,D_2,D_3)=\left(25,\frac14,1\right).
\]
The source is at \(x_0=1/2\). The layer resistances are equal:
\[
\frac{w_1}{D_1}+\frac{w_2}{D_2}
=\frac1{66}+\frac{32}{66}
=\frac12
=\frac{w_3}{D_3}.
\]

This is the \(\kappa=4\) response-ratio project. It is kept as a separate paper from the \(\kappa=13/2\) cumulative-capture-difference / late-triple project and from the natural-scale Robin manuscript.

## 2. Physical observable and exact factorization

Let \(F_L,F_R\) denote the normalized cumulative capture responses, and define the transformed responses
\[
G_L(t)=F_L(t)+\frac{F_L'(t)}{\lambda_1},
\qquad
G_R(t)=F_R(t)+\frac{F_R'(t)}{\lambda_1}.
\]
The observable studied here is the derivative-response ratio
\[
\boxed{r(t)=\frac{G_R'(t)}{G_L'(t)}.}
\]
The response derivatives admit exact convolution representations. Set
\[
a=L_1,\qquad c=\lambda_2,\qquad b=R_1,
\qquad a<c<b,
\]
\[
\alpha=c-a,\qquad \beta=b-c.
\]
For the spectral product factors
\[
K(s)=\prod_{i\ge2}\frac{1+s/R_i}{1+s/\lambda_{i+1}},
\qquad
\widehat\nu(s)=\prod_{i\ge2}\frac{1+s/L_i}{1+s/R_i},
\]
write
\[
M_X=K(-c),\qquad M_Z=\widehat\nu(-c).
\]
The exponentially tilted variables satisfy
\[
dP_{X_c}(x)=\frac{e^{cx}}{M_X}\,dP_X(x),
\qquad
dP_{Z_c}(z)=\frac{e^{cz}}{M_Z}\,dP_Z(z),
\qquad T=X_c+Z_c.
\]
Let \(F_X,F_T\) be the CDFs of \(X_c,T\), with densities \(f_X,f_T\), and define their reverse-hazard functions
\[
h_X=\frac{F_X'}{F_X},\qquad h_T=\frac{F_T'}{F_T}.
\]
The exact transfer identities are
\[
k(t)=M_Xe^{-ct}F_X(t),\qquad
(\nu*k)(t)=M_XM_Ze^{-ct}F_T(t),
\]
and
\[
G_L'(t)=\frac{c}{b}\,[k'(t)+bk(t)],
\qquad
G_R'(t)=\frac{c}{a}\,[(\nu*k)'(t)+a(\nu*k)(t)].
\]
Consequently
\[
\boxed{
r(t)=\frac{bM_Z}{a}
\frac{F_T(t)}{F_X(t)}
\frac{h_T(t)-\alpha}{h_X(t)+\beta}
=\frac{bM_Z}{a}
\frac{F_T'(t)-\alpha F_T(t)}
     {F_X'(t)+\beta F_X(t)}.
}
\]
This identifies the observable with the derivative responses \(G_R'/G_L'\). The CDF ratio \(F_T/F_X\) is one factor in \(r\); the two reverse-hazard factors are essential to the exact observable.

Because \(F_X,F_T>0\), \(h_X+\beta>0\), and \(bM_Z/a>0\), the positive domain is
\[
r(t)>0\quad\Longleftrightarrow\quad h_T(t)>\alpha.
\]
The strict decrease of \(h_T\) gives a unique threshold
\[
h_T(t_\star)=\alpha,\qquad
0.115214306249<t_\star<0.115214326249.
\]

## 3. Main theorem

**Theorem (strict log-concavity of the derivative-response ratio).**  
For the benchmark in Section 1, the function \(r(t)=G_R'(t)/G_L'(t)\) is positive and twice differentiable on \((0,t_\star)\), and
\[
\boxed{
\frac{d^2}{dt^2}\log r(t)<0,
\qquad 0<t<t_\star.
}
\]
Consequently, \((\log r)'\) is strictly decreasing. The ratio \(r\) has at most one stationary point on \((0,t_\star)\); any stationary point is its unique strict maximum on this interval.

The theorem is a benchmark-specific strict shape result. Its proof uses the exact spectral factorization above and continuous sign certificates on the complete positive domain.

## 4. Proof architecture

Taking two derivatives of the exact factorization gives
\[
(\log r)''=-\Delta+\mathcal R,
\qquad
\Delta=h_X'-h_T',
\]
where
\[
\mathcal R=R_T+R_X,
\qquad
R_T=(\log(h_T-\alpha))'',
\qquad
R_X=-(\log(h_X+\beta))''.
\]
The proof is split into two independent sign theorems:
\[
\boxed{\Delta(t)>0\quad(t>0),}
\qquad
\boxed{\mathcal R(t)<0\quad(0<t<t_\star).}
\]

### 4.1 Reverse-hazard gap

The complete positive-half-line cover is:

| Time interval | Certificate | Certified lower bound |
|---|---|---:|
| \(0<t\le10^{-4}\) | Analytic optical expansion | \(0.0743758968884562/t^3\) |
| \([10^{-4},0.0015]\) | 273 geometric rational panels | \(2.0817709796\times10^7\) |
| \([0.0015,0.025]\) | 108 adaptive rational panels | \(4083.7186872\) |
| \([0.025,0.070]\) | 180 equal rational panels | \(121.1386367\) |
| \([0.070,\infty)\) | Late scalar comparison | \(\mathcal D(0.035)>16.6704063459\) |

These certificates prove \(\Delta>0\) for every \(t>0\).

### 4.2 Final-curvature component

The complete interval cover for \(\mathcal R\) is:

| Time interval | Certificate | Result |
|---|---|---:|
| \(0<t\le1/6400\) | All-order optical-origin bound | \(\mathcal R<-798.56\) |
| \([1/6400,49/30976]\) | Signed double-optical bridge | \(\mathcal R<-256.1658530\) |
| \([49/30976,1/256]\) | Mixed optical/contour bridge | \(\mathcal R<-445.3382252\) |
| \([1/256,0.07]\) | 1,210-panel direct curvature cover | \(\mathcal R\le-76.0391598430\ldots\) |
| \([0.07,0.114]\) | 440-panel T-shape cover | \(H_2>832.2891234580\), \(\Xi_T>1666.5669358263\) |
| \([0.114,t_\star)\) | 64-panel threshold-neighborhood inequality | \(A_T>27.44\), \(A_{\max}<56.61\), \(H_{2,\max}<2054.24\) |

For the T-shape interval, define
\[
A_T=-h_T',\qquad H_2=h_T'',\qquad
g_T=h_T-\alpha,\qquad \Xi_T=A_T^2-g_TH_2.
\]
The exact identities
\[
A_T'=-H_2,\qquad \Xi_T'=-A_TH_2-g_TH_3
\]
and the endpoint identity
\[
g_T(t)=\int_t^{t_\star}A_T(s)\,ds
\]
give \(g_T>0\) and
\[
R_T=-\frac{\Xi_T}{g_T^2}<0.
\]
The analytic X-score theorem gives \(R_X<0\) on this interval. The threshold-neighborhood certificate closes the final interval up to \(t_\star\).

### 4.3 Independent alternative certificate

The interval \([0.07,0.114]\) also has a separate tail-average quadratic proof. It uses 440 rational panels and exact Fraction minimization:
\[
\min_j\min_{\delta\in I_{\delta,j}}P_j(\delta)
=0.7883126986454061\ldots>0.
\]
All 440 panels pass; 32 direct-cumulant midpoint checks confirm the identity independently. This is an alternative certificate for the T-shape interval and belongs in the computational appendix or supplementary repository record.

## 5. Literature positioning

The paper should distinguish the present response-ratio theorem from adjacent established results.

| Reference | Reusable result or method | Relation to this theorem |
|---|---|---|
| Keilson (1971), DOI [10.1017/S0021900200035403](https://doi.org/10.1017/S0021900200035403) | Log-concavity/log-convexity and unimodality of selected passage-time densities | Establishes classical diffusion shape-property context |
| Grebenkov (2020), DOI [10.1088/1742-5468/abb6e4](https://doi.org/10.1088/1742-5468/abb6e4) | Joint boundary local times and first-passage problems with multiple Robin targets | Probabilistic context for partially reactive boundaries |
| Bressloff (2023), DOI [10.1137/23M1545835](https://doi.org/10.1137/23M1545835) | Renewal equations and transfer matrices for multilayer single-particle diffusion | Reusable multilayer spectral/transfer framework |
| Saumard & Wellner (2014), DOI [10.1214/14-SS107](https://doi.org/10.1214/14-SS107) | Preservation of log-concavity under convolution, products and marginalization | General shape-theoretic background |
| Yu (2009), DOI [10.1239/jap/1238592127](https://doi.org/10.1239/jap/1238592127) | Relative log-concavity and implications for hazard and reversed-hazard orders | Closest stochastic-order context for the reverse-hazard comparison |
| El Barmi (2022), DOI [10.1007/s10463-022-00823-9](https://doi.org/10.1007/s10463-022-00823-9) | Monotone ratios of cumulative-incidence functions in discrete/grouped competing-risk models | Adjacent ratio-comparison problem; the present theorem concerns strict curvature of a continuous-time derivative-response ratio |

All six DOI records were checked against Crossref. The central contribution should be stated positively: a strict log-concavity theorem for the exact derivative-response ratio in the specified multilayer Fick–Robin system, proved by combining a full-half-line reverse-hazard gap with a full positive-domain curvature certificate.

## 6. Manuscript structure

1. **Introduction:** response ratios in competing-boundary diffusion; state the strict shape theorem and its consequence.
2. **Three-layer Fick–Robin model:** PDE, interface conditions, Robin walls, equal-resistance benchmark.
3. **Spectral factorization and response ratio:** product representations, exponential tilts, \(G_L,G_R\), exact formula for \(r\), and \(t_\star\).
4. **Curvature decomposition:** derive \((\log r)''=-\Delta+\mathcal R\).
5. **Positive reverse-hazard gap:** analytic optical origin, compact rational covers, late scalar comparison.
6. **Negative final-curvature component:** optical origin and bridge, direct middle cover, T-shape and threshold certificates.
7. **Strict log-concavity and response-shape corollary:** combine the two sign theorems.
8. **Conclusion:** physical interpretation and the certified benchmark result.

### Appendices and supplementary artifacts

- **Appendix A:** spectral roots, residues, product identities and exact benchmark parameters.
- **Appendix B:** optical transfer expansion, reflected paths, alias/tail bounds and moment support.
- **Appendix C:** interval arithmetic, rational panel partitions, acceptance inequalities and weakest margins.
- **Appendix D:** runtime environment, exact source/input/output hashes, replay instructions and provenance.
- The tail-average quadratic certificate is an independent alternative proof and should be presented as a reproducibility/robustness appendix, while the T-shape proof remains the shorter main-text route.

## 7. Fixed paper acceptance criteria

The manuscript is ready for a submission-level review when:

1. The PDE, interface conditions, \(F_L,F_R,G_L,G_R\) and derivative-response ratio are defined consistently.
2. The spectral factorization yields the displayed \(r(t)\) identity exactly.
3. The unique threshold and positive domain are stated with the certified bracket.
4. The two sign theorems \(\Delta>0\) and \(\mathcal R<0\) cover their full stated domains with adjacent interval endpoints.
5. Every numerical inequality in the proof points to an archived native output and provenance record.
6. The literature comparison distinguishes passage-density log-concavity, cumulative-incidence ratio ordering, and the present derivative-response curvature theorem.

The existing full-domain certificate, panel ledgers and provenance remain the authoritative numerical record. No spectral roots or residues are to be recomputed for manuscript assembly.
