# Strict log-concavity of the derivative-response ratio

## 1. Model and physical observable

Consider the one-dimensional Fick equation
\[
\partial_t p=\partial_x(D(x)\partial_xp),\qquad 0<x<1,
\]
with continuity of \(p\) and \(D p_x\) at the two interfaces, equal Robin reactivities \(\kappa=4\) at the exterior walls, and source position \(x_0=1/2\). The certified equal-resistance benchmark is
\[
(w_1,w_2,w_3)=\left(\frac{25}{66},\frac4{33},\frac12\right),
\qquad
(D_1,D_2,D_3)=\left(25,\frac14,1\right).
\]

Let \(F_L,F_R\) be the normalized cumulative capture responses and define the transformed responses
\[
G_L(t)=F_L(t)+\frac{F_L'(t)}{\lambda_1},
\qquad
G_R(t)=F_R(t)+\frac{F_R'(t)}{\lambda_1}.
\]
The physical observable in this theorem is the derivative-response ratio
\[
\boxed{r(t)=\frac{G_R'(t)}{G_L'(t)}.}
\]
The functions \(G_L,G_R\) are transformed responses; the ratio is not the raw cumulative-capture ratio \(A_L/A_R\).

For the exact spectral factorization, set
\[
a=L_1,\qquad c=\lambda_2,\qquad b=R_1,
\qquad a<c<b,
\]
\[
\alpha=c-a,\qquad \beta=b-c.
\]
The product factors are
\[
K(s)=\prod_{i\ge2}\frac{1+s/R_i}{1+s/\lambda_{i+1}},
\qquad
\widehat\nu(s)=\prod_{i\ge2}\frac{1+s/L_i}{1+s/R_i}.
\]
Let
\[
M_X=K(-c),\qquad M_Z=\widehat\nu(-c).
\]
The min--max ordering \(\lambda_{i+1}\le R_i\) gives the normalized tilted product associated with \(K\) a probability-law representation. Denote the corresponding variable by \(X_c\), with CDF \(F_X\). The second product defines a normalized convolution kernel \(\nu_c\), with Laplace transform
\[
\widehat{\nu_c}(s)=\frac{\widehat\nu(s-c)}{M_Z}.
\]
Set
\[
F_T=F_X*\nu_c,
\]
the normalized cumulative response associated with the right transformed derivative. Define
\[
h_X=\frac{F_X'}{F_X},\qquad h_T=\frac{F_T'}{F_T}.
\]
The exact convolution identities are
\[
k(t)=M_Xe^{-ct}F_X(t),\qquad
(\nu*k)(t)=M_XM_Ze^{-ct}F_T(t),
\]
and the response derivatives satisfy
\[
G_L'(t)=\frac{c}{b}[k'(t)+bk(t)],
\qquad
G_R'(t)=\frac{c}{a}[(\nu*k)'(t)+a(\nu*k)(t)].
\]
Therefore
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
The CDF ratio \(F_T/F_X\) and both reverse-hazard factors are part of the exact observable.

Since \(F_X,F_T>0\), \(h_X+\beta>0\), and \(bM_Z/a>0\),
\[
r(t)>0\quad\Longleftrightarrow\quad h_T(t)>\alpha.
\]
The strict decrease of \(h_T\) gives a unique threshold
\[
h_T(t_\star)=\alpha,\qquad
\boxed{0.10462124<t_\star<0.10462125.}
\]

## 2. Main theorem

**Theorem (strict log-concavity of the derivative-response ratio).**  
For the benchmark in Section 1, \(r(t)=G_R'(t)/G_L'(t)\) is positive and twice differentiable on \((0,t_\star)\), and
\[
\boxed{
\frac{d^2}{dt^2}\log r(t)<0,
\qquad 0<t<t_\star.
}
\]
Consequently, \((\log r)'\) is strictly decreasing. The ratio \(r\) has at most one stationary point on \((0,t_\star)\); any stationary point is its unique strict maximum on this interval.

## 3. Exact curvature decomposition

Differentiating the response-ratio identity gives
\[
(\log r(t))''=-\Delta(t)+\mathcal R(t),
\qquad
\Delta(t)=h_X'(t)-h_T'(t),
\]
where
\[
\mathcal R=R_T+R_X,
\qquad
R_T=(\log(h_T-\alpha))'',
\qquad
R_X=-(\log(h_X+\beta))''.
\]
The proof is reduced to the two sign statements
\[
\boxed{\Delta(t)>0\quad(t>0),}
\qquad
\boxed{\mathcal R(t)<0\quad(0<t<t_\star).}
\]

## 4. Reverse-hazard gap: full positive half-line

The continuous cover of \(\Delta\) is:

| Time interval | Certificate | Certified lower bound |
|---|---|---:|
| \(0<t\le10^{-4}\) | Analytic optical expansion | \(0.0743758968884562/t^3\) |
| \([10^{-4},0.0015]\) | 273 corrected-transfer geometric panels | \(2.0817709796\times10^7\) |
| \([0.0015,0.025]\) | 108 corrected-transfer adaptive panels | \(4083.7209030\) |
| \([0.025,0.070]\) | 180 corrected-transfer rational panels | \(130.7068366401\) |
| \([0.070,\infty)\) | Late scalar comparison | \(\mathcal D(0.035)>16.6704063459\) |

Thus
\[
\boxed{\Delta(t)>0\qquad\forall t>0.}
\]
The corresponding analytic, geometric, adaptive, uniform and late-scalar certificates are listed in Section 7.

## 5. Final-curvature component: full positive domain

The complete interval cover for \(\mathcal R\) is:

| Time interval | Certificate | Result |
|---|---|---:|
| \(0<t\le1/6400\) | All-order optical-origin bound | \(\mathcal R<-798.56\) |
| \([1/6400,49/30976]\) | Signed double-optical bridge | \(\mathcal R<-256.1658530\) |
| \([49/30976,1/256]\) | Mixed optical/contour bridge | \(\mathcal R<-445.3382252\) |
| \([1/256,1225/20449]\) | 778-box corrected-CDF total-curvature cover | \(\mathcal R\le-224.7363716441\ldots\) |
| \([1225/20449,t_\star)\) | 450-panel corrected T-shape cover and analytic X component | \(H_2>2432.01686\), \(\Xi_T>518.16577\), \(R_X<0\) |

For the corrected T-shape interval, define
\[
A_T=-h_T',\qquad H_2=h_T'',\qquad
g_T=h_T-\alpha,\qquad \Xi_T=A_T^2-g_TH_2.
\]
The 450-panel cover on \([1225/20449,0.10462125]\) gives
\[
H_2>2432.01686,\qquad \Xi_T>518.16577.
\]
At the upper threshold-bracket endpoint, \(A_T>61.1017112\). Since
\[
A_T'=-H_2<0,\qquad
g_T(t)=\int_t^{t_\star}A_T(s)\,ds,
\]
we have \(A_T>0\) and \(g_T>0\) to the left of \(t_\star\). Therefore
\[
R_T=-\frac{\Xi_T}{g_T^2}<0.
\]
The analytic X-component estimate gives \(R_X<0\) on this interval. Hence
\[
\boxed{\mathcal R(t)<0\qquad(0<t<t_\star).}
\]

## 6. Historical alternative certificate

The previously archived 440-panel tail-average calculation used the superseded threshold bracket near (0.1152143). It remains in the research history. The active proof uses the corrected 778-box total-curvature cover and the corrected 450-panel T-shape cover terminating at (0.10462125).

Combining Sections 4 and 5 proves
\[
\boxed{
(\log r(t))''=-\Delta(t)+\mathcal R(t)<0,
\qquad 0<t<t_\star.
}
\]

## 7. Reproducibility and evidence

The curvature-component proof and reverse-hazard-gap proof are separately archived. Their exact Git blob identifiers, native outputs, panel ledgers, runtime data and source/input hashes are collected in
robin_capture_ratio_strict_log_concavity_provenance.json.

Principal reports and current replay records:
- ROBIN_CORRECTED_CDF_FULL_DOMAIN_CURVATURE_CERTIFICATE_2026-12-05.md
- ROBIN_DELTA_ORIGIN_ANALYTIC_CERTIFICATE.md
- ROBIN_DELTA_SHORT_TIME_GEOMETRIC_CERTIFICATE.md
- ROBIN_DELTA_EARLY_MIDDLE_INTERVAL_CONTINUOUS_CERTIFICATE.md
- ROBIN_DELTA_MIDDLE_INTERVAL_CONTINUOUS_CERTIFICATE.md
- ROBIN_DELTA_LATE_SCALAR_INTERVAL_CERTIFICATE.md
- robin_delta_corrected_transfer_short_time_provenance_2026-12-06.json
- robin_delta_corrected_transfer_early_middle_provenance_2026-12-06.json
- robin_delta_corrected_transfer_middle_provenance_2026-12-06.json
- ROBIN_CAPTURE_RATIO_PAPER_ARCHITECTURE.md

No spectral roots or residues were recomputed in the full-domain closure.


## 8. Consequence for the physical capture-order crossing count

Let
\[
\Delta_{\rm cap}=A_L-A_R,\qquad
F_L=\frac{A_L}{A_L(\infty)},\quad
F_R=\frac{A_R}{A_R(\infty)},\quad
\gamma=\frac{A_L(\infty)}{A_R(\infty)}>0,
\]
and
\[
G_L=F_L+\frac{F_L'}{\lambda_1},\qquad
G_R=F_R+\frac{F_R'}{\lambda_1}.
\]
The exact first-mode identity is
\[
J=(\partial_t+\lambda_1)\Delta_{\rm cap}
=\lambda_1A_L(\infty)\left(G_L-\frac{G_R}{\gamma}\right).
\]
Set \(H=G_R-\gamma G_L\). Since \(G_L'>0\),
\[
H'=G_L'(r-\gamma).
\]
Strict log-concavity of \(r\) on \((0,t_\star)\), together with \(r(0+)=r(t_\star)=0\) and \(r<0\) for \(t>t_\star\), shows that \(r-\gamma\) has at most two positive-time zeros for every \(\gamma>0\). Thus \(H'\) has at most two zeros. Since \(H(0)=0\), Rolle's theorem gives at most two positive-time zeros of \(H\), and hence of \(J\).

Finally,
\[
\frac{d}{dt}\left(e^{\lambda_1t}\Delta_{\rm cap}(t)\right)
=e^{\lambda_1t}J(t).
\]
Because \(\Delta_{\rm cap}(0)=0\), a second Rolle argument gives
\[
\boxed{
\Delta_{\rm cap}(t)=A_L(t)-A_R(t)
\text{ has at most two distinct zeros for }t>0.
}
\]
In particular, the number of strict capture-order reversals satisfies
\[
\boxed{N_{\rm cross}\le2.}
\]
The complete first-mode/Rolle reduction is archived in
ROBIN_AT_MOST_TWO_CROSSINGS_THEOREM.md.
