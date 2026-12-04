# Original capture-rate ratio: final curvature reduction and first spectral diagnostic

## Exact theorem target

For the frozen static equal-resistance three-layer Fick-Robin model, put
\[
a=L_1,\quad c=\lambda_2,\quad b=R_1,\quad
\alpha=c-a,\quad\beta=b-c.
\]
The original ratio is
\[
r(t)=\frac{bM_Z}{a}\frac{F_T'(t)-\alpha F_T(t)}
{F_X'(t)+\beta F_X(t)}.
\]
Writing \(h_X=F_X'/F_X\) and \(h_T=F_T'/F_T\),
\[
r(t)=\frac{bM_Z}{a}\frac{F_T}{F_X}
\frac{h_T-\alpha}{h_X+\beta}.
\]
The positivity domain is \(0<t<t_\star\), where \(h_T(t_\star)=\alpha\).

The exact logarithmic curvature is
\[
\mathcal C(t)=(\log r(t))''
=-\Delta(t)+\mathcal R(t),
\qquad
\Delta=h_X'-h_T',
\]
with
\[
\mathcal R=
\frac{h_T''}{h_T-\alpha}
-\frac{(h_T')^2}{(h_T-\alpha)^2}
-\frac{h_X''}{h_X+\beta}
+\frac{(h_X')^2}{(h_X+\beta)^2}.
\]
The reverse-hazard comparison \(\Delta(t)>0\) has been established on the full positive time axis. The final single-peak theorem therefore reduces to \(\mathcal R(t)<\Delta(t)\) on \((0,t_\star)\). A stronger sufficient target is \(\mathcal R(t)<0\).

## Frozen spectral parameter enclosures

\[
a\in[14.2330872273413945531881,14.2330872274923016092321],
\]
\[
c\in[15.80112306464483282,15.80112306464483284],
\]
\[
b\in[20.9567972007197597184400,20.9567972009028740966884].
\]
The point diagnostic uses the midpoints recorded in the input JSON.

## Exploratory finite-mode results

The independent finite-product spectral calculation used \(N=400,600,800\) modes. It estimates
\[
t_\star\simeq0.104584,\quad0.104596,\quad0.104602
\]
as \(N\) increases. At \(N=800\), representative values are:

| \(t\) | \(\Delta(t)\) | \(\mathcal R(t)\) | \(\mathcal C(t)\) |
|---:|---:|---:|---:|
| 0.025 | 4353.1033 | -267.7266 | -4620.8299 |
| 0.040 | 956.8706 | -365.5350 | -1322.4055 |
| 0.060 | 243.8663 | -639.7019 | -883.5682 |
| 0.080 | 84.8814 | -1750.0513 | -1834.9327 |
| 0.100 | 34.4056 | -47234.2422 | -47268.6478 |

The sampled \(\mathcal R\) is negative, suggesting the stronger route \(\mathcal R<0\). The singular term
\[
-\frac{(h_T')^2}{(h_T-\alpha)^2}
\]
drives \(\mathcal R\) downward as \(t\uparrow t_\star\).

These are finite-mode point diagnostics. Root seeds use floating-point transfer matrices followed by mpmath refinement; no interval root isolation, residue enclosures, or analytic infinite-tail bound is included. The table is exploratory and does not prove the curvature sign.

## Next proof step

Prioritize a continuous proof of the stronger inequality \(\mathcal R<0\). Split the domain into:

1. a short-time optical region, handled by transfer-matrix asymptotics with explicit reflected-tail derivatives;
2. a compact middle interval, handled by outward interval enclosures of the full CDF/density jets or interval spectral residues;
3. a left neighbourhood of \(t_\star\), handled analytically from \(h_T(t_\star)=\alpha\) and \(h_T'(t_\star)<0\).

If \(\mathcal R<0\) fails in any interval box, revert to the exact target \(\mathcal R<\Delta\). The final acceptance condition is a strict continuous cover of all \(0<t<t_\star\), with no unresolved boxes and all spectral/contour tails included.