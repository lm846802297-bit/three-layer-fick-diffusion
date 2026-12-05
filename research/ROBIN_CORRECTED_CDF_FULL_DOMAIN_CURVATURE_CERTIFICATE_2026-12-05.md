# Corrected full-domain curvature and strict log-concavity certificate — 2026-12-05

## Main result

For the fixed equal-resistance three-layer Robin benchmark at kappa=4,

\[
\boxed{\mathcal R(t)<0\quad(0<t<t_\star),}
\]

where the exact direct-resolvent root is

\[
t_\star=0.104621244272626653168192274368849325977121\ldots,
\]

and the corrected interval moment engine certifies

\[
\boxed{0.10462124<t_\star<0.10462125.}
\]

Together with the existing full-half-line reverse-hazard gap certificate,

\[
\Delta(t)=h_X'(t)-h_T'(t)>0\quad(t>0),
\]

this proves

\[
\boxed{(\log r(t))''=-\Delta(t)+\mathcal R(t)<0\quad(0<t<t_\star).}
\]

## Corrected transfer

The right-wall CDF transfer contains

\[
-\log(1+v e_3),
\]

rather than the previous minus-sign denominator. The corrected support is checked against the exact hyperbolic transfer resolvent at four points; all direct values lie inside the outward interval boxes. The exact threshold is independently reproduced by de Hoog and Cohen inverse-Laplace inversion.

## Adjacent curvature coverage

| Interval | Method | Certified result |
|---|---|---:|
| (0, 1/6400] | Corrected all-order optical-origin estimate | R < -798.56 |
| [1/6400, 49/30976] | Signed double-optical endpoint comparison | R < -256.1658530 |
| [49/30976, 1/256] | Mixed optical/contour bridge | R < -445.3382252 |
| [1/256, 1225/20449] | 778-box corrected-CDF total-curvature cover | max R upper = -224.7363716441... |
| [1225/20449, t_star) | 450-panel T-shape cover plus analytic X component | H2 > 2432.01686; Xi_T > 518.16577; R_X < 0 |

The first compact interval uses both X and T moments. Its exact endpoint is chosen so that

\[
u_X=\frac7{11}u_T\ge\frac{13}{20}=0.65,
\]

which is the lower edge of the certified raw-moment error domain. The T-shape interval uses only the T moment engine, with u_T in [0.772912011..., 1.021428571...].

## Threshold monotonicity and sign after the root

The spectral product for X_c is a weak limit of convolutions of zero-inflated exponential variables. Each factor has a log-concave CDF. By the DRHR convolution-closure theorem (Shaked and Shanthikumar, 1994, Corollary 1.B.33), every finite convolution remains DRHR; pointwise passage at continuity points of the limiting CDF preserves log-concavity. Thus h_X'<=0. The independent full-half-line certificate gives Delta>0. Hence

\[
h_T'=h_X'-\Delta<0\quad(t>0).
\]

The corrected threshold bracket therefore identifies the unique crossing of g_T=h_T-alpha. In particular, g_T>0 before t_star and g_T<0 after t_star. On the T-shape interval, A_T is positive at the upper threshold endpoint and A_T'=-H2<0, so A_T>0 throughout the interval to the left of the root. Consequently g_T(t)=integral_t^t_star A_T(s) ds>0 and

\[
R_T=-\frac{\Xi_T}{g_T^2}<0.
\]

The analytic X-component estimate gives R_X<0 for t>=0.0231; the T-shape interval lies entirely to its right.

## Physical consequence

The derivative-response ratio r is positive on (0,t_star), vanishes at t_star, and is negative for t>t_star. Its strict log-concavity on its positive domain, together with the existing first-mode/Rolle reduction, proves that the physical cumulative-capture difference has at most two distinct positive-time zeros, including tangencies.

## Acceptance ledger

- Corrected total-curvature boxes: 778/778 accepted, zero unresolved.
- Corrected T-shape panels: 450/450 accepted, zero unresolved.
- Corrected threshold bracket: both endpoint signs pass; A_T remains positive.
- Exact source, support, input, output, per-panel table and runtime hashes are in the full-domain provenance JSON file.
- No spectral roots or residues were recomputed; the existing interval spectral certificates are reused.
